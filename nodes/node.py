import asyncio
from typing import Optional
from bus.message import Message


class Node:
    def __init__(self, name: str):
        self.name = name
        self.inbox: asyncio.Queue[Message] = asyncio.Queue()
        self._running = False

    async def receive(self, message: Message) -> None:
        """
        Receive a message and put it into the inbox queue.
        """
        await self.inbox.put(message)

    async def process_messages(self) -> None:
        """
        Continuously process messages from the inbox.
        """
        self._running = True
        while self._running:
            message: Message = await self.inbox.get()
            await self.handle_message(message)
            self.inbox.task_done()

    async def handle_message(self, message: Message) -> Optional[Message]:
        """
        Handle incoming message.
        Override this method for custom behavior.
        """
        print(f"[{self.name}] Received message from {message.source}")
        return None

    def stop(self) -> None:
        """
        Stop processing loop.
        """
        self._running = False

