import asyncio
from chat_service import ChatService

MESSAGE_PORT = 9000

async def main():
    chat_service = ChatService()
    server = await asyncio.start_server(chat_service.connect, "0.0.0.0", MESSAGE_PORT)

    print(f"E2EE server is up successfully.")
    print(f"Listening from {MESSAGE_PORT}. Waiting for connections...")

    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())
