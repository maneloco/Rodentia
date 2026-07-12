from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Message():
    """
    This class represents a message received (or send) from the server.
    """
    sender_name: str
    content: bytes
    is_media: bool = False
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

