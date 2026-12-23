"""Passerelle avec l'annuaire : les équipes reprises des structures d'un type choisi (table Structures facultative).
Serveur attendu : /home/claude sur PORT (par défaut 8780). API Grist simulée de tests/grist-mock.js."""
import os, sys, json, copy
from playwright.sync_api import sync_playwright
PORT = os.environ.get('PORT', '8780')
ok = ko = 0
def verifier(nom, cond):
    global ok, ko
    print(('OK   ' if cond else 'ÉCHEC ') + nom); ok += bool(cond); ko += (not cond)
MOCK = open(os.environ.get('MOCK', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grist-mock.js'))).read()
HOTE = '<!DOCTYPE html><html><body style="margin:0"><iframe id="w" style="width:100%;height:100vh;border:0"></iframe><script>window.charger=function(u){document.getElementById("w").src=u;};</script></body></html>'
def ouvrir(b, mock):
    pg = b.new_page(viewport={'width': 1280, 'height': 900}); err = []
    pg.on('pageerror', lambda e: err.append(str(e)))
    pg.route('**/grist-plugin-api.js', lambda r: r.fulfill(status=200, content_type='application/javascript', body=MOCK))
    pg.route(f'http://localhost:{PORT}/__hote.html', lambda r: r.fulfill(status=200, content_type='text/html', body=HOTE))
    pg.goto(f'http://localhost:{PORT}/__hote.html')
    m = dict({'table': 'Meteo', 'utilisateur': {'email': 'test@exemple.fr', 'nom': 'Test'}}, **mock)
    pg.evaluate('([m,u]) => { window.MOCK = m; charger(u); }', [m, '/grist-management/index.html'])
    pg.wait_for_timeout(1500)
    return pg, pg.frame_locator('#w'), err
def doc(pg): return pg.evaluate('window.MOCK')
def choix(col): return json.loads(col.get('widgetOptions') or '{}').get('choices', [])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])
    pg, f, err = ouvrir(b, {'tables': {'Autre': {'colonnes': {'X': {'type': 'Text'}}, 'lignes': []}}, 'table': 'Autre'})
    f.locator('label[for="inst-pi"]').click()
    f.get_by_role('button', name='Créer les tables', exact=True).click(); pg.wait_for_timeout(2000)
    t = copy.deepcopy(doc(pg)['tables']); pg.close()
    # 1. Seul : pas de table Structures.
    pg, f, err = ouvrir(b, {'tables': copy.deepcopy(t)})
    f.locator('.cl-barre button:not([data-cl-enregistrer]), .cl-sous button', has_text='Réglages').click(); f.locator('.cl-sous button', has_text='Deux niveaux').click(); f.locator('#rg-eq').wait_for()
    verifier('seul : pas de reprise sans annuaire', f.locator('[data-reprendre-structures]').count() == 0)
    pg.close()
    # 2. Relié : annuaire avec des structures de plusieurs types.
    t['Structures'] = {'colonnes': {'Nom': {'type': 'Text'}, 'Type': {'type': 'Choice'}, 'Active': {'type': 'Bool'}},
                       'lignes': [{'id': 1, 'Nom': 'Bureau des examens', 'Type': 'Équipe', 'Active': True}, {'id': 2, 'Nom': 'Bureau des concours', 'Type': 'Équipe', 'Active': True},
                                  {'id': 3, 'Nom': 'Ancien bureau', 'Type': 'Équipe', 'Active': False}, {'id': 4, 'Nom': 'Collège A', 'Type': 'Établissement', 'Active': True}]}
    pg, f, err = ouvrir(b, {'tables': t})
    f.locator('.cl-barre button:not([data-cl-enregistrer]), .cl-sous button', has_text='Réglages').click(); f.locator('.cl-sous button', has_text='Deux niveaux').click(); f.locator('#rg-eq').wait_for()
    verifier('relié : reprise proposée, type Équipe présélectionné', f.locator('[data-reprendre-structures]').count() == 1 and f.locator('#rg-eq-type').input_value() == 'Équipe')
    f.locator('#rg-eq').fill('Bureau des examens')
    f.locator('[data-reprendre-structures]').click(); pg.wait_for_timeout(300)
    verifier('reprise : structures actives ajoutées sans doublon', f.locator('#rg-eq').input_value().split('\n') == ['Bureau des examens', 'Bureau des concours'])
    verifier('reprise : rien d\'écrit avant Enregistrer', 'Bureau des concours' not in json.dumps(doc(pg)['tables']['Signalements']['colonnes']['Equipe']))
    f.get_by_role('button', name='Enregistrer', exact=True).first.click(); pg.wait_for_timeout(1500)
    t2 = doc(pg)['tables']
    verifier('enregistré : choix de la colonne Equipe = noms des structures', choix(t2['Signalements']['colonnes']['Equipe']) == ['Bureau des examens', 'Bureau des concours'])
    verifier('aucune erreur JavaScript', not err)
    if err: print(err)
    b.close()
print(f'\n{ok} réussis, {ko} échoués')
