from src.domain.services.crypto_services import encrypt_data
from src.domain.models.message import Message


class SendMessageUseCase():
    """
    This use case is to send a message.
    """

    def __init__(self, network_port, repository_port, symmetric_key: bytes):
        self.network_port = network_port
        self.repository_port = repository_port
        self.symmetric_key = symmetric_key

    async def execute(self, sender_name: str, text_content: str) -> None:
        text_content_bytes = text_content.encode("utf-8")

        encrypted_message = encrypt_data(text_content_bytes, self.symmetric_key)
        
        message = Message(sender_name, encrypted_message)

        self.repository_port.save_message(message)

        await self.network_port.send_message(message)

