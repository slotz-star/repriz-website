# Site REPRIZ — version locale

34 pages statiques, charte issue de `../design.md` : sept pages de parcours, 15 articles, trois cas clients, quatre récits d’entrepreneurs, deux pages d’index une page Contact centrale et deux pages légales locales.

## Prévisualiser

Depuis la racine du projet :

```sh
python3 -m http.server 8787 --directory site --bind 127.0.0.1
```

Ouvrir http://127.0.0.1:8787/.

## Régénérer les pages

```sh
python3 scripts/construire-site.py
```

Le générateur lit les sept pages de `maquettes/`, puis lance `scripts/construire-contenus.py` pour les pages éditoriales. Les contenus et leurs dates originales sont archivés dans `contenu/editorial.json`, les captures publiques dans `contenu/sources/` et les correspondances d’URL dans `contenu/correspondance-urls.csv`.

Les articles et cas clients conservent leurs chemins historiques, auteurs, dates de publication et de mise à jour, titres et descriptions SEO. Les H1 répétés à l’identique dans le corps d’un article sont dédupliqués ; les autres H1 internes deviennent H2. Aucun contenu éditorial n’est remplacé par un résumé. Les vignettes utilisent des extraits et la totalité du texte figure dans chaque page.

Pour actualiser les sources publiques, avec accès réseau :

```sh
python3 scripts/importer-contenus.py --actualiser
python3 scripts/construire-site.py
```

Les couleurs et tailles des petits textes sont regroupées dans `site/tokens.css`. Les styles sont dans `site/styles.css` et `site/editorial.css`, les comportements partagés dans `site/site.js` et la recherche du blog dans `site/editorial.js`. Les animations du carrousel et du comparatif sont dans deux fichiers séparés. Les compteurs du bloc « Avant de vendre ou céder » ont leurs propres attributs, pour rester indépendants des graphiques.

Le générateur décline automatiquement les images via `scripts/optimiser-medias.py` (encodeur `cwebp` requis). Les originaux restent dans `contenu/medias-originaux/`, hors du dossier publié. Les variantes WebP sont dans `site/assets/images/`, avec un manifeste de provenance et de poids dans `contenu/medias-optimises.json`. Chaque image publiée reçoit `srcset`, `sizes`, largeur et hauteur.

## Médias et formulaires

Images, logo, vidéo décorative et polices provenant de repriz.net/repriz.pro. Provenance initiale : `assets/sources.json` ; images éditoriales : correspondance `assets` de `contenu/editorial.json`. Aucun média d’illustration ajouté depuis une banque externe.

Le portrait `stephane-studio` est une retouche demandée par l’utilisateur : fond gris harmonisé avec Hervé et Damien, contraste renforcé. Le portrait original et sa retouche sont conservés dans `contenu/medias-originaux/`. La retouche a été réalisée avec imagegen puis encodée en WebP.

Les cartes des associés affichent « Voir le parcours » et ouvrent leurs pages éditoriales : Hervé Lambert, Damien Feller et Stéphane Lotz. Le parcours d’Hervé provient de `https://repriz.net/fondateur_herve` ; quatre parcours sont réunis dans Cas clients, avec celui de Radu Gajos. Toutes les demandes de rendez-vous pointent vers `/contact/`, sans lien nominatif de contact. Cette page commune permet de préciser le projet et une préférence d’associé facultative, puis affiche un seul formulaire HighLevel : `Xo99djP1Uxv21fApvRMa`. Les parcours transmettent `situation=transmettre|reprendre|structurer`. `site/contact.js` valide ces valeurs, affiche un récapitulatif et renseigne les champs existants `associe` et `situation` du formulaire par ses paramètres publics de préremplissage. Leur présence effective dans l’iframe a été vérifiée, avec et sans préférence. Modifier les choix après ouverture demande de confirmer la remise à zéro des coordonnées éventuellement saisies.

Le lien vers le formulaire externe et une alternative par e-mail sont accessibles avant l’iframe. Sans JavaScript, le formulaire reste accessible par ce lien. Les profils obligatoires du service externe restent limités à ses trois options historiques : leur modification nécessite un accès à son administration, indisponible pendant cette passe. Un visiteur dont la situation n’est pas couverte est invité à écrire directement sans choisir un profil inexact. L’e-mail préparé reprend le projet et la préférence d’associé ; rien n’est envoyé automatiquement.

Aucune page de rendez-vous par associé n’est créée. Le formulaire de réunion d’information reste distinct. Les vidéos Tella et ce formulaire de réunion s’ouvrent au clic. Aucun formulaire n’a été soumis pendant la construction ; la réception et l’attribution des demandes n’ont pas été testées.

Les sommaires des articles sont repliables sur mobile et ouverts sur ordinateur. Les valeurs d’enquête restent lisibles pendant l’animation des trois compteurs ; le comparatif conserve son animation de barres avec des valeurs fixes. La construction ajoute une empreinte aux URL des CSS et scripts locaux pour renouveler les fichiers modifiés dans le cache.

Les exemples fictifs restent signalés comme situations types ; les photos métiers sont des illustrations sectorielles. Les pages sont en noindex pour la prévisualisation. Aucun changement du site public ; le code est préparé pour son envoi vers slotz-star/repriz-website.

Avant une mise en ligne : choisir les URL finales, établir les redirections, compléter les pages légales locales et valider l’attribution des demandes et les configurations des services tiers.
