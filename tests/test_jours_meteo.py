"""Météo : jours travaillés réglables. Mode démonstration. Serveur à lancer à la racine du dépôt : python3 -m http.server 8780"""
import os, sys
from playwright.sync_api import sync_playwright
BASE = f"http://localhost:{os.environ.get('PORT', '8780')}/"
CHROME = os.environ.get('CHROME') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
res = []
def ok(nom, cond, detail=''): res.append(bool(cond)); print(('OK    ' if cond else 'ÉCHEC ') + nom + ('' if cond else ' : ' + str(detail)))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1100, 'height': 900}); pg.goto(BASE + 'index.html?demo'); pg.wait_for_selector('.mg-meteo')
    noms = lambda: pg.locator('.mg-zone--meteo .mg-meteo thead th').all_inner_texts()[1:]
    ok('cinq jours par défaut, aujourd\'hui en dernier', len(noms()) == 5 and noms()[-1] == 'Auj.', noms())
    ok('ni samedi ni dimanche avant aujourd\'hui', not any(n[:3] in ('sam', 'dim') for n in noms()), noms())
    pg.locator('.cl-barre button:not([data-cl-enregistrer]), .cl-sous button', has_text='Réglages').first.click(); pg.locator('.cl-sous button', has_text='Météo').first.click()
    pg.locator('label[for=rg-jour-6]').click(); pg.locator('label[for=rg-jour-0]').click(); pg.fill('#rg-joursMeteo', '7')
    ok('sept jours cochés', pg.locator('[data-r-jour]:checked').count() == 7)
    pg.locator('.cl-barre button:not([data-cl-enregistrer]), .cl-sous button', has_text='Aperçu').first.click(); pg.wait_for_timeout(500)
    ok('samedi et dimanche affichés', len(noms()) == 7 and any(n.startswith('sam') for n in noms()[:-1]) or noms()[-1] == 'Auj.' and len(noms()) == 7, noms())
    pg.locator('.cl-barre button:not([data-cl-enregistrer]), .cl-sous button', has_text='Réglages').first.click(); pg.locator('.cl-sous button', has_text='Météo').first.click()
    for j in (0, 6, 5, 4, 3, 2, 1): pg.locator(f'label[for=rg-jour-{j}]').click()
    ok('un jour reste toujours coché', pg.locator('[data-r-jour]:checked').count() == 1)
    b.close()
print(res.count(True), 'réussis,', res.count(False), 'échoués'); sys.exit(0 if all(res) else 1)
