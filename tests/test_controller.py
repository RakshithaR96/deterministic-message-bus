import asyncio

import pytest
from bus.controller import BusController
from nodes.node import Node
from bus.message import Message, Priority


@pytest.mark.asyncio
async def test_message_routing():
    controller = BusController()
    node1 = Node("Node1")

    controller.register_node(node1)

    msg = Message(
        source="Controller",
        destination="Node1",
        payload="Ping"
    )

    await controller.send(msg)
    _, _, received = await node1.inbox.get()
    assert received.payload == "Ping"
    assert received.destination == "Node1"


@pytest.mark.asyncio
async def test_unknown_destination():
    controller = BusController()

    scheduler_task = asyncio.create_task(controller.start_scheduler())

    msg = Message(
        source="Controller",
        destination="UnknownNode",
        payload="Ping"
    )

    await controller.send(msg)

    await asyncio.sleep(0.1)

    controller.stop()
    scheduler_task.cancel()

@pytest.mark.asyncio
async def test_message_routing():
    controller = BusController()
    node = Node("Node1")

    controller.register_node(node)

    scheduler_task = asyncio.create_task(controller.start_scheduler())

    msg = Message(
        source="Controller",
        destination="Node1",
        payload="Ping"
    )

    await controller.send(msg)

    await asyncio.sleep(0.1)

    _, _, received = await node.inbox.get()

    assert received.payload == "Ping"

    controller.stop()
    scheduler_task.cancel()
@pytest.mark.asyncio
async def test_dispatch_logging():
    controller = BusController()
    node = Node("Node1")

    controller.register_node(node)
    scheduler_task = asyncio.create_task(controller.start_scheduler())

    msg = Message(
        source="Controller",
        destination="Node1",
        payload="Test",
        priority=Priority.HIGH
    )

    await controller.send(msg)

    #Allow scheduler to process
    await asyncio.sleep(0.1)

    assert len(controller.dispatch_log) == 1
    assert controller.dispatch_log[0]["message_id"] == msg.message_id

    controller.stop()
    scheduler_task.cancel()

@pytest.mark.asyncio
async def test_replay():
    controller = BusController()
    node = Node("Node1")

    controller.register_node(node)

    scheduler_task = asyncio.create_task(controller.start_scheduler())

    msg = Message(
        source="Controller",
        destination="Node1",
        payload="Hello"
    )

    await controller.send(msg)

    await asyncio.sleep(0.1)

    log = controller.dispatch_log.copy()

    controller.stop()
    scheduler_task.cancel()

    # replay
    await controller.replay(log)

    _, _, replayed = await node.inbox.get()

    assert replayed.destination == "Node1"