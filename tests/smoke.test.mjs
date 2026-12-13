import test from "node:test";import assert from "node:assert/strict";import{readFileSync}from"node:fs";import{products,pillars,principles}from"../src/content.js";
test("product identifiers are unique",()=>{const ids=products.map(p=>p.id);assert.equal(new Set(ids).size,ids.length);assert.ok(ids.length>=5)});
test("product routes are internal",()=>products.forEach(p=>assert.match(p.route,/^\/[a-z0-9-]+$/)));
test("content pillars and principles exist",()=>{assert.ok(pillars.length>=3);assert.ok(principles.length>=3)});
test("financial actions remain disabled",()=>{const js=readFileSync(new URL("../src/app.js",import.meta.url),"utf8");assert.match(js,/Aucune opération financière/);assert.match(js,/disabled/)});
test("README does not claim production",()=>{const readme=readFileSync(new URL("../README.md",import.meta.url),"utf8");assert.match(readme,/ne prouve pas la mise en production/)})