import {statSync,readFileSync} from "node:fs";\nimport {domains} from "../src/ecosystem.js";\nimport {visualIdentity} from "../src/visual-identity.js";
const required=["index.html","package.json","src/app.js","src/content.js","src/styles.css","docs/INTEGRATION-API.md"];
const errors=[];
for(const file of required){try{if(!statSync(file).isFile())errors.push("Not a file: "+file)}catch{errors.push("Missing file: "+file)}}
const html=readFileSync("index.html","utf8"),js=readFileSync("src/app.js","utf8");
if(!html.includes('id="app"'))errors.push("Missing application mount point");
if(!html.includes('lang="fr"'))errors.push("Missing French language metadata");
if(!js.includes('addEventListener("hashchange"'))errors.push("Missing route listener");
if(js.includes("localStorage.setItem"))errors.push("Sensitive browser persistence is prohibited");\nif(Object.keys(visualIdentity).length!==20)errors.push("Expected exactly 20 visual identities");\nfor(const domain of domains){if(!visualIdentity[domain.id])errors.push("Missing visual identity: "+domain.id)}\nif(!readFileSync("src/styles.css","utf8").includes("@media(prefers-reduced-motion:reduce)"))errors.push("Missing reduced-motion support");
if(errors.length){errors.forEach(e=>console.error("FAIL: "+e));process.exitCode=1}else console.log("OK: project structure and core checks passed.");