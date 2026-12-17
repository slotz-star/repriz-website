# Contrôles avant envoi GitHub — 17 décembre 2026

- 34 pages ; 1 659 références locales et 24 contenus source contrôlés, dont les deux pages légales actualisées.
- Reconstruction reproductible et build de prévisualisation : succès dans une copie séparée du projet.
- Cinq tests Node passent : focus après Échap, vidéo en mouvement réduit, changement de préférence de mouvement, garde de production et validité des destinations.
- L’audit initial de cette passe, sur 32 pages à 320 et 1 440 px, avait une note de 14/20 : un contraste majeur et trois points secondaires. Les trois défauts relevant du code du site ont depuis été corrigés. Aucune nouvelle note complète n’a été attribuée.
- Les 23 contacts éditoriaux concernés ont été revérifiés à 1 440 px : fond `#2B2B2B`, titre `#FCF9F8` (**13,52:1**), paragraphe `#D8D1CC` (**9,38:1**).
- Menu mobile revérifié : Échap ferme et rend le focus au bouton Menu.
- Vidéo en mouvement réduit : tests de la machine d’état avec préférence simulée ; pas de modification du réglage système du navigateur.
- Mentions légales et confidentialité vérifiées à 320 px : un seul `main`, pas de débordement constaté, siège **20 rue d’Agen, 68000 Colmar**, absence de l’ancienne adresse dans les pages servies.
- Les archives publiques originales conservent leur état historique. Elles ne sont pas servies comme pages du nouveau site.

## Limites encore ouvertes

Le formulaire central affiche encore ses trois profils obligatoires historiques ; leur modification exige l’accès à l’administration HighLevel, indisponible. Le site propose une alternative par e-mail. Aucun formulaire n’a été soumis et l’attribution des demandes n’a pas été testée.

Le plan de migration recense 67 URL (64 du sitemap et trois pages légales), dont 32 sont couvertes par du contenu ou une équivalence explicite. **35 restent à migrer avant production**. La couverture des anciennes URL hors sitemap, les documents et fonctions héritées doivent également être validés. Un build de production incomplet est refusé pour protéger le site existant.

Pas de bascule DNS, de déploiement sur le domaine, de mesure Core Web Vitals, de lecteur d’écran complet ou de test tactile physique. L’hébergement et certaines formulations du texte juridique recopié devront être validés au moment de la mise en ligne effective.
