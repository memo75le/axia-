import test from "node:test";
import assert from "node:assert/strict";
import { mkdtemp, readFile, readdir, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";

test("builds 20 independent platform sites with six pages each",async()=>{
 const out=await mkdtemp(path.join(tmpdir(),"axia-doc-sites-"));
 try{
  const run=spawnSync(process.execPath,["scripts/build-platform-doc-sites.mjs","--output",out],{cwd:process.cwd(),encoding:"utf8"});
  assert.equal(run.status,0,run.stderr||run.stdout);
  const dirs=(await readdir(out,{withFileTypes:true})).filter(x=>x.isDirectory()&&/^MP\d{2}$/.test(x.name));
  assert.equal(dirs.length,20);
  for(const d of dirs){
   const files=await readdir(path.join(out,d.name));
   for(const f of ["index.html","getting-started.html","guides.html","api.html","changelog.html","support.html"])assert.ok(files.includes(f),d.name+" missing "+f);
   const api=await readFile(path.join(out,d.name,"api.html"),"utf8");
   assert.match(api,/BLOCKED/);assert.match(api,/contrats API canoniques non validés/);
  }
  const index=await readFile(path.join(out,"index.html"),"utf8");
  assert.match(index,/20 plateformes AXIA/);assert.match(index,/Publication non effectuée/);
 }finally{await rm(out,{recursive:true,force:true});}
});
test("generated platform pages do not claim real operations are enabled",async()=>{
 const out=await mkdtemp(path.join(tmpdir(),"axia-doc-sites-"));
 try{
  const run=spawnSync(process.execPath,["scripts/build-platform-doc-sites.mjs","--output",out],{cwd:process.cwd(),encoding:"utf8"});
  assert.equal(run.status,0,run.stderr||run.stdout);
  const page=await readFile(path.join(out,"MP01","index.html"),"utf8");
  assert.match(page,/Opérations réelles : désactivées/i);
 }finally{await rm(out,{recursive:true,force:true});}
});