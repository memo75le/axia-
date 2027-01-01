import fs from "node:fs";
import path from "node:path";
import {platformSpecifications} from "../src/backend/platform-specifications.js";

function escapeHtml(value) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

for (const specification of platformSpecifications) {
  if (specification.code === "MP01") continue;

  const directory = path.join("platforms", specification.code, "web");
  fs.mkdirSync(directory, {recursive: true});
  const indexFile = path.join(directory, "index.html");
  const readmeFile = path.join(directory, "README.md");

  const capabilityItems = specification.capabilities
    .map((capability) => `        <li>${escapeHtml(capability)}</li>`)
    .join("\n");

  const content = `<!doctype html>
<html lang="fr">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="${escapeHtml(specification.name)} — plateforme AXIA ${specification.code}, tranche locale non opérationnelle.">
    <title>${specification.code} — ${escapeHtml(specification.name)}</title>
    <style>
      :root { color-scheme: dark; --bg:#0c0d0f; --surface:#15171a; --line:#33363b; --text:#f5f2e9; --muted:#b7b7b3; --gold:#e6c46a; --blue:#86b7d8; }
      * { box-sizing: border-box; }
      body { min-width:20rem; margin:0; background:var(--bg); color:var(--text); font-family:system-ui,sans-serif; line-height:1.5; }
      a { color:inherit; }
      a:focus-visible { outline:3px solid var(--blue); outline-offset:3px; }
      header, main, footer { width:min(64rem,calc(100% - 2rem)); margin-inline:auto; }
      header { display:flex; align-items:center; justify-content:space-between; min-height:4.75rem; border-bottom:1px solid var(--line); }
      .brand { color:var(--gold); font-weight:800; letter-spacing:.12em; text-decoration:none; }
      main { padding-block:3rem; }
      .eyebrow { color:var(--gold); font-size:.78rem; font-weight:700; letter-spacing:.14em; }
      h1 { max-width:18ch; margin-block:.5rem 1rem; font-size:clamp(2.2rem,7vw,4.25rem); line-height:1.05; }
      .status { max-width:44rem; padding:1rem; border:1px solid var(--gold); border-radius:.75rem; background:var(--surface); }
      .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,14rem),1fr)); gap:1rem; margin-block:2rem; padding:0; list-style:none; }
      .grid li { min-height:5rem; padding:1.25rem; border:1px solid var(--line); border-radius:.75rem; background:var(--surface); }
      footer { padding-block:1.5rem 3rem; color:var(--muted); border-top:1px solid var(--line); }
      @media (prefers-reduced-motion:reduce) { *,*::before,*::after { transition-duration:.01ms; animation-duration:.01ms; } }
    </style>
  </head>
  <body>
    <header>
      <a class="brand" href="../../../index.html" aria-label="Retour au catalogue AXIA">AXIA</a>
      <span>${specification.code}</span>
    </header>
    <main>
      <p class="eyebrow">PLATEFORME AXIA</p>
      <h1>${escapeHtml(specification.name)}</h1>
      <p>${escapeHtml(specification.mission)}</p>
      <p class="status" role="status">
        <strong>État :</strong> prototype sandbox ou cadrage documentaire.
        Aucun fournisseur, opération réelle ou intégration sensible n'est activé.
      </p>
      <h2>Capacités documentées</h2>
      <ul class="grid" aria-label="Capacités ${escapeHtml(specification.name)}">
${capabilityItems}
      </ul>
      <p>Frontières: ${escapeHtml(specification.boundary)}</p>
    </main>
    <footer>
      ${specification.code} ${escapeHtml(specification.name)} — prototype non-production.
    </footer>
  </body>
</html>
`;

  fs.writeFileSync(indexFile, content);
  fs.writeFileSync(readmeFile, `# ${specification.code} — ${specification.name}

## Interface locale

[index.html](index.html) présente la mission, les capacités, les frontières et l'état prudent de la plateforme.

## État

**Prototype ou cadrage sandbox — non-production.** Aucun fournisseur live, opération sensible ou intégration réelle n'est activé depuis cette interface.

## Fiche plateforme

Fiche plateforme : [${specification.code} — ${specification.name}](../README.md).
`);
}

console.log(`AXIA platform web slices reconciled: ${platformSpecifications.length}`);
