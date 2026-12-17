# Préserver le SEO et le GEO de repriz.net

## Stratégie retenue

Conserver **repriz.net**. Gandi reste le bureau d’enregistrement et le gestionnaire DNS ; GitHub reçoit le code ; Vercel est la cible prévue pour l’hébergement. Aucun DNS n’est modifié par ce dépôt.

Le sitemap public récupéré le 17 décembre 2026 contient **64 URL**. Les trois pages légales ont aussi été archivées. Les fichiers `contenu/migration/inventaire-source.json` et `correspondance-urls.csv` recensent titres, descriptions, canonical, source HTML et couverture. Les textes du blog, leurs dates et auteurs sont conservés dans le HTML statique.

## Reprise effectuée le 17 décembre 2026

Les 67 URL inventoriées sont couvertes. Le dernier lot comporte 29 pages conservées à leurs adresses historiques, dont 12 fiches de formation et les CGU. Les titres, descriptions et canonical sont conservés ; 438 paragraphes source sont vérifiés. Les informations de siège des CGU sont actualisées à Colmar.

À la demande du propriétaire, aucun flash diagnostic ni livret n’est importé : `/flash-diagnostic` redirige définitivement vers `/diagnostics` ; les quatre anciennes pages de livrets redirigent vers `/blog`. Les invitations internes correspondantes sont retirées ou réorientées. Cette suppression choisie peut modifier la visibilité des requêtes propres à ces pages : une redirection vers une collection ne remplace pas leur contenu spécialisé.

Le catalogue expose les 12 formations en HTML et propose une recherche locale. Les diagnostics ouvrent le service existant `diag.repriz.net`, indépendant du site. Les vidéos et inscriptions aux événements gardent leurs sources externes. Le nouveau site ne dépend pas des fonctions serveur Lovable pour son contenu ; aucune réception de prospect n’a été testée. Les demandes commerciales utilisent le formulaire central Contact.

## Contrôle avant production

`scripts/preparer-publication.mjs` refuse la production tant qu’une URL recensée est à l’état `a-migrer`. Le fait d’archiver une page ne signifie pas qu’elle est migrée. Reprendre et tester le contenu et, le cas échéant, ses fonctions : formations, livrets et téléchargements, diagnostic interactif, pages de services, événements et CGU.

Les équivalences déjà proposées utilisent des redirections permanentes vers la page correspondante, jamais une règle générale vers l’accueil. Les anciennes URL de médias dont le fichier est déjà récupéré sont aussi conservées par redirection. Vérifier les liens externes, PDF, images et anciennes URL absentes du sitemap avant la bascule ; le sitemap n’est pas une liste garantie de toutes les pages connues des moteurs.

Les previews gardent `noindex`. Le build n’autorise `index,follow` qu’en production, une fois la couverture complète ; `repriz.net` reste l’origine canonique. Les domaines de prévisualisation sont exclus de l’indexation par en-tête. Le robots de production reprend la politique actuelle d’accès des moteurs et assistants IA.

## Vérifications finales avant de modifier Gandi

1. Exporter Search Console : pages indexées, pages et requêtes recevant des impressions/clics, liens entrants ; compléter le plan avec les URL trouvées. Conserver la propriété existante et son moyen de vérification. Aucune balise de vérification n’a été observée dans les pages publiques ; le mode effectif reste à contrôler dans Search Console.
2. Terminer toutes les lignes `a-migrer`, tester les fonctions héritées et les documents téléchargeables. Les seules archives HTML ne remplacent pas un backend ou une base de données.
3. Vérifier en préproduction les réponses HTTP, redirections sans boucle, canonical, sitemap, robots, titres, descriptions, contenus complets et données structurées cohérentes avec le texte visible. Aucun noindex ne doit rester sur les pages finales de production.
4. Conserver les identifiants de mesure existants. L’archive publique contient `GTM-5C356LBQ` ; sa configuration et son fonctionnement doivent être vérifiés avant de le réinstaller sur le nouveau site. L’historique Analytics/Search Console reste dans les mêmes propriétés ; il n’est pas stocké dans le dépôt GitHub.
5. Valider les mentions légales lors du changement réel d’hébergeur. Le siège actuel est Colmar ; aucun nouveau SIRET n’a été inventé.
6. Dans Vercel, attacher repriz.net au bon projet et relever les valeurs DNS affichées à ce moment. Modifier seulement les enregistrements web nécessaires dans Gandi LiveDNS. Conserver les enregistrements d’e-mail et de vérification existants, notamment MX et TXT. Aucune valeur DNS générique n’est imposée ici.
7. Après bascule : contrôler le HTTPS, le domaine principal, les anciennes URL et les erreurs 404 ; soumettre le sitemap final et suivre l’indexation et le trafic. Le domaine reste identique : pas de changement d’adresse vers un autre domaine dans Search Console.

## GEO

Conserver les contenus originaux, preuves clients, auteurs identifiés, informations d’entreprise cohérentes et données structurées déjà utilisées. Le HTML statique rend le contenu accessible sans dépendre de l’exécution de JavaScript. Les règles robots existantes pour Google, Bing, OpenAI, Anthropic et Perplexity sont archivées et conservées pour la production.

Un fichier particulier ou un balisage ajouté ne garantit aucune citation par une IA. L’indexation et les fondations SEO restent essentielles ; aucune position ou citation future n’est garantie.

Sources : [Google — migrations et correspondances d’URL](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes), [Google — recherche générative](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Vercel — configuration](https://vercel.com/docs/project-configuration/vercel-json).

La page `/a-propos` et son lien sont retirés à la demande du propriétaire ; une redirection permanente rejoint `/#equipe`.
