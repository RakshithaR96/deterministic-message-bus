# Deterministic Message Bus

[![CI](https://github.com/RakshithaR96/deterministic-message-bus/actions/workflows/ci.yml/badge.svg)](https://github.com/RakshithaR96/deterministic-message-bus/actions/workflows/ci.yml)

A distributed message bus simulator that explores **deterministic communication, async message processing, and structured message routing** using Python and `asyncio`.

The project models how multiple nodes communicate through a central controller while maintaining **predictable execution order and structured communication contracts**.

---

## Overview

In many distributed systems, communication between components can become unpredictable due to concurrency and asynchronous execution.

This project explores how to design a **controlled communication model** where:

- messages follow a structured format
- communication flows through a a central controller
- execution order can be controlled using scheduling
- async components interact without blocking the system

The goal is to experiment with **message-driven architecture concepts** commonly seen in distributed systems.

---

## Why This Project?

This project explores key distributed systems concepts:

- Deterministic communication models
- Async message dispatching using `asyncio`
- Priority-based message scheduling
- Message-driven system design
- Protocol state handling
- Fault injection strategies
- Distributed systems simulation

---

## Architecture Overview

The system follows a **message-driven architecture**.

Main components:

### Bus Controller
Central orchestrator responsible for routing messages and coordinating communication between nodes.

### Nodes
Independent async workers that receive and process messages through their own inbox queues.

### Scheduler
Controls the order in which messages are processed to maintain deterministic behavior.

### Message Model
Defines the communication contract including message metadata, priority, timestamps, and protocol type.

### Protocol State Machine
Models structured communication patterns between components.

### Fault Injection Layer
Allows simulation of failures such as delayed or dropped messages.

---

## Example Flow

Typical communication flow in the system:


Messages are routed through the Bus Controller, scheduled deterministically, and processed asynchronously by nodes.

---

## Tech Stack

- Python 3.11+
- asyncio
- pydantic
- pytest
- pytest-asyncio

---

## Running the Project

Install dependencies:

```bash
pip install -r requirements.txt

pytest
