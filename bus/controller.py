from typing import Dict
from nodes.node import Node
from bus.message import Message


class BusController:
    def __init__(self):
        self.nodes: Dict[str, Node] = {}

    def register_node(self, node: Node) -> None:
        """
        Register a node with the bus.
        """
        self.nodes[node.name] = node

    async def send(self, message: Message) -> None:
        """
        Route message to the appropriate destination node.
        """
        destination_node = self.nodes.get(message.destination)

        if not destination_node:
            raise ValueError(f"Destination node '{message.destination}' not found.")

        await destination_node.receive(message)
    
