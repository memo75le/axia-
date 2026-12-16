import { createServer } from "node:http";
import { PersistentTaskQueue } from "../src/cloud/persistent-task-queue.js";
import { createAxiaHttpServer } from "../src/cloud/http-server.js";
import { AgentOrchestrator } from "../src/agents/orchestrator.js";
import { AgentWorker } from "../src/agents/worker.js";

const host = process.env.AXIA_HOST ?? "127.0.0.1";
const port = Number(process.env.AXIA_PORT ?? 8080);
const workerId = process.env.AXIA_WORKER_ID ?? "axia-local-worker";
const queuePath = process.env.AXIA_QUEUE_FILE ?? ".axia/tasks.json";

if (!Number.isSafeInteger(port) || port < 1 || port > 65535) {
  throw new Error("AXIA_PORT must be a valid TCP port.");
}

const queue = new PersistentTaskQueue({ filePath: queuePath });
const orchestrator = new AgentOrchestrator({
  queue,
  agents: [{
    id: "local-diagnostics-agent",
    handles: ["axia.echo", "axia.runtime-diagnostic"],
    run: async payload => ({
      accepted: true,
      mode: "local-deterministic",
      received: payload,
      note: "This diagnostic handler does not call an external AI provider."
    })
  }]
});
const server = createAxiaHttpServer({ queue, host });
const worker = new AgentWorker({ orchestrator, workerId, idleMs: 500 });
const controller = new AbortController();

server.listen(port, host, () => {
  process.stdout.write("AXIA local runtime listening on http://" + host + ":" + port + "\n");
  process.stdout.write("Queue file: " + queuePath + "\n");
  process.stdout.write("External AI providers: disabled\n");
});

const workerPromise = worker.start({
  signal: controller.signal,
  onTask: task => process.stdout.write("Task " + task.id + " -> " + task.status + "\n"),
  onError: error => process.stderr.write("Worker error: " + error.message + "\n")
});

function shutdown() {
  controller.abort();
  server.close();
}
process.once("SIGINT", shutdown);
process.once("SIGTERM", shutdown);
await new Promise(resolve => server.once("close", resolve));
await workerPromise;
