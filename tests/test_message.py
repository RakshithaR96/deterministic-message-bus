import pytest
from bus.message import Message, Priority, ProtocolType


def test_message_creation():
    msg = Message(
        source="Controller",
        destination="Node1",
        payload={"temperature": 42},
        priority=Priority.HIGH,
        protocol_type=ProtocolType.COMMAND
    )

    assert msg.source == "Controller"
    assert msg.destination == "Node1"
    assert msg.priority == 1
    assert msg.protocol_type == "COMMAND"
    assert msg.message_id is not None
    assert msg.timestamp is not None


def test_invalid_source():
    with pytest.raises(ValueError):
        Message(
            source="",
            destination="Node1",
            payload="Invalid"
        )
