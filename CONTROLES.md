# Contrôles avant envoi GitHub — 17 décembre 2026

- 63 pages ; 3 075 références locales contrôlées. Les 29 pages reprises gardent leurs titres SEO, descriptions et canonical ; 438 paragraphes comparés aux archives.
- Reconstruction reproductible et build de prévisualisation : succès dans une copie séparée du projet.
- Sept tests Node passent : focus après Échap, vidéo en mouvement réduit, changement de préférence de mouvement, garde de production et validité des destinations.
- L’audit initial de cette passe, sur 32 pages à 320 et 1 440 px, avait une note de 14/20 : un contraste majeur et trois points secondaires. Les trois défauts relevant du code du site ont depuis été corrigés. Aucune nouvelle note complète n’a été attribuée.
- Les 23 contacts éditoriaux concernés ont été revérifiés à 1 440 px : fond `#2B2B2B`, titre `#FCF9F8` (**13,52:1**), paragraphe `#D8D1CC` (**9,38:1**).
- Menu mobile revérifié : Échap ferme et rend le focus au bouton Menu.
- Vidéo en mouvement réduit : tests de la machine d’état avec préférence simulée ; pas de modification du réglage système du navigateur.
- Mentions légales et confidentialité vérifiées à 320 px : un seul `main`, pas de débordement constaté, siège **20 rue d’Agen, 68000 Colmar**, absence de l’ancienne adresse dans les pages servies.
- Les archives publiques originales conservent leur état historique. Elles ne sont pas servies comme pages du nouveau site.

## Limites encore ouvertes

Le formulaire central affiche encore ses trois profils obligatoires historiques ; leur modification exige l’accès à l’administration HighLevel, indisponible. Le site propose une alternative par e-mail. Aucun formulaire n’a été soumis et l’attribution des demandes n’a pas été testée.

Le plan de migration recense 67 URL (64 du sitemap et trois pages légales),  **Les 35 restantes sont désormais traitées : 29 pages reprises et six redirections demandées (À propos, flash diagnostic et quatre livrets exclus). Les 67 URL sont couvertes.** La couverture des anciennes URL hors sitemap, les documents et fonctions héritées doivent également être validés. Un build de production incomplet est refusé pour protéger le site existant.

Pas de bascule DNS, de déploiement sur le domaine, de mesure Core Web Vitals, de lecteur d’écran complet ou de test tactile physique. L’hébergement et certaines formulations du texte juridique recopié devront être validés au moment de la mise en ligne effective.

## Contrôles de la reprise des anciennes pages

- Vingt-neuf pages testées à 320 et 1 440 px : aucun débordement horizontal constaté ; un H1 par page.
- Catalogue : les 12 fiches sont accessibles sans JavaScript ; recherche testée (« comptable » : un résultat). Les anciens filtres vides sont retirés.
- Huit médias publics supplémentaires sont archivés et optimisés localement.
- Vidéo YouTube, catalogue des diagnostics `diag.repriz.net` et inscriptions spécifiques aux événements conservés. Aucun prospect ni inscription de test envoyé ; la réception des demandes n’est pas validée.
- Le flash diagnostic et les livrets ne sont pas publiés. Leurs liens internes sont réorientés et leurs anciennes URL disposent de redirections permanentes. Les archives source historiques restent des documents de provenance, hors site servi.
- Les demandes commerciales aboutissent à Contact. Aucun ancien traitement serveur Lovable n’est exécuté dans le nouveau site statique.
- Les CGU reprennent aussi le siège de Colmar, le capital et la présidence confirmés.

La page `/a-propos` et son lien sont retirés à la demande du propriétaire ; une redirection permanente rejoint `/#equipe`.
