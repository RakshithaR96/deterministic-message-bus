from pydantic import BaseModel, Field, field_validator
from typing import Any
from enum import Enum
from uuid import uuid4
from datetime import datetime


class Priority(int, Enum):
    HIGH = 1
    MEDIUM = 2
    LOW = 3


class ProtocolType(str, Enum):
    COMMAND = "COMMAND"
    RESPONSE = "RESPONSE"
    BROADCAST = "BROADCAST"


class Message(BaseModel):
    message_id: str = Field(default_factory=lambda: str(uuid4()))
    source: str
    destination: str
    payload: Any
    priority: Priority = Priority.MEDIUM
    protocol_type: ProtocolType = ProtocolType.COMMAND
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    @field_validator("source", "destination")
    @classmethod
    def validate_not_empty(cls, value: str):
        if not value or not value.strip():
            raise ValueError("Source and destination must not be empty")
        return value

    model_config = {
        "use_enum_values": True
    }
