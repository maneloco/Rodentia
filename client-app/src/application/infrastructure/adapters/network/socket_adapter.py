import asyncio
import struct
from typing import AsyncGenerator
from src.application.ports.network_port import NetworkPort
from src.domain.models.message import Message

class SocketNetworkAdapter(NetworkPort):
    """
    TCP Adapter using a 4-byte prefix.
    """

    def __init__(self):
        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None

    async def connect(self, host: str, port: int) -> None:
        self._reader, self._writer = await asyncio.open_connection(host, port)

    async def send_message(self, message: Message) -> None:
        sender: bytes = message.sender_name.encode("utf-8")
        sender_length = struct.pack("!I", len(sender))

        content: bytes = message.content
        payload = sender_length + sender + content
        prefix = struct.pack("!I", len(payload))

        self._writer.write(prefix + payload)
        await self._writer.drain()

    async def listen_messages(self) -> AsyncGenerator[Message, None]:
        while True:
            try:
                if not self._reader:
                    break

                bytes_length = await self._reader.readexactly(4)
                length = struct.unpack("!I", bytes_length)[0]

                payload = await self._reader.readexactly(length)
                
                sender_len = struct.unpack("!I", payload[:4])[0]     
                sender_name = payload[1:sender_length].decode("utf-8")

                content = payload[4 + sender_length:]

                message = Message(sender_name = sender_name, content = content)

                yield messages
            
            except asyncio.IncompleteReadError:
                print("Connection closed from the server.")
                break

            except Exception as e:
                print(f"Error listening to the message: {e}")
                break

    async disconnect(self) -> None:
        if self._writer:
            self._writer.close()
            await self._writer.wait_closed()
