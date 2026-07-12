from src.domain.services.crypto_services import decrypt_data
from src.domain.models.message import Message


class ReceiveMessageUseCase():
    """
    This use case is to receive a message.
    """
    def __init__(self, network_port, repository_port, symmetric_key):
        self.network_port = network_port
        self.repository_port = repository_port
        self.symmetric_key = symmetric_key

    async def execute(self):
        async for encrypted_message in self.network_port.listen_messages():
            self.repository_port.save_message(encrypted_message)

            decrypted_message = decrypt_data(encrypted_message.content, self.symmetric_key)

            message = decrypted_message.decode("utf-8")

            received_message = Message(encrypted_message.sender_name, message)

            yield received_message
