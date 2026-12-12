import asyncio
from typing import Dict
from nodes.node import Node
from bus.message import Message


class BusController:
    def __init__(self):
        self.nodes: Dict[str, Node] = {}
        self._schedule_queue: asyncio.PriorityQueue = asyncio.PriorityQueue()
        self.dispatch_log = []
        self._running = False

    def register_node(self, node: Node) -> None:
        self.nodes[node.name] = node

    async def send(self, message: Message) -> None:
        """
        Add message to global scheduling queue.
        """
        await self._schedule_queue.put(
            (message.priority.value, message.timestamp.timestamp(), message)
        )

    async def replay(self, log):
        """
        Replay dispatch log deterministically.
        """
        for entry in log:
            destination_node = self.nodes.get(entry["destination"])

            if not destination_node:
                raise ValueError(
                    f"Destination node '{entry['destination']}' not found during replay."
                )

            message = Message(
                message_id=entry["message_id"],
                source=entry["source"],
                destination=entry["destination"],
                payload="REPLAY",
            )

            await destination_node.receive(message)

    async def start_scheduler(self) -> None:
        """
        Global deterministic dispatch loop.
        """
        self._running = True
        while self._running:
            _, _, message = await self._schedule_queue.get()

            destination_node = self.nodes.get(message.destination)
            if not destination_node:
                raise ValueError(
                    f"Destination node '{message.destination}' not found."
                )

            # Log dispatch
            self.dispatch_log.append({
                "message_id": message.message_id,
                "source": message.source,
                "destination": message.destination,
                "priority": message.priority.name,
                "timestamp": message.timestamp.isoformat(),
            })

            await destination_node.receive(message)
            self._schedule_queue.task_done()

    def stop(self) -> None:
        self._running = False
    
