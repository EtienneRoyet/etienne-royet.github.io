# CV PDF

Le CV PDF est un **document à part entière**, plus une impression du site.
Source : [cv.html](cv.html) (HTML + CSS A4). `python cv/build.py` génère
`etienne-royet-cv.pdf` à la racine du dépôt. Le bouton « pdf » du site pointe sur ce fichier.

Le site reste la version longue (dépliable). Le PDF est la version courte, écrite pour être lue vite.

## Ce qu'est un bon CV

### Le fond

1. **Écrit pour un lecteur pressé.** Un recruteur ou un client décide en 10 à 30 secondes,
   sur le haut de la page 1 : nom, titre, profil, chiffres clés. Tout ce qui compte doit y être.
2. **Une proposition de valeur, pas une liste de tâches.** Le profil dit en 3 lignes ce que
   j'apporte et à qui, avec des preuves.
3. **Chaque puce = ce que je montre : la preuve.** Une compétence ou une posture, puis le fait
   qui la démontre, chiffré quand le chiffre est sûr. Jamais de chiffre inventé
   (source unique : `carriere/chiffres.md` du projet privé).
4. **Le plus récent et le plus fort d'abord.** Antichronologique ; dans un poste, les thèmes
   les plus différenciants en premier.
5. **Les mots que les acheteurs cherchent.** Java, Node.js, TypeScript, AWS, event-driven,
   architecture : écrits en toutes lettres, pour les humains comme pour les outils de tri (ATS).
6. **Moins, mais vrai.** Pas de jauges de compétences, pas de soft skills affirmés sans preuve,
   pas de photo, d'âge ni d'adresse. Rien qui ne serve la décision du lecteur.
7. **Confidentialité.** Aucun nom de code interne, client, ticket, CVE ou détail d'infrastructure
   de l'employeur.

### La forme

1. **2 pages A4 au maximum** (8 ans d'expérience). La page 1 doit suffire à décider.
2. **Une colonne de lecture.** Le texte se lit de haut en bas, dans l'ordre où un outil
   l'extrait : pas de mise en page en tableau, pas de texte dans des images.
3. **Trois niveaux de texte**, pas plus : titres de section, intitulés (poste, thème),
   texte courant. Corps 9,5 pt, interligne ~1,4, marges ≥ 14 mm.
4. **Une seule couleur d'accent**, sobre et lisible imprimée en noir et blanc.
5. **Les dates alignées à droite**, au même endroit partout.
6. **Liens cliquables** (email, LinkedIn, site, GitHub), métadonnées du PDF renseignées
   (titre, auteur), nom de fichier explicite.
7. **Pied de page** sur chaque page : nom et numéro de page, pour un CV imprimé et séparé.

## Le gabarit

| Bloc | Contenu | Règle |
|---|---|---|
| En-tête | Nom, titre, contacts, zone | 4 lignes max |
| Profil | 3 phrases : qui, ce que j'apporte, la pratique de l'IA | ≤ 60 mots |
| Chiffres clés | 4 chiffres sûrs et lisibles d'un coup d'œil | une ligne |
| Expérience | Entreprise, postes empilés avec dates, contexte en 1 ligne, thèmes en gras + puces « ce que je montre : la preuve », stack | 1 à 2 puces par thème |
| Pratique de l'IA | 3 puces au même format | ce qui me distingue aujourd'hui |
| Compétences | Lignes par niveau (Senior, Confirmé, Intermédiaire, En exploration) | mots-clés, pas de jauges |
| Projets | 1 à 2 lignes par projet, avec lien | seulement s'ils prouvent quelque chose |
| Formation · langues | Diplôme, langues avec niveau | une ligne chacun |

Absent volontairement du PDF : la section « Approche » du site (ses preuves sont déjà dans les puces),
le détail dépliable, les centres d'intérêt.
