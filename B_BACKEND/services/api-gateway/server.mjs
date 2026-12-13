import http from "node:http";
import { randomUUID } from "node:crypto";

const PORT = Number(process.env.PORT || 8080);
const HOST = process.env.HOST || "0.0.0.0";
const MAX_BODY_BYTES = Number(process.env.MAX_BODY_BYTES || 1_048_576);
const ALLOWED_ORIGINS = new Set((process.env.CORS_ALLOWED_ORIGINS || "").split(",").map(x => x.trim()).filter(Boolean));
const WINDOW_MS = Number(process.env.RATE_LIMIT_WINDOW_MS || 60_000);
const MAX_REQUESTS = Number(process.env.RATE_LIMIT_MAX || 120);
const buckets = new Map();

function send(res, status, payload, requestId) {
  res.writeHead(status, {
    "content-type": "application/json; charset=utf-8",
    "cache-control": "no-store",
    "x-content-type-options": "nosniff",
    "x-frame-options": "DENY",
    "referrer-policy": "no-referrer",
    "content-security-policy": "default-src 'none'; frame-ancestors 'none'",
    "x-request-id": requestId
  });
  res.end(JSON.stringify(payload));
}

const server = http.createServer((req, res) => {
  const requestId = req.headers["x-request-id"]?.toString().slice(0, 128) || randomUUID();
  const origin = req.headers.origin;
  if (origin && ALLOWED_ORIGINS.has(origin)) {
    res.setHeader("access-control-allow-origin", origin);
    res.setHeader("vary", "Origin");
    res.setHeader("access-control-allow-methods", "GET,POST,OPTIONS");
    res.setHeader("access-control-allow-headers", "content-type,authorization,x-request-id");
  }
  if (req.method === "OPTIONS") return send(res, 204, {}, requestId);

  const now = Date.now();
  const key = req.socket.remoteAddress || "unknown";
  let bucket = buckets.get(key);
  if (!bucket || now - bucket.startedAt >= WINDOW_MS) {
    bucket = { startedAt: now, count: 0 };
    buckets.set(key, bucket);
  }
  bucket.count += 1;
  if (bucket.count > MAX_REQUESTS) {
    res.setHeader("retry-after", String(Math.ceil((WINDOW_MS - (now - bucket.startedAt)) / 1000)));
    return send(res, 429, { error: "rate_limit_exceeded", requestId }, requestId);
  }

  const url = new URL(req.url || "/", `http://${req.headers.host || "localhost"}`);
  if (req.method === "GET" && url.pathname === "/healthz") {
    return send(res, 200, { status: "ok", service: "axia-api-gateway", requestId }, requestId);
  }
  if (req.method === "GET" && url.pathname === "/readyz") {
    return send(res, 200, { status: "ready", mode: "foundation-only", businessRoutesLoaded: false, requestId }, requestId);
  }
  if (req.method === "GET" && url.pathname === "/") {
    return send(res, 200, { service: "AXIA API Gateway", version: "0.1.0-draft", documentation: "OpenAPI métier en attente d'import des sources AXIA", requestId }, requestId);
  }
  if (!["GET", "POST"].includes(req.method || "")) {
    res.setHeader("allow", "GET, POST, OPTIONS");
    return send(res, 405, { error: "method_not_allowed", requestId }, requestId);
  }

  let size = 0;
  req.on("data", chunk => {
    size += chunk.length;
    if (size > MAX_BODY_BYTES) {
      send(res, 413, { error: "payload_too_large", requestId }, requestId);
      req.destroy();
    }
  });
  req.on("end", () => {
    if (!res.writableEnded) send(res, 404, { error: "route_not_registered", message: "Les routes métier seront chargées après import et validation du catalogue AXIA.", requestId }, requestId);
  });
});

server.listen(PORT, HOST, () => {
  console.log(JSON.stringify({ event: "gateway_started", host: HOST, port: PORT, mode: "foundation-only" }));
});
