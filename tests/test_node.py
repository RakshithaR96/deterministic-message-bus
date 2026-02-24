import pytest
from nodes.node import Node
from bus.message import Message, Priority


@pytest.mark.asyncio
async def test_node_receives_message():
    node = Node("Node1")

    msg = Message(
        source="Controller",
        destination="Node1",
        payload="Hello"
    )

    await node.receive(msg)

    _, _, received = await node.inbox.get()
    assert received.source == "Controller"
    assert received.destination == "Node1"

@pytest.mark.asyncio
async def test_priority_ordering():
    node = Node("Node1")

    high_msg = Message(
        source="Controller",
        destination="Node1",
        payload="High",
        priority=Priority.HIGH
    )

    low_msg = Message(
        source="Controller",
        destination="Node1",
        payload="Low",
        priority=Priority.LOW
    )

    await node.receive(low_msg)
    await node.receive(high_msg)

    _, _, first = await node.inbox.get()

    assert first.payload == "High"
