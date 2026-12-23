"""Point d'équipe guidé : étapes, temps dépassé, action notée, fin, réglages. PORT=… python3 tests/test_point_guide.py"""
import os, json
from playwright.sync_api import sync_playwright
ok = ko = 0
def verifier(nom, cond, detail=''):
    global ok, ko
    print(('OK   ' if cond else 'ÉCHEC ') + nom + ('' if cond else ' — ' + str(detail))); ok += bool(cond); ko += (not cond)
U = f'http://localhost:{os.environ.get("PORT", 8780)}/'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox']); erreurs = []
    pg = b.new_page(viewport={'width': 1300, 'height': 900}); pg.on('pageerror', lambda e: erreurs.append(str(e))); pg.clock.install()
    def aller(q=''): pg.goto(U + 'index.html' + q); pg.wait_for_selector('.mg-grille')
    aller(); n = pg.locator('.mg-zone').count(); verifier('sans point lancé : écran inchangé', pg.locator('.mg-point').count() == 0 and n > 3)
    pg.locator('[data-point=lancer]').click(); t = pg.locator('.mg-point').inner_text()
    verifier('première étape : une seule zone, 2 minutes', 'étape 1 sur 4' in t and '2:00' in t and pg.locator('.mg-zone').count() == 1 and pg.locator('.mg-zone--priorites').count() == 1, t)
    verifier('le titre de l\'étape reçoit le foyer', pg.evaluate('document.activeElement.id') == 'mg-point-titre')
    pg.clock.run_for(35000); verifier('le temps descend', '1:2' in pg.locator('.mg-point__chrono').inner_text(), pg.locator('.mg-point__chrono').inner_text())
    pg.clock.run_for(100000); verifier('temps dépassé : dit par un mot, pas seulement par la couleur', pg.locator('.mg-point__etat').inner_text() == 'dépassé' and pg.locator('.mg-point__chrono').inner_text().startswith('+0:1'), pg.locator('.mg-point').inner_text())
    pg.locator('[data-point=suivante]').click(); verifier('étape suivante : signalements, temps remis', pg.locator('.mg-zone--signalements').count() == 1 and '5:00' in pg.locator('.mg-point__chrono').inner_text())
    pg.locator('[data-signalement][data-faire=encours]').first.click(); pg.clock.run_for(300); verifier('agir sur un signalement garde le point ouvert', pg.locator('.mg-point').count() == 1 and 'étape 2' in pg.locator('.mg-point').inner_text())
    pg.locator('[data-point=noter]').click(); pg.fill('#np-int', 'Appeler <b>le</b> prestataire'); pg.fill('#np-resp', 'Camille'); pg.keyboard.press('Enter'); pg.clock.run_for(300)
    pg.locator('[data-point=suivante]').click(); t = pg.locator('.mg-zone--actions').inner_text(); verifier('action notée, visible à l\'étape Actions', 'Appeler <b>le</b> prestataire' in t, t[:300])
    pg.locator('[data-point=precedente]').click(); verifier('revenir en arrière', 'étape 2' in pg.locator('.mg-point').inner_text())
    for _ in range(3): pg.locator('[data-point=suivante]').click()
    t = pg.locator('.mg-alerte').inner_text(); verifier('fin du point : durée et actions notées', "Point d'équipe terminé" in t and '1 action notée' in t and pg.locator('.mg-point').count() == 0, t)
    pg.locator('[data-point=lancer]').click(); pg.locator('[data-ecran]').nth(1).click(); verifier('choisir un écran quitte le point', pg.locator('.mg-point').count() == 0)
    # Réglages
    pg.locator('.cl-onglets button', has_text='Réglages').click(); pg.locator('.cl-sous button', has_text='Point guidé').click()
    pg.locator('[data-r="rituel.0.titre"]').fill('Ouverture'); pg.locator('[data-r="rituel.0.zone"]').select_option('meteo'); pg.locator('[data-r="rituel.0.minutes"]').fill('7'); pg.locator('[data-r="rituel.0.minutes"]').blur()
    pg.locator('[data-r-action=supprimer][data-r-index="3"]:visible').click(); pg.locator('.cl-onglets button', has_text='Aperçu').click(); pg.clock.run_for(300); pg.locator('[data-point=lancer]').click(); t = pg.locator('.mg-point').inner_text()
    verifier('étapes réglées : titre, zone, temps, nombre', 'Ouverture' in t and '7:00' in t and 'sur 3' in t and pg.locator('.mg-zone--meteo').count() == 1, t)
    aller('?niveau=pilotage'); pg.locator('[data-point=lancer]').click(); verifier('niveau Pilotage : ses propres étapes', 'Point de pilotage' in pg.locator('.mg-point').inner_text() and pg.locator('.mg-zone--escalades').count() == 1)
    pg.set_viewport_size({'width': 360, 'height': 800}); verifier('téléphone sans débordement', pg.evaluate('document.documentElement.scrollWidth <= innerWidth'))
    verifier('aucune erreur JavaScript', not erreurs, erreurs); b.close()
print(f'\n{ok} réussis, {ko} échecs')
raise SystemExit(1 if ko else 0)
