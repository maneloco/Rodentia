from typing import Protocol, List
from src.domain.models.message import Message

class RepositoryPort(Protocol):
    """
    Interface for a local persistance (message history).
    """
    def save_message(self, message: Message) -> None:
        """Save the message into the local repository."""
        ...

    def get_all_messages(self) -> List[Message]:
        """Retrieves all the messages from the message history ordered by time."""
        ...
