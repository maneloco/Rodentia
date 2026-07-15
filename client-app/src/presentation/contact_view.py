import flet as ft
from typing import List

def ContactsView(page: ft.Page, contact: List[str], on_select_contact, on_back) -> ft.View:
    """
    Screen with the contact avaible to chat.
    """

    contact_tiles = []

    for contact_name in contacts:
        tile = ft.ListTile(
                leading=ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=40, color=ft.Colors.BLUE_400),
                title=ft.Text(contact_name, weight=ft.FontWeight.W_500),
                subtitle=ft.Text("Abrir chat seguro", size=12),
                on_click=lambda e, name=contact_name: on_select_contact(name)
                )
        contact_tiles.append(tile)

    if not contact_tiles:
        contact_tiles.append(
            ft.Container(
                content=ft.Column([
                    ft.Icon(ft.icons.CHAT_BUBBLE_OUTLINE, size=50, color=ft.colors.GREY_400),
                    ft.Text("No tienes conversaciones activas", color=ft.colors.GREY_500),
                    ft.Text("Los contactos aparecerán aquí en cuanto recibas o envíes un mensaje.", size=11, color=ft.colors.GREY_600, text_align=ft.TextAlign.CENTER)
                ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                padding=40
            )
        )

    return ft.View(
        route="/contacts",
        controls=[
            ft.AppBar(
                title=ft.Text("Mensajes encriptados"),
                bgcolor=ft.colors.SURFACE_VARIANT,
                leading=ft.IconButton(ft.icons.ARROW_BACK, on_click=lambda e: on_back())
            ),
            ft.ListView(
                controls=contact_tiles,
                expand=True,
                spacing=10,
                padding=10
            )
        ]
    )
