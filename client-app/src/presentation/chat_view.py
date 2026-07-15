import flet as ft
from src.domain.models.message import Message

def ChatView(page: ft.Page, contact_name: str, my_name: str, on_send_message, on_back) -> ft.View:
    """
    Chat view with an specific contact.
    - contact_name: Name with the person we will be chatting.
    - my_name: Our name.
    - on_send_message: Callback that receives plain text to send it.
    - on_back: Callback to return to contact list.
    """

    messages_list = ft.ListView(
            expand = True,
            spacing = 10,
            auto_scroll=True,
            padding=15
            )

    message_input = ft.TextField(
            hint_text="Escribe aquí...",
            expand = True,
            border_radius = 25,
            content_padding = 15,
            on_submit=lambda: e: handle_send()
            )
    
    def build_message_bubble(sender: str, text: str, timestamp: str) -> ft.Widget:
        is_me = sender == my_name
        align = ft.CrossAxisAlignment.END if is_me else ft.CrossAxisAlignment.START
        bubble_color = ft.Colors.BLUE_600 if is_me else ft.Colors.SURFACE_VARIANT
        text_color = ft.Colors.White if is_me else ft.Colors.ON_SURFACE

        return ft.Container(
                content = ft.Column([
                    ft.Text(sender, size = 11, weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_500),
                    ft.Container(
                        content=ft.Text(text, color=text_color, size=15),
                        bgcolor=bubble_color,
                        padding=12,
                        border_radius=ft.border_radius.only(
                            top_left=15,
                            top_right=15,
                            bottom_left=15 if is_me else 0,
                            bottom_right=0 if is_me else 15
                            )
                        ),
                        
                    ft.Text(timestamp[-8:-3] if len(timestamp) > 8 else timestamp, size=10, color=ft.Colors.GREY_500)
                    ], horizontal_alignment=align),
                    alignment=ft.alignment.center_right if is_me else ft.alignment.center_left
                )

    def handle_send():
        text = message_input.value.strip()
        if not text:
            return

        on_send_message(text)

        message_input.value = ""
        page.update()

    def append_message(sender: str, text: str, timestamp: str):
        message_list.controls.append(build_message_bubble(sender, text, timestamp))
        page.update()

    page.session.set("append_message_callback", append_message)

    return ft.View(
            route="/chat",
            controls=[
                ft.AppBar(
                    leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: on_back()),
                    title=ft.Row([
                    ft.Icon(ft.icons.ACCOUNT_CIRCLE, size=35, color=ft.colors.BLUE_400),
                    ft.Column([
                        ft.Text(contact_name, size=16, weight=ft.FontWeight.BOLD),
                        ft.Text("Chat encriptado de extremo a extremo", size=11, color=ft.colors.GREEN_400)
                    ], spacing=0)
                ]),
                bgcolor=ft.colors.SURFACE_VARIANT,
            ),

            messages_list,

            ft.Container(
                content=ft.Row([
                    message_input,
                    ft.IconButton(
                        icon=ft.icons.SEND,
                        icon_color=ft.colors.BLUE_600,
                        icon_size=28,
                        on_click=lambda e: handle_send()
                    )
                ]),
                padding=10,
                bgcolor=ft.colors.SURFACE
            )
        ]
    )
