# REPRIZ — Charte visuelle et principes de design

**Site analysé :** https://repriz.net/  
**Date du relevé :** 17 décembre 2026  
**Statut :** documentation de l'existant et recommandations pour la prochaine maquette. Ce document ne constitue pas une charte officielle fournie par la marque.

## 1. Périmètre et niveau de certitude

L'analyse repose sur l'observation du site public, les captures du navigateur, les styles calculés et les variables CSS accessibles. L'accueil a été examiné sur ordinateur et à une largeur mobile de 390 px ; la page CAP a servi de contrôle de cohérence sur ordinateur. Le menu mobile a été ouvert et son contenu vérifié.

Les dimensions indiquées sont des valeurs CSS relevées dans ces conditions, pas des dimensions universelles. Les familles typographiques sont celles des styles calculés ; cela ne constitue pas une vérification de chaque fichier de police effectivement téléchargé.

Le dépôt local ne contient pas le code source complet du site. Les composants et tokens décrits ici sont reconstruits à partir du rendu public, sans analyse exhaustive de l'application.

Deux statuts sont utilisés :

- **Observé** : valeur ou comportement effectivement relevé.
- **Recommandé** : proposition pour améliorer ou harmoniser la prochaine version, à distinguer de la charte actuelle.

Sources principales : [accueil REPRIZ](https://repriz.net/), [page CAP](https://repriz.net/cap), DOM et styles calculés de ces pages.

## 2. Identité visuelle générale

### Observé

Le site associe une présentation éditoriale sobre à quelques éléments graphiques affirmés :

- Une base claire, principalement gris très clair, avec du texte anthracite.
- Un orange terre cuite pour les actions principales et certains mots mis en évidence.
- Deux familles sans empattement : Outfit et Satoshi.
- Des titres de grande taille, généralement de graisse normale.
- Des boutons à ombre décalée nette, sans flou : un effet de relief graphique plutôt qu'une élévation diffuse.
- Des images de métiers, des portraits d'associés et une vidéo de réunion en arrière-plan du premier écran.
- Des illustrations géométriques de progression, notamment l'escalier de CAP.

**Lecture du design :** professionnel, accessible et concret, avec une dimension entrepreneuriale. L'orange et le relief des boutons apportent de l'énergie ; les fonds neutres et les grands espaces maintiennent la sobriété.

### Recommandé

Conserver ce socle reconnaissable pour la nouvelle page d'accueil. Une refonte de l'architecture ne nécessite pas de changer les polices, le logo ou la couleur principale. La priorité est de mieux organiser les trois parcours : structurer, transmettre et reprendre.

## 3. Logo

### Observé

Le logo visible associe un symbole géométrique orange et jaune à un mot-symbole sombre « repriz », dont le dessin présente des empattements. Le logo est utilisé comme une image ; la typographie du mot-symbole ne doit pas être assimilée à Outfit ou Satoshi.

- Position : en haut à gauche de l'en-tête.
- Hauteur affichée relevée : **40 px**.
- Proportions : largeur automatique.
- Fond : clair, sans cartouche coloré.
- Fonction : lien vers l'accueil.

Ressource observée : `/assets/repriz-logo-nbNLDHrs.png`. Le suffixe du fichier dépend du déploiement ; ce chemin n'est pas une référence d'asset permanente.

### Recommandé

- Réutiliser le fichier de marque, sans recomposer le mot-symbole avec une police approchante.
- Préserver les proportions et une zone libre autour du logo.
- Obtenir une version vectorielle et les variantes autorisées avant d'établir des règles officielles de taille minimale ou de réserve.
- Pour la maquette au trait, employer un bloc « Logo REPRIZ » ou une version monochrome validée.

## 4. Palette de couleurs

### Couleurs effectivement utilisées

| Rôle | Valeur relevée | Usage |
|---|---|---|
| Orange principal | **#CE622C** | Boutons principaux et mise en évidence dans les titres |
| Orange sombre | **#A14C21** | Ombre décalée des boutons orange |
| Anthracite | **#2B2B2B** | Texte principal, certains fonds et contours |
| Fond principal | **#F0F0F0** | Corps de page, en-tête et pied de page |
| Surface claire chaude | **#FCF9F8** | Certaines sections, cartes et texte des boutons orange |
| Gris de section | **#E6E6E6** | Sections de respiration et d'explication |
| Gris de texte secondaire | **hsl(0 0% 42%)**, environ **#6B6B6B** | Texte atténué selon les composants |
| Vert anis explicite | **#BFCE38** | Badge de rubrique, accents et certains liens |
| Orange explicite alternatif | **#CE602A** | Notamment indicateur actif du carrousel de témoignages |

L'orange du logo n'a pas été échantillonné dans le fichier graphique. Ne pas considérer automatiquement #CE622C comme sa valeur exacte.

### Tokens présents dans le thème

| Variable CSS | Valeur déclarée | Remarque |
|---|---|---|
| `--primary` | `20 65% 49%` | Correspond à l'orange #CE622C après conversion et arrondi |
| `--primary-dark` | `20 66% 38%` | Orange d'ombre #A14C21 |
| `--primary-foreground` | `15 40% 98%` | Surface claire chaude |
| `--background` | `0 0% 94%` | Fond gris clair |
| `--foreground` | `0 0% 17%` | Anthracite |
| `--card`, `--surface` | `15 40% 98%` | Surface claire chaude |
| `--muted` | `0 0% 90%` | Gris de section |
| `--muted-foreground` | `0 0% 42%` | Texte secondaire |
| `--secondary` | `43 80% 51%` | Jaune doré, environ #E6AD1E |
| `--accent` | `66 60% 51%` | Anis, environ #BECD37 ; légèrement différent du #BFCE38 explicite |
| `--brand-blue` | `222 40% 53%` | Bleu, environ #5774B7 ; déclaré, mais non dominant dans les vues contrôlées |
| `--ring` | `20 65% 49%` | Couleur de focus prévue dans le thème |

Les autres couleurs utilitaires du CSS ne constituent pas nécessairement des couleurs de marque. La présence d'un token ne prouve pas son utilisation visible sur chaque page.

### Recommandé

1. Réserver l'orange aux actions prioritaires et à une emphase limitée.
2. Garder l'anthracite comme couleur normale de lecture.
3. Utiliser l'anis et le jaune pour des repères secondaires, sans les multiplier sur une même zone.
4. Remplacer les variantes codées en dur par des tokens communs après validation de la palette.
5. Ne pas attribuer automatiquement une nouvelle couleur à chacun des trois parcours : les distinguer d'abord par leur intitulé, leur numéro et leur contenu.

## 5. Typographie

### Familles observées

| Fonction | Famille |
|---|---|
| Titres et grands textes | **Outfit** |
| Paragraphes, navigation et boutons | **Satoshi** |
| Repli | Polices système sans empattement |

Déclarations relevées :

```css
/* Transcription des familles observées, pas fichier source du projet. */
--font-heading: "Outfit", sans-serif;
--font-body: "Satoshi", -apple-system, system-ui, "Segoe UI", sans-serif;
```

### Échelle relevée

| Élément | Ordinateur | Mobile contrôlé | Style |
|---|---|---|---|
| H1 d'accueil | 72 px / interligne 90 px | 36 px / interligne 45 px | Outfit 400, capitales |
| H1 CAP | 60 px | Non relevé | Outfit 400, casse de phrase |
| H2 principaux | 48 px ; interligne 48 ou 60 px selon la classe | Non relevé précisément | Outfit 400 |
| H3 des cartes métiers | 18 px / 28 px sur ordinateur | Non relevé précisément | Outfit 400 |
| Texte courant | 16 px / 24 px | Même base déclarée | Satoshi 400 |
| Texte d'introduction | 18 px / 29,25 px | Adaptation de largeur observée | Satoshi 400 |
| Libellé de rubrique du hero | 14 px / 20 px | Retour à la ligne sur mobile | Satoshi 500, capitales, espacement 0,2 em |
| Badge de rubrique | 12 px / 16 px | Petit badge | Satoshi 700, capitales |
| Bouton principal du hero | 16 px | 16 px | Satoshi 700 |
| Bouton d'en-tête ordinateur | 14 px | Remplacé par le menu | Satoshi 700 |

Les titres observés ont un espacement légèrement resserré, environ **-0,02 em**. Le corps de page utilise un espacement d'environ **-0,01 em**.

### Recommandé

- Conserver le duo Outfit/Satoshi.
- Réserver les capitales aux rubriques courtes ; privilégier la casse de phrase pour le futur H1 et les titres longs.
- Maintenir une largeur de lecture proche des 540 px déjà utilisés pour l'introduction, à ajuster selon la grille.
- Harmoniser les interlignes des H2, aujourd'hui variables.
- Donner aux trois titres de parcours la même importance typographique.
- Éviter les retours à la ligne imposés qui deviennent inadaptés sur mobile.

## 6. Grille, espacements et rythme

### Observé

- Conteneur général : **1 280 px maximum**.
- Largeur de certains contenus éditoriaux : **768 px maximum**.
- Conteneur de FAQ : **1 024 px maximum**.
- Introduction du hero : paragraphe limité à **540 px**.
- En-tête fixe : **80 px de hauteur**, avec compensation en haut du premier écran.
- Sections principales : **96 px de marge intérieure verticale sur ordinateur**, **56 px sur le mobile contrôlé**.
- Marges latérales : valeurs de **16 à 32 px**, selon le conteneur.
- Grille des associés : **4 colonnes** sur ordinateur, classes prévoyant 2 puis 1 colonne sur des formats plus étroits.
- Écart entre les colonnes d'associés sur ordinateur : **32 px**.
- Pied de page : **5 colonnes** sur ordinateur.

Des différences de marges existent entre l'en-tête, le hero et les autres sections. La section des métiers et les témoignages allongent sensiblement la page.

### Recommandé

- Fixer une même ligne d'alignement pour le logo, les titres et les contenus principaux.
- Conserver une échelle d'espacement simple : **8, 16, 24, 32, 48, 56, 96 px**.
- Employer les grands espacements pour séparer les étapes de lecture, sans allonger inutilement les zones de décision.
- Placer les trois parcours avant les développements sectoriels.
- Sur mobile, afficher les trois parcours successivement plutôt que dans un carrousel.
- Pour trois options équivalentes, une grille de trois blocs peut être justifiée par la comparaison ; la lisibilité prime sur une recherche d'asymétrie décorative.

## 7. Boutons, liens et relief

### Bouton principal observé

- Fond orange #CE622C.
- Texte clair #FCF9F8, Satoshi 700.
- Hauteur : **56 px** dans le hero, **48 px** dans l'en-tête.
- Rayon : **4 px** dans le hero, **8 px** dans l'en-tête.
- Ombre nette : **4 px 4 px 0 #A14C21**.
- Transition : **200 ms**.
- État pressé prévu par les classes : déplacement de **2 px** horizontalement et verticalement, suppression de l'ombre.

### Bouton secondaire observé

- Fond transparent.
- Contour anthracite de **1 px**.
- Texte anthracite, Satoshi 700, **16 px**.
- Rayon de **4 px**.
- Présence possible d'un chevron à droite.

### Autres composants observés

- Liens de texte, parfois accompagnés d'une flèche.
- Boutons ronds de navigation du carrousel des métiers, **44 × 44 px**.
- Commandes de témoignages, certaines de **40 × 40 px**.
- Indicateurs de témoignages circulaires d'environ **10 px** visuels.
- Icônes de trait de la famille **Lucide**, avec un trait de **2 px** dans le SVG contrôlé.

### Recommandé

- Conserver l'ombre décalée comme signature, avec un usage mesuré.
- Harmoniser les rayons et la hauteur des boutons d'une même fonction.
- Réserver le bouton plein à la décision prioritaire de chaque bloc.
- Distinguer visuellement un lien d'exploration d'une demande de contact.
- Pour une navigation, utiliser un lien stylé en bouton ; éviter d'imbriquer un élément `button` dans un lien. **Cinq imbrications `a button` ont été relevées sur l'accueil.**
- Ne pas confondre la taille visuelle d'un point de carrousel et sa cible cliquable : contrôler la zone réellement activable.

## 8. Images, vidéo et illustrations

### Observé

**Premier écran :** vidéo décorative de réunion, configurée en lecture automatique, muette, en boucle et adaptée à la lecture intégrée sur mobile. Le média couvre son conteneur.

Traitement déclaré : saturation **0,55**, contraste **0,95**, opacité **0,5**. Un dégradé gris clair se superpose de gauche à droite, avec des opacités plus élevées derrière le texte. Ce traitement adoucit l'image et protège la lecture.

**Métiers :** photographies d'ateliers, de chantiers et d'activités, visuellement peu colorées. Format observé **4:3**, recadrage `object-fit: cover`. Elles sont réunies dans un carrousel horizontal, avec commandes précédente/suivante et pause.

**Associés :** portraits individuels, recadrés dans des blocs rectangulaires. La présence de personnes identifiables rend la promesse de proximité tangible.

**CAP :** escalier géométrique avec faces orange et jaune, contours clairs et effet de perspective. Il associe graphiquement accompagnement, étapes et progression.

### Recommandé

- Préférer des images propres à REPRIZ et à ses clients lorsque les droits sont disponibles.
- Conserver une direction photographique cohérente entre métiers et portraits.
- Garder les visages et les gestes importants lisibles dans les recadrages mobiles.
- Réutiliser avec parcimonie la géométrie du logo et de l'escalier comme langage d'illustration.
- Prévoir une image fixe de remplacement pour la vidéo, notamment en mode de mouvement réduit ou lorsque le média ne charge pas.
- Ne pas faire dépendre la compréhension d'un parcours de la lecture d'une vidéo.

## 9. Composants et structure de page

| Composant | Existant observé | Direction recommandée |
|---|---|---|
| En-tête | Logo, quatre liens de navigation, CTA orange ; menu mobile | Garder une navigation courte et un accès clair au contact |
| Hero | Grand titre à deux couleurs, vidéo en fond, texte, deux actions | Présenter le périmètre du cabinet et orienter vers les trois parcours |
| Repères de rubrique | Petits badges anis | Les employer pour le rythme, sans en faire des CTA |
| Cartes métiers | Images 4:3, texte court, accents colorés, défilement | Les placer après le choix du parcours et les preuves principales |
| Associés | Quatre portraits et descriptions | Conserver les personnes, raccourcir si nécessaire et expliciter leur apport |
| Parcours commercial | Cinq étapes numérotées | Expliquer la suite sans faire croire à un parcours obligatoire identique pour tous |
| Témoignages | Un témoignage affiché à la fois, navigation par commandes et points | Rendre visibles des preuves adaptées aux trois besoins |
| FAQ | Accordéons avec première réponse ouverte | Garder des questions concrètes et une commande clavier utilisable |
| Contact final | Section anthracite, texte clair et CTA | Conserver ce repère de conversion en vérifiant les contrastes |
| Pied de page | Fond clair, colonnes et informations de société | Simplifier les groupes si la nouvelle navigation le permet |

La section de contact sombre constitue une rupture visuelle volontaire à la fin de la page. Elle peut être conservée si son rôle reste constant ; il n'est pas nécessaire de supprimer ce contraste pour appliquer un style uniforme.

## 10. Animation et comportements

### Observé

- Apparition de sections par fondu et translation verticale.
- Transition relevée : **400 ms**, courbe `cubic-bezier(0.16, 1, 0.3, 1)`.
- Décalage initial de certaines sections : **16 px** vers le bas avec opacité **0**.
- Boutons : transitions courtes et classes d'état pressé.
- Carrousel des métiers : défilement, avec commande de pause présente.
- Vidéo de fond : lecture automatique en boucle.
- Sur mobile : présence d'un composant de contact fixe dans le DOM à un moment du contrôle ; ses conditions exactes d'apparition n'ont pas été auditées.

### Recommandé

- Conserver des animations discrètes, au service de la lecture.
- Respecter `prefers-reduced-motion` pour les révélations, carrousels et médias décoratifs. La gestion actuelle de cette préférence n'a pas été vérifiée.
- Prévoir un contenu visible en cas d'échec de JavaScript : l'état initial à opacité nulle ne doit pas masquer durablement l'information.
- Éviter le défilement automatique pour les trois choix de parcours.
- Vérifier qu'un éventuel CTA fixe ne recouvre ni les champs, ni les boutons, ni les informations essentielles.

## 11. Mobile et responsive

### Contrôles effectués

- Largeur de contrôle : **390 px**, hauteur **844 px**.
- En-tête maintenu à **80 px**, navigation remplacée par une commande de menu.
- Ouverture du menu vérifiée : les liens de navigation et le contact sont accessibles.
- H1 ramené à **36 px**, interligne **45 px**.
- Les deux CTA du hero passent sur des lignes distinctes.
- Le carrousel des métiers laisse apparaître une partie de la carte suivante, signalant un contenu horizontal.
- Aucune largeur globale excessive n'a été relevée à cet instant : `innerWidth` de 390 px et largeur de défilement du document de 375 px dans cet environnement.

Ce contrôle ponctuel ne vaut pas validation de tous les écrans, du zoom, de toutes les pages ou de tous les navigateurs.

### Recommandé

- Utiliser des marges latérales cohérentes entre sections.
- Adapter les CTA longs avec des retours à la ligne maîtrisés.
- Présenter structurer, transmettre et reprendre dans l'ordre de lecture vertical.
- Tester ensuite 320, 390, 768, 1 024 et 1 440 px, ainsi que l'agrandissement du texte.
- Vérifier la lisibilité du premier écran lorsque la vidéo est absente.

## 12. Accessibilité visuelle et sémantique

Les contrastes ci-dessous sont calculés à partir des couleurs opaques relevées. Ils n'incluent pas les variations d'image, les états au survol ou l'intégralité des opacités du site.

| Combinaison | Rapport calculé | Analyse |
|---|---|---|
| #2B2B2B sur #F0F0F0 | **12,42:1** | Très bon contraste pour le texte courant |
| #FCF9F8 sur #CE622C | **3,71:1** | Sous 4,5:1 pour les libellés de boutons de 14–16 px relevés |
| #BFCE38 sur #F0F0F0 | **1,52:1** | Insuffisant pour du texte informatif |
| #2B2B2B sur #BFCE38 | **8,16:1** | Bon contraste pour les badges |
| #6B6B6B sur #F0F0F0 | **4,68:1** | Acceptable pour le texte courant opaque ; à recalculer si atténué |

### Corrections recommandées

1. Ajuster le couple texte/fond des boutons orange : assombrir le fond ou choisir un texte suffisamment sombre, puis recalculer les états normal et survol.
2. Réserver l'anis sur fond clair à la décoration ; employer l'anthracite pour les liens lisibles, ou placer le texte sombre sur un fond anis.
3. Vérifier le focus clavier sur tous les composants. Des classes de focus existent sur les boutons principaux, mais le parcours clavier complet n'a pas été testé.
4. Ajouter ou vérifier le repère sémantique `main` : aucun élément `main` n'a été trouvé sur l'accueil contrôlé.
5. Corriger les imbrications interactives lien/bouton.
6. Contrôler les cibles de navigation des carrousels, les noms accessibles et la possibilité de les utiliser sans souris.

Ce relevé n'est pas un audit de conformité WCAG ou RGAA complet.

## 13. Points forts et points à harmoniser

### À conserver

- Le duo Outfit/Satoshi, qui donne une identité contemporaine sans effet technologique excessif.
- L'orange terre cuite et les neutres, immédiatement identifiables.
- La signature des ombres décalées, à employer avec mesure.
- Les portraits et l'évocation des métiers réels.
- Les illustrations de progression liées à la méthode et à l'accompagnement.
- La générosité des espaces et le confort de lecture des introductions.

### À harmoniser

- Les nuances d'orange et d'anis explicites par rapport aux tokens du thème.
- Les rayons des boutons d'une même fonction.
- L'alignement des conteneurs et les marges latérales.
- L'interligne des titres de section.
- La hiérarchie entre boutons de contact, liens d'exploration et événements.
- Les contrastes des petits textes et des CTA.

### À améliorer dans la future page

- Faire apparaître les trois besoins avant les développements sectoriels.
- Donner la même capacité de repérage aux dirigeants en poste, aux cédants et aux repreneurs.
- Raccourcir la distance entre l'accroche, le choix du parcours et une preuve pertinente.
- Réduire les mouvements concurrents autour des décisions importantes.

## 14. Base de tokens pour la prochaine maquette

Bloc de travail proposé, dérivé de l'existant. Les noms ci-dessous sont proposés et ne décrivent pas des variables actuellement présentes dans le dépôt. La couleur des CTA devra être ajustée après le choix de contraste.

```css
:root {
  --repriz-orange: #ce622c;
  --repriz-orange-shadow: #a14c21;
  --repriz-ink: #2b2b2b;
  --repriz-background: #f0f0f0;
  --repriz-surface: #fcf9f8;
  --repriz-muted: #e6e6e6;
  --repriz-muted-text: #6b6b6b;
  --repriz-lime: #bfce38;
  --repriz-gold: #e6ad1e;

  --repriz-font-heading: "Outfit", sans-serif;
  --repriz-font-body: "Satoshi", -apple-system, system-ui, sans-serif;

  --repriz-container: 80rem;
  --repriz-reading-width: 33.75rem;
  --repriz-radius-button: 0.25rem;
  --repriz-radius-card: 0.5rem;
  --repriz-shadow-action: 4px 4px 0 var(--repriz-orange-shadow);
}
```

Le rayon de carte proposé reste à valider selon la famille de composants : il ne remplace pas automatiquement tous les arrondis existants.

## 15. Application à la maquette au trait demandée

Cette section prépare le travail suivant ; elle ne constitue pas la maquette elle-même ni la validation de son architecture.

### Conventions recommandées

- Fond blanc, texte sombre, traits gris ; aucun code couleur pour distinguer les trois parcours à ce stade.
- Texte réel pour les titres, descriptions et CTA.
- Cadres barrés pour les emplacements de portraits, photos et illustrations.
- Style constant pour les boutons ; contour plus fort pour l'action prioritaire.
- Numéros 01, 02 et 03 et intitulés explicites pour les parcours.
- Annotations de conception en dehors du contenu destiné au visiteur.
- Une version ordinateur et une version mobile avec le même ordre de lecture.

### Intention par parcours

| Parcours | Situation à rendre reconnaissable | CTA de travail |
|---|---|---|
| Structurer son entreprise | L'organisation, les décisions ou les chantiers reposent trop sur le dirigeant | Voir comment structurer mon entreprise |
| Transmettre | Le dirigeant souhaite préparer l'entreprise, son successeur et sa place après | Préparer ma transmission |
| Reprendre | Le futur dirigeant prépare l'acquisition ou sa prise de fonction | Préparer ma reprise |

Ces intitulés sont des propositions éditoriales pour la maquette, pas des éléments relevés dans le design actuel.

## 16. Limites et prochaine validation

Restent à vérifier pour une charte d'exécution définitive : fichiers vectoriels et règles du logo, licences et fichiers de polices, inventaire complet des composants, états focus/survol/erreur, rendu des formulaires tiers, mouvement réduit et contrôle sur plusieurs navigateurs.

Les couleurs, proportions et composants du futur site devront être validés sur une maquette, puis vérifiés dans leur contexte réel. Aucun changement de design n'a été appliqué au site public lors de cet audit.

## 17. Règles d’exécution après les corrections d’accessibilité

La version locale utilise `site/tokens.css` comme source commune des couleurs. Les feuilles de composants consomment ces variables ; les valeurs de marque restent réservées aux rôles appropriés.

| Rôle | Variable | Valeur |
|---|---|---|
| Transmettre, grands titres et tracés | `--orange` | `#CE602A` |
| Reprendre, grands titres et tracés | `--blue` | `#5975B7` |
| Liens et petit texte orange | `--orange-dark` | `#A14C21` |
| Petit texte bleu | `--blue-text` | `#405C9B` |
| Texte secondaire sur surface claire | `--secondary` | `#5D5D5D` |
| Texte atténué sur surface claire | `--text-muted` | `#626262` |
| Texte secondaire sur surface sombre | `--secondary-on-dark` | `#D8D1CC` |
| Notes sur surface sombre | `--muted-on-dark` | `#BDB5AF` |
| Survol des liens sur surface sombre | `--link-on-dark` | `#F0B495` |

Les petits textes et notes restent à **13 px minimum**, sur ordinateur comme sur mobile. Les commandes de vidéo et les liens légaux ont une zone d’au moins **44 px de haut**. Les CTA orange avec texte blanc conservent une graisse 700 et une taille de 19 px lorsque la couleur vive exige le seuil de contraste des grands textes. Les questions des étapes utilisent les variantes foncées, même au survol.

Les originaux des images sont archivés hors du dossier publié. La construction génère des variantes WebP de 400, 800 et jusqu’à 1 280 px, sans agrandir les sources, puis renseigne `srcset`, `sizes`, largeur et hauteur. Les photos et la vidéo de marque restent celles validées.

Toutes les demandes de rendez-vous aboutissent à une seule page Contact et au formulaire central existant. Les parcours d’entrepreneurs restent des pages éditoriales et ne deviennent pas des pages de rendez-vous individuelles.

Après la critique du 17 décembre 2026 : la préférence d’associé reste facultative et modifiable avant de saisir les coordonnées. Les situations sont mises en avant dans les onglets ; leurs statistiques passent au second plan. Les légendes vidéo utilisent du texte blanc sur un voile sombre. Le sommaire des articles reste présent sur mobile sous forme repliable. Les compteurs du bloc « Avant de vendre ou céder » conservent leur animation, avec la valeur définitive également écrite dans la phrase associée.
