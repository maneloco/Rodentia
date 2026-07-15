import flet as ft

def SetupView(page: ft.Page, on_submit) -> ft.View:
    """
    Starting screen to connect to chat server.
    """

    name_input = ft.TextField(
            label="Tu nickname (ej: Manu)",
            width = 320,
            border_color=ft.Colors.BLUE_400,
            prefix_icon=ft.Icons.PERSON
        )

    host_input = ft.TextField(
            label="IP del Servidor",
            value="192.168.1.75",
            width=320,
            prefix_icon=ft.Icons.PORTAL
            )

    port_input = ft.TextField(
            label="Puerto",
            value="9000",
            width=320,
            prefix_icon=ft.Icons.PORTAL
            )

    def handle_connect(e):
        if not name_input.value or not host_input.value or not port_input.value:
            page.snack_bar = ft.SnackBar(ft.Text("Por favor, rellena todos los campos."))
            page.snack_bar.open = True
            page.update()
            return

        try: 
            port = int(port_input.value)
        except ValueError:
            port_input.error_text = "El puerto debe ser un número entero."
            page.update()
            return

        on_submit(
                nickname = name_input.value,
                host=host_input.value,
                port=port
                )
    
    return ft.View(
        route="/setup",
        controls=[
            ft.AppBar(
                title=ft.Text("Rodentia Chat - Encriptado"), 
                bgcolor=ft.colors.SURFACE_VARIANT,
                automatically_imply_leading=False
            ),
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Icon(name=ft.icons.SHIELD_LOCK, size=80, color=ft.colors.BLUE_400),
                        ft.Text("Acceso Seguro Automático", size=22, weight=ft.FontWeight.BOLD),
                        ft.Text("Las claves de cifrado se generarán por Diffie-Hellman al conectar.", size=12, color=ft.colors.GREY_500),
                        ft.Divider(height=20),
                        name_input,
                        host_input,
                        port_input,
                        ft.Divider(height=10),
                        ft.ElevatedButton(
                            text="Generar Claves y Conectar", 
                            on_click=handle_connect,
                            style=ft.ButtonStyle(
                                shape=ft.RoundedRectangleBorder(radius=8),
                                color=ft.colors.WHITE,
                                bgcolor=ft.colors.BLUE_600
                            ),
                            width=320,
                            height=45
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=15,
                ),
                alignment=ft.alignment.center,
                padding=30,
            )
        ]
    )
