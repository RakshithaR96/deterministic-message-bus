import asyncio
import pytest
from nodes.node import Node
from bus.message import Message


@pytest.mark.asyncio
async def test_node_receives_message():
    node = Node("Node1")

    msg = Message(
        source="Controller",
        destination="Node1",
        payload="Hello"
    )

    await node.receive(msg)

    received = await node.inbox.get()

    assert received.source == "Controller"
    assert received.destination == "Node1"
