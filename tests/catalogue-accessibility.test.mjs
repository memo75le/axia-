import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const css = await readFile(
  new URL("../apps/axia-catalogue/catalogue.css", import.meta.url),
  "utf8",
);

test("le catalogue conserve un indicateur de focus dans les navigateurs anciens", () => {
  assert.match(css, /:focus\s*\{[^}]*outline:\s*3px solid var\(--axia-focus\)/s);
  assert.match(css, /@supports selector\(:focus-visible\)/);
  assert.match(css, /:focus:not\(:focus-visible\)\s*\{\s*outline:\s*none/s);
});

test("les menus Aide/Profil et les liens du fil d'Ariane ont une cible tactile de 44px", () => {
  assert.match(css, /button, select, summary, \.breadcrumbs a,[\s\S]*?min-height:\s*2\.75rem/);
  assert.match(css, /summary, \.breadcrumbs a\s*\{[^}]*display:\s*inline-flex/s);
});

test("les préférences de mouvement réduit et de contraste forcé sont conservées", () => {
  assert.match(css, /@media\s*\(prefers-reduced-motion:\s*reduce\)/);
  assert.match(css, /@media\s*\(forced-colors:\s*active\)/);
});
