import flet as ft
import datetime
from typing import List

from src.presentation.setup_view import SetupView
from src.presentation.contact_view import ContactView
from src.presentation.chat_view import ChatView

from src.infrastructure.adapters.network.socket_adapter import SocketNetworkAdapter
from src.infrastructure.adapters.storage.sqlite_adapter import SQLiteRepositoryAdapter
from application.use_cases.send_message import SendMessageUseCase
from application.use_cases.receive_message import ReceiveMessageUseCase

def main(page: ft.Page):
    page.title="Rodentia Chat"

    page.theme_mode=ft.ThemeMode.DARK

    state = {
            "my_name":"",
            "current_contact" : "",
            "network_adapter": None,
            "repository_adapter": None,
            "symmetric_key": b"\x01" * 32,
            "contacts_list": []
            }

    state["repository_adapter"] = SQLiteRepositoryAdapter()

    async def handle_setup_submit(nickname: str, host: str, port: int):
        """
        It runs when you connect in the SetupView.
        """
        state["my_name"] = nickname
        state["network_adapter"] = SocketNetworkAdapter()

        async def connect_and_start_listening():
            try:
                await state["network_adapter"].connect(host, port)

                all_messages = state["repository_adapter"].get_all_messages()
                
                unique_contacts = list(set([m.sender_name for m in all_messages if m.sender_name != state["my_name"]]))

                state["contact_list"] = unique_contacts
                
                page.go("/contacts")

                receive_use_case = ReceiveMessageUseCase(
                        network_port=state["network_adapter"],
                        repository_port=state["repository_adapter"],
                        symmetric_key=state["symmetric_key"]
                        )

                async for incoming_msg in receive_use_case.execute():
                    if incoming_msg.sender_name == state["current_contact"]:
                        append_cb = page.session.get("append_message_callback")
                        if append_cb:
                            append_cb(incoming_msg.sender_name, incoming_msg.content, incoming_msg.timestamp)

                    else:
                        if incoming_msg.sender_name not in state["contacts_list"]:
                            state["contacts_list"].append(incoming_msg.sender_name)
                            if page.route == "/contacts":
                                page.go("/contacts")
            except Exception as ex:
                page.snack_bar = ft.SnackBar(ft.Text(f"Error de conexión: {ex}"))
                page.snack_bar.open = True
                page.update()

            page.run_task(connect_and_start_listening)

        def handle_select_contact(contact_name: str):
            state["current_contact"] = contact_name
            page.go("/chat")

        def handle_send_message(text: str):
            send_use_case = SendMessageUseCase(
                    network_port=state["network_adapter"],
                    repository_port=state["repository_adapter"],
                    symmetric_key=state["symmetric_key"]
                    )
            
            async def send_task():
                try:
                    await send_use_case.execute(sender_name=state["my_name"], text_content=text)

                    append_cb = page.session.get("append_message_callback")
                    if append_cb:
                        now_str = datetime.datetime.now().isoformat()
                        append_cb(state["my_name"], text, now_str)
                except Exception:
                    page.snack_bar = ft.SnackBar(ft.Text(f"Error al enviar: {ex}"))
                    page.snack_bar.open = True
                    page.update()

            page.run_task(send_task)

        def route_change(route):
            page.views.clear()

            if page.route == "/setup":
                page.views.append(SetupView(page, on_submit=handle_setup_submit))

            elif page.route == "/contacts":
                page.views.append(ContactView(
                    page,
                    contacts=state["contacts_list"],
                    on_select_contact=handle_select_contact,
                    on_back=lambda: page.go("/setup")
                    ))

            elif page.route == "/chat":
                page.views.append(ChatView(
                    page,
                    contact_name = state["current_contact"],
                    my_name=state["my_name"]
                    on_send_message=handle_send_message,
                    on_back=lambda: page.go("/contacts")
                    ))

            page.update()
        
        page.on_route_change = route_change
        page.go("/setup")

if __name__ == "__main__":
    ft.app(target=main)

