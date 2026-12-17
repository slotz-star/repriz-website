# REPRIZ — nouveau site

Site de conseil, transmission et reprise d’entreprise. Domaine conservé : **https://repriz.net**, enregistré chez **Gandi**, DNS gérés par **Gandi LiveDNS**. Dépôt : https://github.com/slotz-star/repriz-website.

## État

Le dossier `site/` contient le nouveau site statique, les articles, cas clients, quatre parcours d’entrepreneurs, une page Contact commune, les mentions légales et la confidentialité. Les textes éditoriaux, dates, auteurs et métadonnées importés sont vérifiés.

Le domaine et l’hébergement actuels ne sont pas modifiés par l’envoi de ce dépôt. **Les 67 URL inventoriées sont couvertes par du contenu ou une redirection explicite** : consulter `contenu/migration/correspondance-urls.csv`. Les 29 pages restantes sont reprises ; la page À propos, le flash diagnostic et les quatre livrets sont exclus à la demande du propriétaire, avec des redirections vers la section associés, Diagnostics et Blog. Les derniers contrôles de domaine, Search Console, mesure et formulaires externes restent nécessaires avant la bascule. Le build de production échoue volontairement si une URL historique reste sans contenu ou redirection équivalente. Aucun renvoi global des anciennes pages vers l’accueil n’est prévu.

## Aperçu et vérifications

```sh
python3 -m http.server 8787 --directory site --bind 127.0.0.1
npm test
npm run check:site
npm run build
```

Le build local et les previews sont non indexables. Vercel utilise `vercel.json`, une sortie `dist/` et `npm run build`. Le build de production utilise `VERCEL_ENV=production` et vérifie la couverture des URL avant d’autoriser l’indexation. Les hôtes autres que `repriz.net` reçoivent un en-tête `X-Robots-Tag: noindex, nofollow`.

## Reconstruction

Python 3, les paquets de `requirements.txt` et l’encodeur `cwebp` sont nécessaires pour reconstruire les pages et déclinaisons d’images :

```sh
python3 -m pip install -r requirements.txt
python3 scripts/construire-site.py
python3 scripts/preparer-migration.py
```

La construction du déploiement utilise les fichiers statiques déjà versionnés ; elle n’a pas besoin de télécharger les sources ou d’installer les outils de traitement d’image. Ne pas actualiser les contenus publics sans vérifier les modifications : KOKOL et les délais de réponse restent soumis à validation.

## SEO et GEO

- `contenu/editorial.json` : contenus, auteurs, dates et SEO des articles, cas et parcours.
- `contenu/migration/` : sitemap original, métadonnées des 64 URL et des trois pages légales, robots original accueillant les moteurs et assistants IA, correspondances et états de migration.
- `contenu/societe.json` : identité actuelle, siège **20 rue d’Agen, 68000 Colmar**, RCS Colmar ; seuls les champs confirmés sont repris.
- `site/assets/images/` : variantes WebP ; originaux archivés dans `contenu/medias-originaux/`.
- Les pages actuelles de repriz.net sont archivées comme sources historiques ; elles ne sont pas publiées par Vercel.

Conserver le domaine, les URL utiles, les contenus, les documents et images référencés, les canonical, données structurées et outils de mesure. Le maintien des positions ou citations IA n’est pas garanti : suivre Search Console et l’indexation après la bascule. Voir `SEO-MIGRATION.md`.

## Contact et pages légales

Un seul formulaire central. Les cartes des associés ouvrent leurs parcours. Les mentions légales et la confidentialité sont reprises du site actuel ; le bloc d’identité a été actualisé avec la fiche société et la confirmation du siège à Colmar. Les mentions d’hébergement du texte d’origine devront être revues lors d’une migration effective vers Vercel.

Aucun secret, fichier `.env`, accès CRM ou document interne du coffre Obsidian ne doit être ajouté à ce dépôt public.

La page `/a-propos` et son lien sont retirés à la demande du propriétaire ; une redirection permanente rejoint `/#equipe`.
