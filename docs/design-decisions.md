# Design Decisions – Deterministic Distributed Message Bus

## 1. Why Not FIFO?

FIFO execution ties scheduling to arrival time.
In distributed systems, arrival time is non-deterministic due to:

- Network latency
- Concurrency
- System load

This can lead to priority inversion and unpredictable behavior.

We replaced FIFO with policy-driven scheduling.

---

## 2. Why Priority-Based Scheduling?

Execution order should be defined by system policy, not arrival order.

We use:
(priority, sequence_number)

This ensures:

- High-priority messages execute first
- Stable ordering within equal priority

---

## 3. Why Not Timestamp-Based Tie Breaking?

Physical clocks are unsafe for deterministic ordering because:

- Limited precision
- Possible collisions
- Clock drift
- Non-monotonic behavior

We replaced timestamp with a logical monotonic sequence counter.

---

## 4. Why Sequence Counter Lives in BusController?

Deterministic ordering must be controlled by the scheduling authority.

If sequence generation occurs at message creation:

- Multiple producers could generate conflicting sequences
- Ordering would not be globally consistent

The BusController is the single logical ordering authority.

---

## 5. Why Single Global Scheduler?

A single scheduler guarantees total ordering.

Scaling to multiple controllers introduces ordering complexity,
requiring consensus or partitioning.

---

## 6. Scalability Trade-Off

Global total ordering limits horizontal scalability.

Partitioned deterministic ordering allows scalability but sacrifices global order.

This is the same trade-off seen in systems like Kafka.