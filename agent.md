# REPRIZ

- Site web : https://repriz.net
- Dépôt GitHub : https://github.com/slotz-star/repriz-website
- Domaine : repriz.net, géré chez Gandi avec Gandi LiveDNS.
- Conserver les URL, textes, dates, auteurs et métadonnées existants lors de la migration.
- La production reste bloquée tant que des URL historiques ne sont pas couvertes ; consulter `contenu/migration/correspondance-urls.csv`.
- Une seule page Contact et un seul formulaire commun. Les cartes des associés ouvrent leurs parcours.

## Comptes et publication

- Compte GitHub du dépôt : **slotz-star**.
- Compte Vercel à utiliser : **slotz-1606** — **slotz@nexus-log.fr** (confirmé par l’utilisateur).
- Espace Vercel observé dans cette session : **NEXUS**, slug `stefs-projects-87845125`, identifiant `team_jQaPTfRjeY55kKSBUcyBlKlj`.
- Ne pas utiliser le compte Vercel local `slotz-1395` / `slotz@bepilotz.fr` pour ce projet.
- Importer le dépôt original `slotz-star/repriz-website` ; ne pas créer une copie dans NEXUS-LOG.
- Le pied de page corrigé est dans le commit `c71f41a` sur GitHub.
- Projet Vercel existant confirmé par l’utilisateur : https://vercel.com/stefs-projects-87845125/repriz-website ; réutiliser ce projet, ne pas en créer un autre.
- Au 17 décembre 2026, ce projet n’a aucun déploiement. Sa connexion Git observée est `NEXUS-LOG/repriz-website`, différente du dépôt source demandé `slotz-star/repriz-website`. Ne pas recopier le code dans NEXUS-LOG sans instruction explicite.
- Framework du projet : Other. Build `npm run build` et sortie `dist` configurés.
- Le raccordement GitHub du compte slotz-star doit être autorisé et limité au dépôt concerné avant publication depuis ce dépôt.
- Les previews Vercel doivent rester non indexables ; l’origine canonique de production reste `https://repriz.net`.
- Ne pas modifier les DNS Gandi dans cette phase. Le domaine actuel reste en service.
- Aucun jeton, mot de passe, code d’authentification ou fichier `.env` dans ce document ni dans le dépôt.
