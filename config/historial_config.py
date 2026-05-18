import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_TEXT,
    COLOR_SUBTEXT,
    COLOR_GREEN,
    COLOR_GREY,
    COLOR_RED,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD
)



def cliente_card(cliente: str, correo: str, telefono: int, total_reserva: int):
    
    cliente_text=ft.Text(value=cliente, color=COLOR_TEXT,size=18)
    correo_text=ft.Text(value=correo, color=COLOR_TEXT,size=FONT_SIZE_BODY, weight=ft.FontWeight.BOLD)
    telefono_text=ft.Text(value=telefono, color=COLOR_TEXT,size=FONT_SIZE_BODY,weight=ft.FontWeight.BOLD)
    total_reserva_text=ft.Text(value=total_reserva, color=COLOR_TEXT,size=FONT_SIZE_BODY,weight=ft.FontWeight.BOLD)


    return ft.Container(
        padding=20,
        border_radius=RADIUS_CARD,
        bgcolor=COLOR_PRIMARY,

        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,

            controls=[

                # Cliente
                ft.Column(
                    spacing=10,
                    controls=[

                        ft.Row(
                            spacing=5,
                            controls=[
                                ft.Icon(
                                    ft.Icons.PERSON_OUTLINE,
                                    color=COLOR_TEXT,
                                    size=18
                                ),

                                ft.Text(
                                    "Cliente",
                                    color=COLOR_TEXT,
                                    size=14
                                )
                            ]
                        ),

                        cliente_text
                    ]
                ),

                # Correo
                ft.Column(
                    spacing=10,
                    controls=[

                        ft.Text(
                            "Correo",
                            color=COLOR_TEXT,
                            size=14
                        ),

                        correo_text
                    ]
                ),

                # Teléfono
                ft.Column(
                    spacing=10,
                    controls=[

                        ft.Text(
                            "Teléfono",
                            color=COLOR_TEXT,
                            size=14
                        ),

                        telefono_text
                    ]
                ),

                # Reservas
                ft.Column(
                    spacing=10,
                    controls=[

                        ft.Text(
                            "Total Reservas",
                            color=COLOR_TEXT,
                            size=14
                        ),

                        total_reserva_text
                    ]
                )
            ]
        )
    )

def reserva_card(mesa_num: int, estado: str,ubicacion: str, capacidad_mesa: int, fecha: str, hora_inicio, numero_persona: int, id_reserva: int, comentario: str="ninguno"):
    
    mesa_text=ft.Text(value=f"Mesa {mesa_num}", color=COLOR_SUBTEXT,size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD)
    ubicacion_capacidad_text=ft.Text(value=f"{ubicacion} - Capacidad: {capacidad_mesa} personas", color=COLOR_SUBTEXT,size=FONT_SIZE_BODY)
    fecha_text=ft.Text(value=fecha, color=COLOR_SUBTEXT,size=22, weight=ft.FontWeight.BOLD)
    hora_inicio_text=ft.Text(value=f"{hora_inicio} hs", color=COLOR_SUBTEXT,size=20)
    numero_persona_text= ft.Text(value=f"Personas: {numero_persona}", color=COLOR_SUBTEXT,size=22, weight=ft.FontWeight.BOLD)
    id_reserva_text= ft.Text(value=f"Reserva ID: #{id_reserva}", color=COLOR_SUBTEXT,size=22, weight=ft.FontWeight.BOLD)
    comentario_text= ft.Text(value=comentario, color=COLOR_SUBTEXT,size=18)

    return ft.Container(
        bgcolor=COLOR_WP,
        border_radius=RADIUS_CARD,
        padding=25,

        content=ft.Column(
            spacing=20,
            controls=[

                # Header
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,

                    controls=[

                        # Izquierda
                        ft.Column(
                            spacing=10,
                            controls=[

                                ft.Row(
                                    spacing=10,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[

                                        mesa_text,

                                        ft.Container(
                                            bgcolor=(

                                                ft.Colors.with_opacity(0.1, COLOR_GREEN)
                                                if estado == "confirmada" else

                                                ft.Colors.with_opacity(0.1, COLOR_RED)
                                                if estado == "cancelada" else

                                                ft.Colors.with_opacity(0.1, COLOR_GREY)

                                            ),
                                            border_radius=20,
                                            padding=ft.Padding.symmetric(
                                                horizontal=15,
                                                vertical=8
                                            ),

                                            content=ft.Text(
                                                estado,
                                                color=(
                                                    COLOR_GREEN
                                                    if estado == "confirmada" else

                                                    COLOR_RED
                                                    if estado == "cancelada" else

                                                    COLOR_GREY
                                                ),
                                                weight=ft.FontWeight.BOLD
                                            )
                                        )
                                    ]
                                ),

                                ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(
                                            ft.Icons.LOCATION_ON_OUTLINED,
                                            size=18,
                                            color=COLOR_SUBTEXT
                                        ),

                                        ubicacion_capacidad_text,

                                    ]
                                )
                            ]
                        ),

                        # Derecha
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                            spacing=5,
                            controls=[

                                ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(
                                            ft.Icons.CALENDAR_MONTH_OUTLINED,
                                            color=COLOR_SUBTEXT
                                        ),


                                        fecha_text,

                                    ]
                                ),

                                    hora_inicio_text,

                            ]
                        )
                    ]
                ),

                # Datos
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[

                        numero_persona_text,

                        id_reserva_text
                    ]
                ),

                # Nota
                ft.Container(
                    bgcolor="#D8D2C8",
                    border_radius=30,
                    padding=15,

                    content=ft.Row(
                        spacing=3,
                        controls=[

                            ft.Text(
                                "Notas:",
                                weight=ft.FontWeight.BOLD,
                                size=18,
                                color=COLOR_SUBTEXT
                            ),

                            comentario_text
                        ]
                    )
                )
            ]
        )
    )