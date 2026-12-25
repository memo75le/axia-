import test from "node:test";
import assert from "node:assert/strict";
import { readFile, stat } from "node:fs/promises";
const registry=JSON.parse(await readFile(new URL("../docs/company/AXIA-COMPONENT-REGISTER.json",import.meta.url),"utf8"));
const root=new URL("../",import.meta.url);
test("AXIA registry preserves owner target counts",()=>{assert.equal(registry.counts.systems_00_55,56);assert.equal(registry.counts.platforms_MP01_MP20,20);assert.equal(registry.counts.commercial_entities,12);assert.equal(registry.counts.primary_spaces,3);assert.equal(registry.counts.transversal_services,8);assert.equal(registry.counts.agent_hierarchy.instantiated_total,3430);});
test("56 systems have README and spec",async()=>{assert.equal(registry.systems.length,56);for(const s of registry.systems){await stat(new URL(s.path+"/README.md",root));await stat(new URL(s.path+"/SYSTEM_SPEC.yaml",root));}});
test("20 platforms have completion specs",async()=>{for(const p of registry.platforms)await stat(new URL(p.completion_spec,root));});
test("12 entities, 3 spaces and 8 services have shells",async()=>{for(const e of registry.entities)await stat(new URL(e.spec_file,root));for(const s of registry.spaces)await stat(new URL(s.path+"/SPACE_SPEC.md",root));for(const s of registry.transversal_services)await stat(new URL(s.contract_file,root));});
test("all previously zero-byte legacy files now have placeholders",async()=>{for(const p of registry.empty_file_handling.empty_file_paths){const x=await stat(new URL("../"+p,import.meta.url));assert.ok(x.size>0,p);}});
test("registry explicitly avoids runtime claims",()=>{assert.equal(registry.status,"SCAFFOLD_ONLY");assert.ok(registry.invariants.some(x=>x.includes("not implemented, tested, deployed or operational")));});

test("all nested historical AXIA directories have a README placeholder",async()=>{assert.equal(registry.subsystem_directories.length,417);for(const p of registry.subsystem_directories)await stat(new URL(p+"/README.md",root));});
