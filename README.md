# CV en ligne — Étienne Royet

Page personnelle de CV, servie par GitHub Pages :
https://etienneroyet.github.io/etienne-royet.github.io/

Développeur backend senior (Java, Node.js, TypeScript) : architectures distribuées et event-driven, plateforme SaaS B2B, agentic engineering.

## Deux documents

- **Le site** (`index.html`) : la version longue. L'essentiel de chaque thème est visible, le détail se déplie (`<details class="role-more">`, bouton « tout déplier »).
- **Le CV PDF** (`etienne-royet-cv.pdf`, bouton « pdf » du site) : un document à part, écrit pour être lu vite, 2 pages A4. Source `cv/cv.html`, généré par `python cv/build.py`. Principes et gabarit : [cv/README.md](cv/README.md).

Le contenu des deux est à garder cohérent à la main : une modification de fond sur le site se reporte dans `cv/cv.html`, puis on régénère le PDF.

## Fichiers

```
index.html   contenu
style.css    styles écran + @media print
script.js    navigation, apparition au défilement, « tout déplier »
images/      captures des projets
cv/          source du CV PDF (cv.html), script de génération, principes
etienne-royet-cv.pdf   le CV PDF généré
```

HTML et CSS écrits à la main. Le site n'a pas d'étape de build ; seul le PDF se génère (Chrome ou Edge headless).
