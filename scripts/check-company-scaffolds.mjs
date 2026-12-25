import { readFile, stat } from "node:fs/promises";
import assert from "node:assert/strict";
const root=new URL("../",import.meta.url);
const r=JSON.parse(await readFile(new URL("../docs/company/AXIA-COMPONENT-REGISTER.json",import.meta.url),"utf8"));
assert.equal(r.systems.length,56);assert.equal(r.platforms.length,20);assert.equal(r.entities.length,12);assert.equal(r.spaces.length,3);assert.equal(r.transversal_services.length,8);
for(const s of r.systems){await stat(new URL(s.path+"/README.md",root));await stat(new URL(s.path+"/SYSTEM_SPEC.yaml",root));}
for(const p of r.platforms)await stat(new URL(p.completion_spec,root));
for(const e of r.entities)await stat(new URL(e.spec_file,root));
for(const s of r.spaces)await stat(new URL(s.path+"/SPACE_SPEC.md",root));
for(const s of r.transversal_services)await stat(new URL(s.contract_file,root));
console.log("AXIA company scaffold inventory: structure verified; no implementation or runtime claim.");
