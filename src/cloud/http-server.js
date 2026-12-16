import { createServer } from "node:http";
import { InMemoryTaskQueue } from "./task-queue.js";

const MAX_BODY_BYTES = 64 * 1024;

export function createAxiaHttpServer({
  queue = new InMemoryTaskQueue(),
  host = "127.0.0.1"
} = {}) {
  if (host !== "127.0.0.1" && host !== "::1" && host !== "localhost") {
    throw new Error("The initial AXIA HTTP runtime is restricted to loopback interfaces.");
  }

  return createServer(async (request, response) => {
    setHeaders(response);
    try {
      const url = new URL(request.url ?? "/", "http://127.0.0.1");
      if (request.method === "GET" && url.pathname === "/health") {
        return send(response, 200, { ok: true, service: "axia-local-runtime", externalProviders: false });
      }
      if (request.method === "GET" && url.pathname === "/v1/tasks") {
        const status = url.searchParams.get("status") ?? undefined;
        const rawLimit = url.searchParams.get("limit");
        const limit = rawLimit === null ? 100 : Number(rawLimit);
        return send(response, 200, { tasks: queue.list({ status, limit }) });
      }
      if (request.method === "POST" && url.pathname === "/v1/tasks") {
        const body = await readJson(request);
        const task = queue.enqueue({
          type: body.type,
          payload: body.payload ?? {},
          requestedBy: body.requestedBy ?? "http-api"
        });
        return send(response, 201, { task });
      }
      const taskMatch = url.pathname.match(/^\\/v1\\/tasks\\/([a-zA-Z0-9-]+)$/);
      if (request.method === "GET" && taskMatch) {
        const task = queue.get(taskMatch[1]);
        return task ? send(response, 200, { task }) : send(response, 404, { error: "Task not found." });
      }
      const claimMatch = url.pathname.match(/^\\/v1\\/workers\\/([a-zA-Z0-9_-]+)\\/claim$/);
      if (request.method === "POST" && claimMatch) {
        const task = queue.claimNext(claimMatch[1]);
        return send(response, task ? 200 : 204, task ? { task } : null);
      }
      const completeMatch = url.pathname.match(/^\\/v1\\/tasks\\/([a-zA-Z0-9-]+)\\/complete$/);
      if (request.method === "POST" && completeMatch) {
        const body = await readJson(request);
        if (typeof body.workerId !== "string" || !body.workerId.trim()) {
          throw new Error("workerId is required.");
        }
        return send(response, 200, { task: queue.complete(completeMatch[1], body.result ?? null, body.workerId) });
      }
      const failMatch = url.pathname.match(/^\\/v1\\/tasks\\/([a-zA-Z0-9-]+)\\/fail$/);
      if (request.method === "POST" && failMatch) {
        const body = await readJson(request);
        if (typeof body.workerId !== "string" || !body.workerId.trim()) {
          throw new Error("workerId is required.");
        }
        return send(response, 200, { task: queue.fail(failMatch[1], body.error, body.workerId) });
      }
      return send(response, 404, { error: "Route not found." });
    } catch (error) {
      const message = error instanceof Error ? error.message : "Unexpected runtime error.";
      const status = /not found/i.test(message) ? 404 : 400;
      return send(response, status, { error: message });
    }
  });
}

function setHeaders(response) {
  response.setHeader("content-type", "application/json; charset=utf-8");
  response.setHeader("cache-control", "no-store");
  response.setHeader("x-content-type-options", "nosniff");
}

async function readJson(request) {
  let raw = "";
  let bytes = 0;
  for await (const chunk of request) {
    bytes += chunk.length;
    if (bytes > MAX_BODY_BYTES) throw new Error("Request body exceeds 64 KiB.");
    raw += chunk.toString("utf8");
  }
  if (!raw) return {};
  try {
    const parsed = JSON.parse(raw);
    if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) {
      throw new Error("Request body must be a JSON object.");
    }
    return parsed;
  } catch {
    throw new Error("Request body must contain valid JSON.");
  }
}

function send(response, status, body) {
  response.statusCode = status;
  if (status === 204 || body === null) return response.end();
  response.end(JSON.stringify(body));
}
