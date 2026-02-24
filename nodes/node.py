import asyncio
from typing import Optional
from bus.message import Message


class Node:
    def __init__(self, name: str):
        self.name = name
        self.inbox: asyncio.Queue[Message] = asyncio.PriorityQueue()
        self._running = False

    async def receive(self, message: Message) -> None:
        """
        Receive a message and put it into the inbox queue.
        """
        await self.inbox.put(
            (message.priority.value, message.timestamp.timestamp(), message)
        )

    async def process_messages(self) -> None:
        """
        Continuously process messages from the inbox.
        """
        self._running = True
        while self._running:
            _, _, message = await self.inbox.get()
            self.inbox.task_done()

    async def handle_message(self, message: Message):
        print(
            f"[{self.name}] Received from {message.source} | "
            f"Payload: {message.payload} | Priority: {message.priority}"
        )
    def stop(self) -> None:
        """
        Stop processing loop.
        """
        self._running = False

