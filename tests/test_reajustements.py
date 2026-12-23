"""Management visuel : une adresse par écran, titre d'écran, rotation sans historique.
Lancer un serveur à la racine (python3 -m http.server 8848), puis : python3 tests/test_reajustements.py"""
import os, json
from playwright.sync_api import sync_playwright
ok = ko = 0
def verifier(nom, cond):
    global ok, ko
    print(('OK   ' if cond else 'ÉCHEC ') + nom); ok += bool(cond); ko += (not cond)
PORT = os.environ.get('PORT', 8848); BASE = f'http://localhost:{PORT}/'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])
    erreurs = []
    def page(suite='index.html?demo', l=1200, prep=None):
        pg = b.new_page(viewport={'width': l, 'height': 900}, locale='fr-FR'); pg.on('pageerror', lambda e: erreurs.append(str(e)))
        pg.route('https://**', lambda r: r.fulfill(status=200, body='', content_type='application/javascript'))
        if prep: prep(pg)
        pg.goto(BASE + suite); pg.wait_for_timeout(1800); return pg
    actif = lambda pg, k='id': pg.evaluate('k => document.activeElement[k]', k)
    pg = page(); premier = pg.locator('h1').first.inner_text()
    pg.locator('[data-ecran="1"]').click(); pg.wait_for_timeout(300); second = pg.locator('h1').first.inner_text()
    verifier('écran 2 : adresse et titre', pg.url.endswith('#/ecran/2') and second != premier and second in pg.title())
    pg.go_back(); pg.wait_for_timeout(300)
    verifier('bouton Retour : premier écran', pg.locator('h1').first.inner_text() == premier)
    pg = page('index.html?demo#/ecran/99')
    verifier('écran inconnu : page affichée', pg.locator('.mg-grille').count() == 1)
    verifier('aucune erreur JavaScript', not erreurs)
    if erreurs: print(erreurs[:3])
    b.close()
print(f'{ok} OK, {ko} échec(s)'); raise SystemExit(1 if ko else 0)
