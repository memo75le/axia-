import asyncio
import unittest

from orchestration.runtime.engine import (
    AgentSpec, DAGValidationError, HashChainJournal, SegmentedOrchestrator, TaskSpec
)


def scope():
    return {"source_ids":["ESCO"],"record_ids":["ISCO-123"],"max_records":5,
            "buffer_records":1,"prefetch_records":1,"cache_ttl_seconds":30}


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.agent = AgentSpec(
            agent_id="agent-domain-001", scope=["ESCO"],
            allowed_tools=["rechercher_metier", "extraire_competences"], idle_timeout=0.01
        )

    def test_rejects_unknown_dependency(self):
        task = TaskSpec(task_id="t1",chunk_id="c1",dependencies=["missing"],source_scope=scope())
        with self.assertRaises(DAGValidationError):
            SegmentedOrchestrator.validate_dag([task])

    def test_rejects_cycle(self):
        a = TaskSpec(task_id="a",chunk_id="a",dependencies=["b"],source_scope=scope())
        b = TaskSpec(task_id="b",chunk_id="b",dependencies=["a"],source_scope=scope())
        with self.assertRaises(DAGValidationError):
            SegmentedOrchestrator.validate_dag([a,b])

    def test_requires_bounded_source_scope(self):
        task = TaskSpec(task_id="t1",chunk_id="c1",source_scope={"source_ids":["ESCO"]})
        with self.assertRaises(DAGValidationError):
            SegmentedOrchestrator.validate_dag([task])

    def test_retries_require_idempotency(self):
        task = TaskSpec(task_id="t1",chunk_id="c1",source_scope=scope(),max_retries=1)
        with self.assertRaises(DAGValidationError):
            SegmentedOrchestrator.validate_dag([task])

    def test_runs_dependency_chain_and_verifies_journal(self):
        tasks = [
            TaskSpec(task_id="t1",chunk_id="c1",source_scope=scope(),
                     tools=["rechercher_metier"],idempotency_key="t1"),
            TaskSpec(task_id="t2",chunk_id="c2",dependencies=["t1"],source_scope=scope(),
                     tools=["extraire_competences"],idempotency_key="t2")
        ]
        async def executor(agent, task):
            return {"task_id":task.task_id,"chunk_id":task.chunk_id,
                    "tools_called":task.tools,"source_refs":["ESCO"],"confidence":0.98}
        async def run_and_wait():
            engine = SegmentedOrchestrator([self.agent],max_concurrency=2,heartbeat_interval=0.01)
            result = await engine.run(tasks,executor,trace_id="trace-test",run_id="run-test")
            await asyncio.sleep(0.02)
            self.assertEqual(result["status"],"completed")
            self.assertEqual(result["completed_tasks"],["t1","t2"])
            self.assertTrue(result["journal_valid"])
            self.assertEqual(engine.agents[self.agent.agent_id].status,"sleep")
        asyncio.run(run_and_wait())

    def test_rejects_tool_outside_allowlist(self):
        task = TaskSpec(task_id="t1",chunk_id="c1",source_scope=scope(),
                        tools=["rechercher_metier"],idempotency_key="t1")
        async def executor(agent, task):
            return {"tools_called":["shell"],"source_refs":["ESCO"]}
        engine = SegmentedOrchestrator([self.agent])
        with self.assertRaises(RuntimeError):
            asyncio.run(engine.run([task],executor))

    def test_model_cannot_self_validate(self):
        task = TaskSpec(task_id="t1",chunk_id="c1",source_scope=scope(),
                        tools=["rechercher_metier"],idempotency_key="t1")
        async def executor(agent, task):
            return {"tools_called":[],"source_refs":["ESCO"],"decision_status":"valide"}
        engine = SegmentedOrchestrator([self.agent])
        with self.assertRaises(RuntimeError):
            asyncio.run(engine.run([task],executor))

    def test_human_decision_requires_pending_proposal(self):
        task = TaskSpec(task_id="t1",chunk_id="c1",source_scope=scope(),
                        tools=["rechercher_metier"],idempotency_key="t1")
        async def executor(agent, task):
            return {"tools_called":[],"source_refs":["ESCO"],"decision_status":"propose"}
        engine = SegmentedOrchestrator([self.agent])
        async def run():
            await engine.run([task],executor,trace_id="trace-human",run_id="run-human")
        asyncio.run(run())
        decision = engine.human_decide("t1","valide","reviewer-01")
        self.assertEqual(decision["status"],"valide")
        self.assertEqual(engine.statuses["t1"],"valide")


if __name__ == "__main__":
    unittest.main()
