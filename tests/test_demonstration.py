"""Réglage « Document de démonstration » (lot commun, commun/demonstration.js) dans grist-management :
un signalement ajouté porte une identité fictive au lieu du nom de la personne connectée.
Serveur attendu : le dossier parent du dépôt sur PORT (par défaut 8780). API Grist simulée de tests/grist-mock.js."""
import os, sys, json
from playwright.sync_api import sync_playwright
PORT = os.environ.get('PORT', '8780')
ok = ko = 0
def verifier(nom, cond, detail=''):
    global ok, ko
    print(('OK   ' if cond else 'ÉCHEC ') + nom + ('' if cond or not detail else ' — ' + str(detail))); ok += bool(cond); ko += (not cond)
MOCK = open(os.environ.get('MOCK', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grist-mock.js'))).read()
HOTE = '<!DOCTYPE html><html><body style="margin:0"><iframe id="w" style="width:100%;height:100vh;border:0"></iframe><script>window.charger=function(u){document.getElementById("w").src=u;};</script></body></html>'
def ouvrir(b, mock, erreurs, ancre=''):
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    pg.on('pageerror', lambda e: erreurs.append(str(e)))
    pg.route('**/grist-plugin-api.js', lambda r: r.fulfill(status=200, content_type='application/javascript', body=MOCK))
    pg.route(f'http://localhost:{PORT}/__hote.html', lambda r: r.fulfill(status=200, content_type='text/html', body=HOTE))
    pg.goto(f'http://localhost:{PORT}/__hote.html')
    m = dict({'table': 'Meteo', 'utilisateur': {'email': 'agent@exemple.fr', 'nom': 'Agent Test'}}, **mock)
    pg.evaluate('([m,u]) => { window.MOCK = m; charger(u); }', [m, '/grist-management/index.html' + ancre])
    pg.wait_for_timeout(1800)
    return pg, pg.frame_locator('#w')
doc = lambda pg: pg.evaluate('window.MOCK')['tables']
def signaler(b, tables, erreurs, titre):
    pg, f = ouvrir(b, {'tables': tables}, erreurs)
    f.locator('.mg-grille').wait_for()
    for e in [None] + f.locator('[data-ecran]').all():
        if f.locator('form[data-form=signalement]').count(): break
        e.click(); pg.wait_for_timeout(300)
    f.locator('details.mg-saisie summary', has_text='Signaler').first.click()
    f.locator('#sg-titre').fill(titre); f.locator('form[data-form=signalement] button[type=submit]').click(); pg.wait_for_timeout(1000)
    t = doc(pg); txt = f.locator('body').inner_text(); pg.close()
    return [x for x in t['Signalements']['lignes'] if x.get('Titre') == titre], txt, t
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])
    erreurs = []
    pg, f = ouvrir(b, {'tables': {'Autre': {'colonnes': {'X': {'type': 'Text'}}, 'lignes': []}}, 'table': 'Autre'}, erreurs)
    f.get_by_role('button', name='Créer les tables avec un exemple fictif').click(); pg.wait_for_timeout(2500)
    t = doc(pg); pg.close()
    sg, txt, t = signaler(b, t, erreurs, 'Signalement sans réglage')
    verifier('sans réglage : le signalement porte le nom de la personne connectée (inchangé)', len(sg) == 1 and sg[0].get('Signale_par') == 'Agent Test', sg)
    verifier('sans réglage : pas de bandeau', 'Document de démonstration' not in txt)
    col = t['Meteo']['colonnes'].setdefault('Config_management', {'type': 'Text'})
    conf = json.loads(col.get('description') or '{}'); conf['demonstration'] = True; col['description'] = json.dumps(conf)
    sg, txt, t = signaler(b, t, erreurs, 'Signalement de démonstration')
    verifier('démonstration : le signalement porte l\'identité fictive', len(sg) == 1 and sg[0].get('Signale_par') == 'Démonstration', sg)
    verifier('démonstration : bandeau affiché', 'Document de démonstration' in txt)
    pg, f = ouvrir(b, {'tables': t}, erreurs, '#reglages'); pg.wait_for_timeout(800)
    if not f.locator('#rg-demo').count():
        f.locator('.cl-barre .cl-onglets label', has_text='Réglages').first.click(); pg.wait_for_timeout(600)
    verifier('réglages : case cochée', f.locator('#rg-demo').count() == 1 and f.locator('#rg-demo').is_checked())
    f.locator('label[for=rg-demo]').click(); f.get_by_role('button', name='Enregistrer').first.click(); pg.wait_for_timeout(1000)
    cfg = json.loads(doc(pg)['Meteo']['colonnes']['Config_management'].get('description') or '{}')
    verifier('réglages : décocher puis enregistrer retire le réglage', 'demonstration' not in cfg, cfg)
    pg.close()
    verifier('aucune erreur JavaScript', not erreurs, erreurs)
    b.close()
print(f'{ok} réussis, {ko} échoués'); sys.exit(1 if ko else 0)
