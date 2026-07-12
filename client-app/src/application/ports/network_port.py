from typing import Protocol, Any
from src.domain.models.message import Message

class NetworkPort(Protocol):
    """
    Interface for any network adaptor (for example: socket TCP).
    """

    async def connect(self, host: str, port: int) -> None:
        """Establish a connection with the server."""
        ...

    async def send_message(self, message: Message) -> None:
        """Sends a processed message object to the server."""
        ...

    async def listen_messages(self) -> Any:
        """
        Infinite loop o asynchronous generator to listen
        received bytes from the server.
        """
        ...
    
    async def disconnect(self) -> None:
        """Closes the connection from the network safely."""
        ...
