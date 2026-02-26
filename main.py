import asyncio
from bus.controller import BusController
from nodes.node import Node
from bus.message import Message, Priority


async def main():
    # Create controller
    controller = BusController()

    # Create nodes
    node1 = Node("Node1")
    node2 = Node("Node2")

    # Register nodes
    controller.register_node(node1)
    controller.register_node(node2)

    # Start node processing loops
    task1 = asyncio.create_task(node1.process_messages())
    task2 = asyncio.create_task(node2.process_messages())

    scheduler_task = asyncio.create_task(controller.start_scheduler())
    # Send messages
    msg1 = Message(
        source="Controller",
        destination="Node1",
        payload="Check temperature",
        priority=Priority.HIGH
    )

    msg2 = Message(
        source="Controller",
        destination="Node2",
        payload="Check pressure",
        priority=Priority.MEDIUM
    )

    await controller.send(msg1)
    await controller.send(msg2)

    # Let system run briefly
    await asyncio.sleep(2)

    # Stop nodes
    node1.stop()
    node2.stop()

    # Cancel background tasks
    task1.cancel()
    task2.cancel()

    controller.stop()
    scheduler_task.cancel()


if __name__ == "__main__":
    asyncio.run(main())