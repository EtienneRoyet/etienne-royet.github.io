# CV en ligne — Étienne Royet

Page personnelle de CV, servie par GitHub Pages :
https://etienneroyet.github.io/etienne-royet.github.io/

Développeur backend senior (Java, Node.js, TypeScript) : architectures distribuées et event-driven, plateforme SaaS B2B, agentic engineering.

## Une source, deux rendus

- **À l'écran** : l'essentiel de chaque thème est visible ; le détail se déplie (`<details class="role-more">`, bouton « tout déplier »).
- **À l'impression** (bouton « pdf » → enregistrer en PDF) : le CSS `@media print` masque les dépliants et le superflu ; le résultat tient sur **2 pages A4**, une colonne, texte sélectionnable.

Toute modification de contenu doit être revérifiée à l'impression (2 pages maximum).

## Fichiers

```
index.html   contenu
style.css    styles écran + @media print
script.js    navigation, apparition au défilement, « tout déplier »
images/      captures des projets
```

HTML et CSS écrits à la main, sans dépendance ni étape de build.
