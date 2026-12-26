import asyncio
import unittest

from orchestration.runtime.engine import (
    AgentSpec, DAGValidationError, HashChainJournal, SegmentedOrchestrator, TaskSpec
)


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.agent = AgentSpec(
            agent_id="agent-domain-001",
            scope=["ESCO"],
            allowed_tools=["rechercher_metier", "extraire_competences"]
        )

    def test_rejects_unknown_dependency(self):
        task = TaskSpec(
            task_id="t1", chunk_id="c1", dependencies=["missing"],
            source_scope={"source_ids":["ESCO"],"max_records":20}
        )
        with self.assertRaises(DAGValidationError):
            SegmentedOrchestrator.validate_dag([task])

    def test_rejects_cycle(self):
        a = TaskSpec(task_id="a",chunk_id="a",dependencies=["b"],
                     source_scope={"source_ids":["ESCO"],"max_records":2})
        b = TaskSpec(task_id="b",chunk_id="b",dependencies=["a"],
                     source_scope={"source_ids":["ESCO"],"max_records":2})
        with self.assertRaises(DAGValidationError):
            SegmentedOrchestrator.validate_dag([a,b])

    def test_requires_bounded_source_scope(self):
        task = TaskSpec(task_id="t1",chunk_id="c1",source_scope={"source_ids":["ESCO"]})
        with self.assertRaises(DAGValidationError):
            SegmentedOrchestrator.validate_dag([task])

    def test_runs_dependency_chain_and_verifies_journal(self):
        tasks = [
            TaskSpec(task_id="t1",chunk_id="c1",source_scope={"source_ids":["ESCO"],"max_records":5},
                     tools=["rechercher_metier"],idempotency_key="t1"),
            TaskSpec(task_id="t2",chunk_id="c2",dependencies=["t1"],
                     source_scope={"source_ids":["ESCO"],"max_records":5},
                     tools=["extraire_competences"],idempotency_key="t2")
        ]
        async def executor(agent, task):
            return {"task_id":task.task_id,"chunk_id":task.chunk_id}
        engine = SegmentedOrchestrator([self.agent],max_concurrency=2,heartbeat_interval=0.01)
        result = asyncio.run(engine.run(tasks,executor,trace_id="trace-test",run_id="run-test"))
        self.assertEqual(result["status"],"completed")
        self.assertEqual(result["completed_tasks"],["t1","t2"])
        self.assertTrue(result["journal_valid"])
        self.assertEqual(engine.agents[self.agent.agent_id].status,"sleep")

    def test_hash_chain_detects_tampering(self):
        journal = HashChainJournal()
        journal.append({"event_type":"one"})
        journal.append({"event_type":"two"})
        self.assertTrue(journal.verify())
        journal.events[0]["event_type"] = "changed"
        self.assertFalse(journal.verify())


if __name__ == "__main__":
    unittest.main()
