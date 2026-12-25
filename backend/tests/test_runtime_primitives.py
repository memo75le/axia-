from backend.app.core.runtime_primitives import (
    DuplicateTask, HeartbeatWatchdog, InMemoryMessageBus, MessageEnvelope,
    ProcessManager, ProcessState, QueueFull, RuntimePrimitiveError, TaskScheduler,
)


def test_scheduler_orders_by_priority_and_preserves_fifo_ties():
    scheduler = TaskScheduler(capacity=3)
    scheduler.submit("late", {"n": 1}, priority=10)
    scheduler.submit("first", {"n": 2}, priority=1)
    scheduler.submit("second", {"n": 3}, priority=1)
    assert [scheduler.next_task().task_id for _ in range(3)] == ["first", "second", "late"]


def test_scheduler_enforces_capacity_duplicates_and_cancellation():
    scheduler = TaskScheduler(capacity=2)
    scheduler.submit("a", {})
    try:
        scheduler.submit("a", {})
        assert False, "duplicate queued task must fail"
    except DuplicateTask:
        pass
    scheduler.submit("b", {})
    try:
        scheduler.submit("c", {})
        assert False, "queue capacity must be enforced"
    except QueueFull:
        pass
    assert scheduler.cancel("a")
    assert scheduler.next_task().task_id == "b"
    assert scheduler.next_task() is None


def test_scheduler_copies_payload_on_submission_and_delivery():
    scheduler = TaskScheduler()
    payload = {"nested": {"value": 1}}
    scheduler.submit("a", payload)
    payload["nested"]["value"] = 9
    assert scheduler.next_task().payload["nested"]["value"] == 1


def test_process_manager_enforces_transitions_and_terminal_states():
    manager = ProcessManager()
    manager.create("p1", "owner", {"kind": "job"})
    manager.transition("p1", ProcessState.READY)
    manager.transition("p1", ProcessState.RUNNING)
    assert manager.transition("p1", ProcessState.TERMINATED).state is ProcessState.TERMINATED
    try:
        manager.transition("p1", ProcessState.READY)
        assert False, "terminal process must not restart"
    except RuntimePrimitiveError:
        pass


def test_message_bus_is_fifo_bounded_and_rejects_non_json_payloads():
    bus = InMemoryMessageBus(capacity_per_recipient=1)
    message = MessageEnvelope("m1", "agent.a", "agent.b", "task", {"ok": True})
    bus.send(message)
    try:
        bus.send(MessageEnvelope("m2", "agent.a", "agent.b", "task", {}))
        assert False, "mailbox capacity must be enforced"
    except QueueFull:
        pass
    assert bus.receive("agent.b") == message
    try:
        bus.send(MessageEnvelope("m3", "agent.a", "agent.b", "task", {"bad": object()}))
        assert False, "non-JSON payload must be rejected"
    except RuntimePrimitiveError:
        pass


def test_watchdog_uses_injected_clock_without_background_worker():
    now = [10.0]
    watchdog = HeartbeatWatchdog(clock=lambda: now[0])
    watchdog.heartbeat("kernel")
    assert watchdog.is_alive("kernel", 5)
    now[0] = 16.0
    assert not watchdog.is_alive("kernel", 5)
    assert watchdog.stale_components(5) == ["kernel"]
