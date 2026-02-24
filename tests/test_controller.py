import pytest
from bus.controller import BusController
from nodes.node import Node
from bus.message import Message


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

    msg = Message(
        source="Controller",
        destination="UnknownNode",
        payload="Ping"
    )

    with pytest.raises(ValueError):
        await controller.send(msg)
