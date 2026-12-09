# Plan de refonte — site RK Développement

Rédigé le 9 décembre 2026. Statut : **refonte construite sur la branche `refonte`, en attente de validation avant mise en ligne**. La branche `main` et le site en ligne sont inchangés.

## 1. Objectif

Passer d'un portfolio de freelance (une seule longue page) à un **portail d'éditeur de logiciels**, avec BREACHCUT comme produit phare, AutoCalc OptiDevis et Cap'taine comme produits disponibles, et une offre « sites web » pour les commerces locaux.

## 2. Ce qui ne va pas aujourd'hui

- Apparence de template généré par IA : fond bleu nuit, vert néon, titre en dégradé, police « code », compteurs.
- Faux témoignages (Jean Dupont, Marie Laurent, Pierre Martin) : à supprimer, risque légal et de crédibilité.
- « Sites clients livrés » alors que ce sont des maquettes de démonstration.
- Chiffres invérifiables : 450K+ lignes de code, barres « 95 % complet », « Développeur Expert », « chiffrement militaire ».
- Accents absents dans tout le texte.
- Lien EN cassé (index-en.html n'existe pas), pas de vrai formulaire de contact, promos SEO « -40 % » mal calculées.
- Projets perso (Decoded, Janus, Lux Aeterna, livres-jeux) au même niveau que les produits professionnels.

## 3. Arborescence cible

| Fichier | Rôle |
|---|---|
| `index.html` | Accueil : accroche, produits, sites web, à propos, contact |
| `produits/breachcut.html` | Page produit BREACHCUT, statut « Prochainement », inscription pour être prévenu |
| `produits/autocalc.html` | Page produit AutoCalc OptiDevis, lien vers son site |
| `produits/captaine.html` | Page produit Cap'taine, lien vers cap-tain.fr |
| `sites-web.html` | Offre sites vitrines, 3 tarifs « à partir de », réalisations |
| `labo.html` | Projets personnels (Decoded, Janus, Lux Aeterna, livres-jeux, RK Music Records), lien discret en pied de page |
| `a-propos.html` | Parcours réel, photo, Castillon-la-Bataille |
| `contact.html` | Coordonnées et lien e-mail |
| `mentions-legales.html`, `cgv.html`, `politique-confidentialite.html` | Conservées, remises au nouveau style |
| `assets/css/site.css`, `assets/js/site.js`, `assets/img/` | Style, script et images communs |

## 4. Décisions déjà validées

- Fast Food Houcine remplace Royaume des Sandwiches, en première position des réalisations.
- MS Piscine et LC Rénovation restent, étiquetés « maquette de démonstration ».
- CareLink et FixMate restent, avec un médaillon « En développement ».
- Projets personnels regroupés dans la page Labo.
- Tarifs réduits à trois lignes : site vitrine à partir de 800 €, boutique en ligne à partir de 2 500 €, maintenance à partir de 150 € / mois.
- Contact par simple lien e-mail, comme sur Cap'taine (riisalthkraal@gmail.com) : pas de formulaire ni de service tiers.
- AutoCalc OptiDevis affiché à 300 € en licence à vie.
- Logo `<RK/>` conservé, en version sobre (lettres noires, chevrons vert profond).
- Logos et captures d'origine des logiciels conservés ; BREACHCUT reprend l'identité de `docs/maquettes` de son projet (bouclier marine, trait orange, étiquette A–G, jamais le mot « DPE »).
- Vestiaire : non annoncé pour l'instant (à confirmer).

## 5. Supprimé

Faux témoignages, compteurs, barres de pourcentage, « Projets en développement » (AppForge, MatchPro IA, LocaMalin), newsletter, promos -40 %, sélecteur FR/EN, FAQ générique, grille des 11 tarifs, section « Compétences & technologies ».

## 6. Direction visuelle

- Fond clair, texte presque noir, une seule couleur d'accent (vert profond).
- Titres en Archivo, texte en Inter.
- Vraies captures d'écran des produits et des sites, aucune illustration décorative.
- Étiquette de sécurité A–G pour BREACHCUT, cohérente avec la direction « rapport d'expert » du produit.
- Maquettes : accueil et page BREACHCUT (voir le lien donné dans la conversation).

## 7. Technique

- HTML/CSS statique, sans framework, hébergé sur GitHub Pages comme aujourd'hui.
- Un seul fichier CSS et un seul fichier JS partagés par toutes les pages.
- Polices hébergées dans le dépôt (pas d'appel à Google Fonts) et suppression de Font Awesome : plus rapide et sans transfert de données vers un tiers.
- Contact et « être prévenu du lancement » : liens e-mail avec objet prérempli, aucun formulaire.
- Référencement : titres et descriptions par page, sitemap mis à jour, données structurées conservées et corrigées, anciennes ancres (#portfolio, #tarifs) redirigées vers les nouvelles pages.
- Accessibilité : contrastes suffisants, navigation au clavier, textes alternatifs.

## 8. Déroulé

Travail dans ce dossier, sur une branche `refonte`. La branche `main` et le site en ligne ne bougent pas avant la validation finale.

1. **Socle** : CSS commun, en-tête, pied de page, page d'accueil. → validation sur le PC.
2. **Produits** : pages BREACHCUT, AutoCalc, Cap'taine. → validation.
3. **Sites web, Labo, À propos, Contact**. → validation.
4. **Pages légales**, sitemap, données structurées, vérification des liens, test mobile.
5. **Mise en ligne** : fusion dans `main` et push, uniquement après accord.

## 9. Questions ouvertes

1. Vestiaire : confirmé absent du site pour l'instant ?
2. Logo AutoCalc en grande taille à retrouver (celui du dépôt fait 150 px).
3. Adresse e-mail : le site actuel affiche Riisalthkarral@gmail.com, Cap'taine affiche riisalthkraal@gmail.com. Laquelle est la bonne ?

## 10. État au 9 décembre 2026 (soir)

Fait, sur la branche `refonte` (commit local, rien de poussé) :

- 12 pages : accueil, 3 pages produit, sites web, labo, à propos, contact, mentions légales, CGV, confidentialité, 404.
- Style commun `assets/css/site.css`, polices hébergées dans `assets/fonts/`, aucun JavaScript, aucun appel à un service tiers.
- Anciens fichiers retirés : `styles.css`, `script.js`, `create_english_version.py`, `logo-rk.svg`, `logo-rk-dark.svg`.
- Sitemap, robots.txt, favicon et image de partage refaits.
- Contrôles passés : aucun lien interne cassé, aucune image manquante, pas de débordement horizontal en 1360 px ni en 390 px.

Pages légales : texte d'origine conservé, avec trois mises à jour — adresse e-mail corrigée, suppression de la newsletter, des formulaires et de Formspree (qui n'existent plus), et mention exacte de l'hébergement chez GitHub aux États-Unis.

### Modifier le site ensuite

L'en-tête, le pied de page et le contenu de toutes les pages sont produits par `docs/outils/build_site.py`. Pour changer un texte ou ajouter une page (Vestiaire, par exemple) : modifier ce fichier, puis lancer `python docs/outils/build_site.py .` depuis la racine du dossier. Une retouche faite à la main dans un fichier HTML serait écrasée à la prochaine génération.

### À régler par David avant ou après la mise en ligne

1. **SIRET** : les mentions légales indiquent « en cours d'immatriculation », comme avant. À remplacer par le numéro dès qu'il existe.
2. **Adresse postale** : les mentions légales d'un site professionnel doivent en principe indiquer l'adresse de l'éditeur. Seule la commune est indiquée.
3. Logo AutoCalc en grande taille.
4. Vestiaire : absent du site pour l'instant.
5. Fast Food Houcine : remplacer le lien par son adresse définitive après sa mise en ligne officielle.
