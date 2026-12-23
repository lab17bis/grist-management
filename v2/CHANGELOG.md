# Journal des modifications

Les adresses `/v1/` ne changent pas : chaque version ajoute ou corrige, sans retirer ce qui existe.


## Version 2, 2026-12-23

- Version 2 : une nouvelle adresse, `v2/`. La version 1 reste en service, inchangée. Pour changer, remplacez `v1` par `v2` dans l'adresse du widget ; tables et réglages sont repris tels quels.
- Point d'équipe guidé : un bandeau déroule les étapes, une zone à l'écran, un temps par étape. « Noter une action » l'ajoute aux actions de réunion. Étapes réglables pour chaque niveau.
- Charge les modules de grist-graphique en version 2.
- Bandeau de chiffres harmonisé dans tous les widgets : même présentation, mêmes repères au téléphone et en thème sombre.

## 2026-12-23

- Les personnes qui ne sont pas propriétaires ne voient plus d'avertissement à tort (document à mettre à jour, colonnes manquantes, règles à installer) : Grist leur masque ces informations, le widget ne peut pas conclure.
- Tableau plus large que l'écran : il défile aussi au clavier dans Safari.
- Chaque écran a son adresse et son titre : le bouton Retour du navigateur fonctionne et une page se partage par son lien (hors de Grist ; dans Grist, l'adresse visible reste celle du document). Le mode affichage ne remplit pas l'historique.
- Un champ obligatoire vide ou mal rempli est signalé sous le champ, et le curseur s'y place.
- Clavier et lecteurs d'écran : à chaque changement d'écran, le titre reçoit le focus ; il est repris dans le titre de l'onglet du navigateur. Seuls les messages courts sont annoncés, pas la page entière.
- Thème clair, sombre ou automatique : un seul choix dans le pied de page, commun à tous les widgets.
- Priorités et points chauds : bouton « Modifier », gestes centrés à droite du bloc.
- Pilotage : suivi des signalements par mois (ouverts, résolus, délai moyen) ; chaque nombre ouvre la liste à traiter.
- Pied de page : liens obligatoires (mentions légales, données personnelles, cookies) et déclaration d'accessibilité à renseigner dans « En-tête et pied » ; la déclaration suit le modèle officiel et s'affiche depuis la mention du pied de page. L'onglet Publication signale ce qui manque pour une page publique.
- Volets dépliants : présentation de l'accordéon du DSFR.
- Écrans : navigation principale du DSFR, sur une seule ligne, y compris sur téléphone.
- Éditeur : la barre et ses rubriques suivent le DSFR (navigation principale, puis onglets posés sur le panneau) ; « Enregistrer » est centré dans sa ligne ; sur un écran étroit, la navigation passe dessous et défile.
- Météo : cinq jours affichés par défaut (dix auparavant ; un nombre déjà réglé est conservé), et le jour présent toujours visible.
- Météo : les jours affichés se choisissent un par un dans les réglages (du lundi au vendredi par défaut). L'ancienne case « samedi et dimanche » est reprise.
- Date de l'en-tête sans majuscules.
- Réglages des écrans : un écran à la fois, choisi dans une liste ; boutons alignés sur le champ du titre.
- Boutons des signalements et des priorités alignés à gauche avec le texte.
- Champs d'une même rangée alignés, quelle que soit la longueur des libellés et des aides.

## 2026-12-22 (corrections issues de l'audit)
- Correction : une météo dont le statut a été renommé dans Grist, avec un commentaire, n'arrête plus l'écran.
- Tableaux larges : le défilement horizontal est possible au clavier.
- Réglages : fermer ou recharger la page avec des réglages non enregistrés demande une confirmation. (Changer de page dans Grist retire le widget sans prévenir : aucun widget ne peut l'empêcher.)
- Accessibilité des réglages : la rubrique ouverte est annoncée comme titre et comme zone principale de la page.
- Téléphone : les sous-rubriques des réglages s'affichent sous les onglets, et non plus au-dessus ; plus de débordement en largeur.
- Pages publiques : un bandeau prévient quand le document affiché est hébergé sur un serveur qui n'est pas reconnu comme un serveur de l'administration (`commun/instances.js`). Rien n'est bloqué. Copie hébergée ailleurs : ajoutez votre serveur à la liste.
- Politique de sécurité : jsDelivr n'est plus autorisé.
- Publication : contrôle rapide des pages (`tests/test_fumee.py`), étiquette à chaque version stable (`outils/publier-version.sh`) et retour arrière (`outils/revenir-version.sh`).

## 2026-12-18 (détail du compteur de visites)
- `commun/configuration.js` recopié (option facultative `detail` de l'onglet Statistiques, sans effet sur cet outil).
- Compteur de visites : `commun/visites.js` recopié (nouvel appel facultatif `VisitesLab.evenement()` pour compter une action sur un élément ; colonnes `Action` et `Element` de la table `Visites`, ajoutées par le bouton *Activer le suivi détaillé* de l'onglet Statistiques ; un document sans ces colonnes continue de fonctionner tel quel). Cet outil ne compte aucun élément : rien ne change pour lui ; la case du détail se règle dans l'onglet Statistiques quand il en a un.

## 2026-12-15 (Correctif éditeur de page)
- Éditeur de page (bloc-marque, boutons, pied) : un clic sur un bouton n'est plus perdu quand un champ de saisie d'image vient de perdre le focus

## 2026-12-15 (réglages en sous-onglets)
- Réglages répartis en sous-onglets pour trouver la bonne rubrique plus vite. *Général* regroupe l'essentiel et le réglage *Document de démonstration* ; les autres sous-onglets portent chacun une famille de réglages. Aucun réglage n'est retiré ni renommé : les documents existants gardent leurs valeurs.

## 2026-12-15 (bloc-marque par défaut)
- Bloc-marque « République française » affiché par défaut dès l'installation (en-tête et pied de page). Il se modifie ou se retire dans *En-tête et pied*. Un bloc-marque déjà vidé volontairement reste vide.

## 2026-12-15 (document de démonstration)
- Réglage *Document de démonstration* (Réglages › Général) : quand il est coché, les lignes ajoutées par le widget portent une identité fictive (`demonstration@exemple.fr`, « Démonstration ») au lieu de l'adresse et du nom de la personne connectée. Un bandeau le rappelle. Décoché par défaut : rien ne change dans les documents existants. Même réglage et même bandeau que grist-projet, grist-annuaire et grist-consultation.
- Toutes les écritures passent par le lot commun (`commun/demonstration.js`), qui lit dans le document les colonnes remplies à la création avec la personne connectée.

## 2026-12-09 (espacement et débordements)
- Mise en page : correction d'un défaut qui collait ou faisait chevaucher les champs, cases à cocher et boutons. Dans un volet repliable (`<details>`), Chrome récent faisait déborder chaque champ de 2 rem sur son voisin ; les champs gardent maintenant leur largeur. Les cases à cocher qui se suivent, un champ suivi d'un bouton et les grilles de champs ont un espacement régulier (fichier partagé `commun/espacement.css`).
- Écrans étroits (520 px et moins) : plus de défilement horizontal de la page ; les onglets de la barre passent sur leur propre ligne et défilent, les tableaux défilent dans leur cadre.
- Management : la météo défile dans son cadre sur écran étroit ; les écrans et zones de réglages ne se collent plus.


## 2026-12-03 (statistiques de visite)
- Onglet *Statistiques* dans l'éditeur : visites des pages du document (pages publiques et vues dans Grist) par jour ou par mois, par heure et par page. Compteur commun à tous les widgets (`commun/visites.js`) : une table `Visites` et un formulaire publié (droit d'ajout seul), créés d'un clic ; rien qui identifie une personne (ni adresse, ni cookie) ; robots déclarés, navigateurs pilotés et pages restées moins de 3 secondes sans action non comptés. Facultatif : sans mise en route, rien ne change. Le formulaire technique créé porte un titre explicite (« Compteur de visites », à ne pas remplir).

## 2026-12-02 (passerelles entre outils)
- Passerelle avec l'annuaire : Réglages › Deux niveaux propose de reprendre comme équipes les structures d'un type choisi (table `Structures`). Les équipes restent une liste de choix : règles d'accès inchangées.
- Tables partagées : `Structures` (lecture) et `Signalements` (lus par grist-reunion pour l'ordre du jour).

## 2026-11-30 (page d'usage)
- Correction : en page d'usage, les boutons de l'outil ne répondaient plus. L'écoute des clics était posée sur la coque de réglages, dont l'outil sort en page d'usage ; elle est désormais posée sur le document entier.
## 2026-11-28 (formulaire public)
- Le README ne conseille plus de brancher un formulaire public sur `Signalements` : Grist laisse un formulaire publié écrire toutes les colonnes de sa table, sans tenir compte des règles d'accès, ce qui permettait à n'importe qui d'escalader un signalement jusqu'au pilotage ou d'écrire au nom d'une équipe.
- *Réglages › Données* signale un formulaire Grist publié sur une table de l'outil (`Signalements`, `Priorites`, `Charge`, `Affectations`…).
## 2026-11-28 (affectations : rôle de manager, plusieurs équipes par personne)
- Nouvelle table **`Affectations`** (une ligne par personne : `Email`, `Nom`, `Equipes`, `Manager_de`), créée à l'installation ou par le bouton *Créer la table Affectations*. Une personne peut appartenir à plusieurs équipes (par exemple son bureau et l'équipe des managers) ; être manager d'une équipe vaut appartenance.
- **Faille corrigée** : la version précédente s'appuyait sur `Personnes.Equipe`, modifiable par un éditeur autorisé à corriger sa fiche, qui pouvait ainsi se placer dans l'équipe des managers. `Affectations` n'est modifiable que par les propriétaires.
- **Rôle de manager** : seuls les managers d'une équipe publient, modifient et retirent ses priorités et qualifient sa tension de charge ; une priorité sans équipe est publiée par les managers de l'équipe des managers. Le widget n'affiche ces formulaires qu'aux managers concernés.
- Règles par équipe complétées : personne n'écrit au nom d'une équipe dont il n'est pas membre ; l'équipe des managers lit toutes les équipes sans modifier leurs lignes et traite les escalades ; `Actions_reunion` filtrée par équipe ; affectations illisibles pour une personne non affectée et pour le visiteur d'un document public ; chacun ne voit que ses propres équipes et son rôle.
- Documents préparés avec la version précédente : bouton *Reprendre ces équipes dans Affectations* (copie de `Personnes.Equipe`, `Personnes` inchangée) et bouton *Mettre à jour les règles d'accès* (remplace les règles de la version précédente de l'outil, garde celles posées par ailleurs). Fichier partagé `commun/donnees.js` : mise à jour des règles d'une version précédente et des attributs d'utilisateur.
- Refus de Grist : le widget affiche le message de la règle d'accès au lieu du message technique.
- Vue sans équipe : on n'y qualifie plus de tension ni ne répond sur la charge (une ligne sans équipe n'était lue que par les propriétaires).
- Les tables créées par l'outil ont des colonnes de saisie (et non des colonnes de formule vides, défaut de Grist).
- Vérifié dans Grist avec *Voir en tant que* : agent, manager, cheffe de bureau membre de deux équipes, responsable du pilotage, adresse saisie avec des majuscules, mise à jour depuis les règles précédentes, document d'espace importé portant déjà d'autres règles.

## 2026-11-28 (deux niveaux : équipe et pilotage)
- Deux niveaux dans un même document : chaque vue Personnalisée choisit le niveau **Équipe** ou **Pilotage** et son équipe (*Réglages › Général › Cette vue Grist*, option de la vue Grist, comme l'éditeur ou la page d'usage). À l'installation, le niveau de la vue se choisit avant de créer les tables.
- Niveau Équipe : nouvelle zone **Priorités et points chauds** (table `Priorites`, publiées par le manager, avec date de fin) ; signalements, actions et météo filtrés par équipe (une ligne sans équipe vaut pour toutes) ; décisions du point notées comme actions dans `Actions_reunion` ; nouvelle zone **Charge de travail vécue** (table `Charge`, désactivée par défaut, avertissement sur l'avis du délégué à la protection des données) : répartition de la semaine, raisons sans nom sauf choix de l'agent, tendance des dernières semaines, une réponse par personne et par semaine ; nouvelle zone **Tension de charge**, qualifiée par le manager pour le pilotage (table `Tensions_charge`).
- Niveau Pilotage : zones **Escalades et arbitrages** (signalements escaladés au-delà de l'équipe et demandes d'arbitrage) et **Tension par équipe** (équipes × semaines) ; chiffres clés propres au pilotage. La table `Charge` n'est jamais lue à ce niveau.
- Signalements : colonnes `Equipe` et `Nature` (Problème, Demande d'arbitrage).
- Météo facultative : case *Afficher la météo du jour* ; masquée pour un nouvel espace, gardée telle quelle pour un document existant.
- Écrans composés à la main propres à chaque niveau (`ecrans` et `ecransPilotage` dans la configuration).
- Document existant : bouton *Ajouter les tables et colonnes des deux niveaux* ; bouton *Préparer l'affectation des équipes* (colonnes `Email` et `Equipe` de `Personnes`, ou création de la table). Rien n'est retiré ni renommé.
- *Réglages › Données* : règles d'accès proposées et installables (charge vécue, lecture par équipe avec un attribut d'utilisateur `Membre`, pilotage limité aux escalades et arbitrages). Fichier partagé `commun/donnees.js` : prise en charge des attributs d'utilisateur.
- Page publique : jamais de charge vécue ni de tension de charge, même si un écran les contient ; ces tables ne sont pas lues.
- Correction : les cases à cocher de premier niveau des réglages (*Afficher le samedi et le dimanche*) provoquaient une erreur et n'étaient pas prises en compte.
- Après l'installation ou l'enregistrement, les réglages se mettent à jour (équipes proposées, tables à ajouter).
- Les colonnes ajoutées à une table existante sont des colonnes de saisie (et non des colonnes de formule vides, comportement par défaut de Grist).
- Écran d'installation : il annonce les quatre tables créées.
- Enregistrer les réglages ne fige plus les écrans automatiques : tant qu'ils ne sont pas retouchés, la composition suit le document (par exemple, la zone de charge vécue apparaît quand on l'active). Constaté dans Grist.
- Charge vécue : chaque niveau affiche son nombre de réponses et sa part (en %) sur une ligne.
- Vérifié dans Grist (document de test, *Voir en tant que*) : un agent de l'équipe Accueil ne lit que la charge et les signalements de son équipe, ne voit pas l'auteur des réponses anonymes et enregistre sa propre réponse ; le pilotage ne lit aucune ligne de `Charge` et voit les escalades, les arbitrages et la tension de toutes les équipes.
- Démonstration : deux équipes fictives, priorités, charge et tension ; `?niveau=pilotage` pour voir le niveau Pilotage.

## 2026-11-28 (statut de l'éditeur)
- Barre de l'éditeur : le statut affiche « Non enregistré » (au lieu de « Modifications non enregistrées »), plus court ; la barre ne passe plus sur deux lignes sur un écran étroit.

## 2026-11-27 (accès au document)
- Barre de l'éditeur : le nom du widget et son statut restent sur une ligne ; la barre ne change plus de hauteur quand le statut passe à « non enregistré ».
- Dans Grist, quand le widget ne peut pas lire le document (accès complet non accordé, ou compte sans droit de lecture), un message le dit et indique quoi faire, au lieu d'un outil vide ou d'un écran d'installation. Contrôle commun, dans `commun/barre.js`.

## 2026-11-27 (Réglages › Données)
- Nouvelle rubrique *Réglages › Données* (fichier partagé `commun/donnees.js`) : tables partagées avec les autres outils, état des règles d'accès, colonnes de lien.
- Nom affiché dans la barre de l'éditeur : « Widget management ».
- Colonnes de lien calculées, ajoutées sur demande : `Signalements.Responsable_fiche`, `Signalements.Signale_par_fiche`, `Meteo.Saisi_par_fiche` (vers `Personnes`). Le texte saisi est gardé.

## 2026-11-27 (barre commune de l'éditeur)
- Barre commune à tous les widgets (fichier partagé `commun/barre.js` et `commun/barre.css`) : nom du widget et statut à gauche, onglets Réglages, En-tête et pied, Aperçu, Publication au centre, Enregistrer à droite ; barre collante en haut de l'écran.
- L'outil n'a plus d'onglet à son nom : il s'utilise dans l'Aperçu, ouvert par défaut, avec l'en-tête et le pied de page (affichés une seule fois). Les rubriques propres à l'outil sont des sous-onglets de Réglages quand il y en a plusieurs.
- Liens et boutons « Réglages » ou « Configurer » de l'outil masqués : la barre suffit.
- Même lien, deux affichages : chaque vue Grist choisit, dans Publication, l'éditeur du widget ou la page d'usage (l'outil avec son en-tête et son pied, sans barre, avec un lien « Éditer le widget »). Le choix est une option de la vue Grist ; par défaut, l'éditeur s'affiche comme avant.
- Affichage de la vue : après « Appliquer à cette vue », un texte rappelle de cliquer sur Enregistrer en haut de la vue Grist pour garder le choix (vérifié dans Grist).

## 2026-11-27 (adresse refusée)
- Publication : une adresse de page contenant l'identifiant long du document est refusée avec un message qui explique quoi copier (Grist ignore la page dans ce cas).

## 2026-11-27 (barre stable)
- Barre de réglages : la place du bouton Enregistrer est réservée sur l'onglet de la vue, la barre ne saute plus d'un onglet à l'autre.

## 2026-11-27 (publication réservée)

### Ajouté

- Onglet Publication : section « Lien réservé aux personnes invitées » (collez l'adresse de la page Grist, le lien plein écran se construit, au choix en consultation seule ou avec saisie) et rappel de la différence entre page publique et lien réservé.

## 2026-11-27 (cohérence de la barre de réglages)

### Corrigé

- Le bouton Enregistrer est aligné sur la barre d'onglets, les onglets sont centrés et la pastille « Enregistré / Non enregistré » reste visible sur toutes les pages.

## 2026-11-26 (tables déjà présentes dans le document)

### Corrigé
- Si le document contient déjà une table du même nom que celles de l'outil (`Meteo`, `Signalements`), créée à la main ou par un autre outil, le widget la croyait prête et n'ajoutait pas les colonnes qui lui manquent : les informations ne s'affichaient pas et les enregistrements échouaient, sans message. Le widget signale maintenant les colonnes manquantes et propose « Ajouter les colonnes manquantes ». L'installation complète aussi les tables déjà présentes. Rien n'est renommé ni supprimé.

### Ajouté
- Conseil affiché : si une de vos colonnes contient déjà l'information sous un autre nom, renommez-la dans Grist avec le nom attendu, ses données seront reprises.

## 2026-11-26 (style commun de configuration)

### Corrigé
- Configuration : sur l'onglet de l'outil, le style commun masquait par erreur tout champ dont l'identifiant finit par « -etat » (dans grist-projet : le filtre « État » de la banque et la liste « État » du formulaire de projet). Seul le badge « Enregistré » de la barre est maintenant masqué. Rien à refaire : rechargez la page.

## 2026-11-26 (correctif : tableaux de bord dans la version v1)

### Corrigé
- Adresse `/v1/` : les modules de grist-graphique (tableaux de bord, graphiques) ne se chargeaient plus (chemin doublé `grist-graphique/v1/v1/`, erreur 404). Le bloc « Tableau de bord » affichait « Les modules de grist-graphique n'ont pas pu être chargés ». Rien à refaire dans vos documents : rechargez la page.
- Script de version (`outils/figer-version.sh`) : relancé plusieurs fois, il ne double plus le chemin.

## 2026-11-25 (mention de conception)

### Ajouté
- Mention discrète en pied de page, sur l'outil comme sur ses pages publiques : « Widget conçu par le Lab 17 bis, le laboratoire d'innovation publique de l'académie de Reims ».

## 2026-11-25 (aperçu réel)

### Amélioré
- Onglet « Aperçu » de la configuration : il montre maintenant l'outil de management visuel elle-même, entre l'en-tête et le pied de page, au lieu d'un exemple fixe. Les réglages en cours de saisie, même non enregistrés, s'appliquent le temps de l'aperçu ; en quittant l'onglet, l'outil revient à ses réglages enregistrés.
- Dans l'aperçu, l'outil est réellement actif : ce que vous y faites s'applique au document. Un message le rappelle.

## 2026-11-25 (audit de sécurité)

### Sécurité
- Les liens venant des données ou des réglages sont vérifiés par le navigateur lui-même : une adresse déguisée (« java⇥script: » avec tabulation, retour à la ligne ou caractère de contrôle) n'est plus acceptée. Elle permettait, sur le portail, d'exécuter du script au clic depuis une adresse fabriquée.
- Politique de sécurité de contenu stricte : seuls les scripts du site, l'API Grist et les scripts de la page connus par leur empreinte peuvent s'exécuter. L'évaluation de texte (« unsafe-eval ») reste permise : l'API officielle de Grist en a besoin (sans elle, les widgets restaient bloqués sur « Chargement… » dans Grist le 25/11 au matin). Un script injecté (lien javascript:, attribut onerror…) est bloqué même si un filtre le laissait passer.
- Page publique : message clair si le document Grist est injoignable (au lieu de « Failed to fetch »).

## 2026-11-24 (durcissement)

### Sécurité
- Les pages ajoutent une politique de sécurité de contenu minimale (pas d'objets embarqués, pas de balise base).
- Les pages publiques n'acceptent plus qu'un lien de document Grist en https (http seulement pour localhost, en développement).

## 2026-11-24 (message de lecture publique)

### Corrigé
- Page publique : quand une table est masquée par les règles d'accès du document, le message nomme la table et explique la cause (erreur 403), au lieu de demander si le document est partagé. Comportement vérifié sur un vrai document Grist : une table refusée au public répond 403, une colonne refusée disparaît des lignes, les personnes connectées gardent leurs droits.

## 2026-11-24 (règles d'accès)

### Corrigé
- Page publique : une table ou une colonne masquée par les règles d'accès du document (par exemple les adresses de courriel) n'empêche plus d'afficher le reste de la page.

### Ajouté
- Documentation de la page publique (README) : réglages, ce qui est lu, ce qui reste caché, règles d'accès à poser.

## 2026-11-24 (page publique)

### Ajouté
- Page publique en lecture seule : les écrans du management visuel (synthèse, météo, signalements, actions, réunion, projets, tableaux), sans saisie. L'adresse `index.html?public=1&doc=<lien du document Grist>&table=Meteo` l'affiche sans compte Grist.
- Module commun `commun/grist-public.js` (et `.css`) : lit le document par l'API REST de Grist, en lecture seule, sans compte.
- Onglet Publication : saisissez le lien du document Grist partagé en lecture publique, l'outil construit le lien de la page publique, à copier ou à ouvrir ; le lien est enregistré avec les réglages.
- Option `integre=1` : page sans en-tête ni pied propres, pour l'intégrer dans un autre site.

## 2026-11-24 (documentation)

### Modifié
- Documentation : l'outil de consultation s'appelle désormais `grist-consultation` (ancien nom `grist-decision`).

## 2026-11-24 (barre d'onglets permanente)

### Modifié
- Le widget s'ouvre désormais sur une barre d'onglets, comme le catalogue et le questionnaire : *Management visuel*, puis les onglets de réglages, En-tête et pied, Aperçu, Publication. L'outil lui-même est le premier onglet.
- Le bouton « Configurer » laisse la place à la barre d'onglets ; les anciens liens et boutons « Réglages » restent actifs et ouvrent l'onglet Réglages.
- L'enregistrement des réglages reste dans la colonne de configuration existante : rien à migrer.

## 2026-11-24

### Ajouté
- Bouton « Configurer » en haut de l'outil : ouvre une page de configuration unique en quatre onglets (Réglages, En-tête et pied, Aperçu, Publication). L'ancien lien « Réglages de l'espace » en bas de page reste actif.
- Module commun `commun/configuration.js` et `commun/configuration.css`, partagé avec les autres widgets de la famille.
- Onglet Aperçu : l'en-tête et le pied de page tels qu'ils seront affichés, avec les réglages en cours, même non enregistrés.
- Onglet Publication : explique que l'outil est réservé aux personnes connectées, comment inviter l'équipe, et donne l'adresse du widget à copier.

### Modifié
- Les réglages existants (écrans, zones, rubriques, escalade, délais, en-tête et pied) sont conservés tels quels, dans la colonne `Config_management`.
- Modifier la liste des écrans ou des zones garde l'onglet ouvert et marque les modifications comme non enregistrées.
- En mode démonstration, la page de configuration est visible mais n'enregistre rien.

## Versions antérieures

Voir l'historique des commits.
