import flet as ft
from config.theme import (
    COLOR_SUBTEXT,COLOR_GREEN,COLOR_WP, FONT_SIZE_BODY,FONT_SIZE_TITLE, RADIUS_CARD)

def build_input(label: str, hint: str, prefix_icon: ft.Icons = None, password: bool = False, is_expand: bool = False, lines: int=1) -> ft.Container:
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(label, size=FONT_SIZE_BODY, color=COLOR_SUBTEXT, weight=ft.FontWeight.W_500),
                ft.TextField(
                    min_lines=lines,
                    max_lines=lines,
                    expand=is_expand,
                    hint_text=hint,
                    password=password,
                    border_color=ft.Colors.BLACK26,
                    focused_border_color=ft.Colors.BLACK54,
                    color=ft.Colors.BLACK87,
                    prefix_icon=prefix_icon
                )
            ], spacing=5,
            horizontal_alignment=ft.CrossAxisAlignment.START,
        )
    )


def alert_message(text: str, color_text:str) -> ft.Container:
    return ft.Container(
        bgcolor=ft.Colors.with_opacity(0.2, color_text),
        padding=15,
        border_radius=RADIUS_CARD,
        
        border=ft.Border.all(
            width=1.5,
            color=color_text
        ),
        
        content= ft.Text(text, size=FONT_SIZE_BODY, color=color_text, weight=ft.FontWeight.W_500)
    )

def mostrar_snack(
    page: ft.Page,
    mensaje: str,
    color: str = ft.Colors.GREEN_700
):

    page.show_dialog(

        ft.SnackBar(
            content=ft.Text(
                mensaje,
                color=ft.Colors.WHITE
            ),
            bgcolor=color,
            duration=3000
        )

    )
    
def session_card(
    nombre: str,
    admin_id: str,
    inicio_sesion: str,
    cierre_sesion: str,
    duracion: str,
    direccion_ip: str,
    estado: str
) -> ft.Container:

    # Color estado
    estado_color = (
        ft.Colors.GREEN
        if estado.lower() == "activa"
        else ft.Colors.RED
    )

    # Icono dinámico
    estado_icono = (
        ft.Icons.CHECK
        if estado.lower() == "activa"
        else ft.Icons.CLOSE
    )

    return ft.Container(

        padding=20,
        border_radius=25,
        bgcolor=COLOR_WP,

        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=10,
            color=ft.Colors.BLACK12,
            offset=ft.Offset(0, 3),
        ),

        content=ft.Column(

            spacing=20,

            controls=[

                # HEADER
                ft.Row(

                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

                    controls=[

                        ft.Row(

                            spacing=15,

                            controls=[

                                # ICONO
                                ft.Container(
                                    width=60,
                                    height=60,
                                    border_radius=RADIUS_CARD,
                                    bgcolor=ft.Colors.with_opacity(
                                        0.15,
                                        estado_color
                                    ),

                                    alignment=ft.Alignment.CENTER,

                                    content=ft.Icon(
                                        estado_icono,
                                        color=estado_color,
                                        size=40
                                    )
                                ),

                                # INFO
                                ft.Column(

                                    spacing=5,

                                    controls=[

                                        ft.Text(
                                            nombre,
                                            size=FONT_SIZE_TITLE,
                                            weight=ft.FontWeight.BOLD,
                                            color=COLOR_SUBTEXT
                                        ),

                                        ft.Text(
                                            f"ID: {admin_id}",
                                            size=20,
                                            color=COLOR_SUBTEXT
                                        )

                                    ]
                                )

                            ]
                        ),

                        # ESTADO
                        ft.Container(

                            padding=ft.Padding(
                                left=20,
                                right=20,
                                top=8,
                                bottom=8
                            ),

                            border_radius=20,

                            bgcolor=ft.Colors.with_opacity(
                                0.15,
                                estado_color
                            ),

                            content=ft.Text(
                                estado,
                                color=estado_color,
                                size=18,
                                weight=ft.FontWeight.BOLD
                            )
                        )

                    ]
                ),

                # FOOTER INFO
                ft.Container(

                    padding=20,
                    border_radius=RADIUS_CARD,
                    bgcolor="#d7d0c6",

                    content=ft.Row(

                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

                        controls=[

                            info_column(
                                "Inicio de Sesión",
                                inicio_sesion
                            ),

                            info_column(
                                "Cierre de Sesión",
                                cierre_sesion
                            ),

                            info_column(
                                "Duración",
                                duracion
                            ),

                            info_column(
                                "Dirección IP",
                                direccion_ip
                            ),

                        ]
                    )
                )

            ]
        )
    )


def info_column(titulo: str, valor: str):

    return ft.Column(

        spacing=10,

        controls=[

            ft.Text(
                titulo,
                size=16,
                color=COLOR_SUBTEXT,
                weight=ft.FontWeight.W_500
            ),

            ft.Text(
                valor,
                size=FONT_SIZE_BODY,
                weight=ft.FontWeight.BOLD,
                color=ft.Colors.BLACK
            )

        ]
    )