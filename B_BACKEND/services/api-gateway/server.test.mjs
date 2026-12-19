import test from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";

test("gateway exposes health and does not invent business routes", async () => {
  const port = 18080 + Math.floor(Math.random() * 1000);
  const child = spawn(process.execPath, ["server.mjs"], {
    cwd: new URL(".", import.meta.url),
    env: { ...process.env, PORT: String(port), HOST: "127.0.0.1" },
    stdio: "ignore"
  });
  try {
    let response;
    for (let attempt = 0; attempt < 30; attempt++) {
      try { response = await fetch(`http://127.0.0.1:${port}/healthz`); break; }
      catch { await new Promise(resolve => setTimeout(resolve, 100)); }
    }
    assert.ok(response, "gateway did not start");
    assert.equal(response.status, 200);
    assert.equal((await response.json()).status, "ok");
    const unknown = await fetch(`http://127.0.0.1:${port}/api/example`);
    assert.equal(unknown.status, 404);
    assert.equal((await unknown.json()).error, "route_not_registered");
  } finally {
    child.kill("SIGTERM");
  }
});
