# Learning Journal – Deterministic Distributed Message Bus

This document captures architectural reasoning, questions explored, and mental models formed while building this system.

---

## Day 2–5: Async Foundations

I built an event-driven system using Python asyncio.

Key realizations:

- async functions do not execute immediately; they return coroutines.
- `await` suspends the current coroutine and yields control to the event loop.
- `asyncio.create_task()` allows background execution without blocking.
- Concurrency without scheduling policy can lead to unpredictable execution.

---

## FIFO vs Deterministic Scheduling

Initial design used FIFO queues.

Problem:
FIFO ties execution order to arrival time.

In distributed systems:
- Arrival time is non-deterministic.
- Network latency affects ordering.
- Lower-priority events can delay higher-impact ones.

Conclusion:
Arrival-driven execution is insufficient.
Execution order must be policy-driven.

---

## Priority-Based Scheduling

Introduced PriorityQueue.

New execution model:
(priority, timestamp, message)

Learned:
- Priority enforces policy.
- Timestamp acts as tie-breaker.
- Tuple ordering determines execution behavior.

---

## Physical Time vs Logical Order

Realization:
Timestamp is physical time.
Deterministic systems require logical time.

Problems with timestamp:
- Limited precision
- Potential collisions
- Clock drift
- Non-monotonic system time
- Unsafe across distributed nodes

Conclusion:
Physical clocks are unreliable for strict deterministic ordering.

---

## Logical Sequencing

Replaced timestamp with monotonic sequence counter.

(priority, sequence_number, message)

Learned:
- Logical sequence guarantees total order.
- Ordering authority must live in scheduler.
- Deterministic systems rely on logical clocks.

Key principle:
Physical Time ≠ Logical Order.

---

## Where Should Sequence Counter Live?

Initial thought:
Sequence should be created with message.

Correction:
Sequence must live in BusController.

Reason:
- Scheduling authority defines order.
- Multiple producers cannot independently generate global order.
- Determinism requires single logical authority.

---

## Scaling Question

If multiple BusControllers exist:

Global total order becomes difficult.

Options:
- Single leader
- Consensus protocol
- Partitioned ordering
- Logical clocks

Realization:
Global ordering limits scalability.
Partitioned ordering increases throughput but sacrifices total order.

Trade-off observed in systems like Kafka.

---

## Core Architectural Insight

The main idea behind this system:

Execution order should be defined by policy, not arrival timing.

Concurrency without scheduling policy leads to unpredictability.

Deterministic systems require:
- Explicit priority
- Stable tie-breaking
- Logical sequencing
- Central orchestration