import asyncio

class ChatService():
    def __init__(self):
        self.connected_clients = set()

    async def connect(self, reader, writer):
        """
        This method connects a device into the server, managing the message transmition

        Args:
        reader: socket with a read connection
        writer: socket with a write connection
        """
        address = writer.get_extra_info('peername')
        print(f"New device connected from {address}")

        self.connected_clients.add(writer)

        try:
            while True:
                data = await reader.read(4096)

                if not data: break

                print(f"{len(data)} bytes received from {address}. Resending...")

                for client_writer in self.connected_clients.copy():
                    if client_writer != writer:
                        try:
                            client_writer.write(data)
                            await client_writer.drain()
                        except Exception:
                            pass
        
        except Exception as e:
            print(f"Exception fault with {address}: {e}")

        finally:
            print(f"Device disconnected from the session: {address}")
            self.connected_clients.remove(writer)
            writer.close()
            await writer.wait_closed()
