import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_GREEN,
    COLOR_RED,
    COLOR_SUBTEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    FONT_SIZE_SUBTITLE,
    FONT_SIZE_BADGE,
    RADIUS_CARD
)


def card_confirmacion_reserva(tipo: str, correo: str, estado: str, fecha: str, hora, personas, mesas, notas, fecha_envio):
    titulos_text=ft.Text(
        value="Confirmación de Reserva - Restaurante" if tipo == "realizada" else "Cancelación de Reserva - Restaurante" if tipo == "cancelada" else "Modificación de Reserva - Restaurante",
        weight=ft.FontWeight.BOLD,
        size=FONT_SIZE_TITLE,
        color=COLOR_SUBTEXT
        )
    correo_text= ft.Text(correo, size=FONT_SIZE_BODY,color=COLOR_SUBTEXT)
    fecha_text=ft.Text(fecha, size=FONT_SIZE_SUBTITLE, color=COLOR_SUBTEXT, weight=ft.FontWeight.BOLD)
    fecha_text=ft.Text(fecha, size=FONT_SIZE_SUBTITLE, color=COLOR_SUBTEXT, weight=ft.FontWeight.BOLD)
    hora_text=ft.Text(hora, size=FONT_SIZE_SUBTITLE, color=COLOR_SUBTEXT, weight=ft.FontWeight.BOLD)
    personas_text=ft.Text(personas, size=FONT_SIZE_SUBTITLE, color=COLOR_SUBTEXT, weight=ft.FontWeight.BOLD)
    mesas_text=ft.Text(f"Mesa {mesas}", size=FONT_SIZE_SUBTITLE, color=COLOR_SUBTEXT, weight=ft.FontWeight.BOLD)
    notas_text=ft.Text(notas, size=FONT_SIZE_SUBTITLE, color=COLOR_SUBTEXT)
    fecha_envio_text=ft.Text(f"Enviado el {fecha_envio}", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)
    
    
    return ft.Container(
        expand=True,
        padding=20,
        border_radius=20,
        bgcolor=ft.Colors.WHITE,
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=10,
            color=ft.Colors.BLACK12,
            offset=ft.Offset(0, 3),
        ),

        content=ft.Column(
            spacing=15,
            controls=[

                # Encabezado
                ft.Row(
                    expand=True,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    

                    controls=[

                        ft.Row(
                            controls=[
                                ft.Container(
                                    width=50,
                                    height=50,
                                    border_radius=12,
                                    bgcolor=ft.Colors.with_opacity(0.1, COLOR_GREEN),
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Icon(
                                        ft.Icons.CHECK,
                                        color= COLOR_GREEN
                                    )
                                ),

                                ft.Column(
                                    spacing=4,
                                    controls=[
                                        
                                        ft.Row(
                                            spacing= 10,
                                            controls=[
                                                titulos_text,
                                                
                                                ft.Container(
                                                    padding=ft.Padding.symmetric(
                                                        horizontal=12,
                                                        vertical=6
                                                    ),
                                                    border_radius=RADIUS_CARD,
                                                    bgcolor=(
                                                        ft.Colors.with_opacity(0.1, COLOR_GREEN)
                                                        if tipo == "realizada" else

                                                        ft.Colors.with_opacity(0.1, COLOR_RED)
                                                        if tipo == "cancelada" else

                                                        ft.Colors.with_opacity(0.1, COLOR_PRIMARY)

                                                    ),
                                                    content=ft.Text(
                                                        "Reserva realizada",
                                                        color=(
                                                            COLOR_GREEN
                                                            if tipo == "realizada" else

                                                            COLOR_RED
                                                            if tipo == "cancelada" else

                                                            COLOR_PRIMARY
                                                        ),
                                                        size=FONT_SIZE_BADGE,
                                                    )
                                                )
                                                
                                                
                                                
                                            ]
                                            
                                        ),
                                        
                                        ft.Row(
                                            spacing=5,
                                            controls=[
                                                ft.Text(
                                                    "Enviado a:",
                                                    size=FONT_SIZE_BADGE,
                                                    color=COLOR_SUBTEXT,
                                                    weight=ft.FontWeight.BOLD
                                                ),
                                                correo_text
                                            ]
                                        ),

                                        
                                    ]
                                )
                            ]
                        ),

                        ft.Container(
                            
                            padding=ft.Padding.symmetric(
                                horizontal=20,
                                vertical=6
                                ),
                            border_radius=RADIUS_CARD,
                            bgcolor=(
                                
                                ft.Colors.with_opacity(0.1, COLOR_GREEN)
                                if estado == "enviada" else

                                ft.Colors.with_opacity(0.1, COLOR_RED)

                                ),
                            content=ft.Text(
                                estado,
                                    color=(
                                        COLOR_GREEN
                                        if estado == "enviada" else

                                        COLOR_RED
                                        ),
                                    size=FONT_SIZE_BADGE,
                                    weight=ft.FontWeight.BOLD
                                    ),
                            
                            )
                    ]
                ),

                # Detalles
                ft.Container(
                    padding=20,
                    border_radius=RADIUS_CARD,
                    bgcolor= COLOR_WP,

                    content=ft.Column(
                        spacing=15,
                        controls=[

                            ft.Text(
                                "Detalles De Reserva",
                                weight=ft.FontWeight.W_500,
                                color=COLOR_SUBTEXT
                            ),

                            ft.Row(
                                spacing=30,

                                controls=[
                                    ft.Column(
                                        spacing=4,
                                        controls=[
                                            ft.Text(
                                                "Fecha: ",
                                                size=FONT_SIZE_BADGE,
                                                color=COLOR_SUBTEXT,
                                            ),

                                            fecha_text
                                        ]
                                    ),
                                    ft.Column(
                                        spacing=4,
                                        controls=[
                                            ft.Text(
                                                "Hora: ",
                                                size=FONT_SIZE_BADGE,
                                                color=COLOR_SUBTEXT,
                                            ),

                                            hora_text
                                        ]
                                    ),
                                    ft.Column(
                                        spacing=4,
                                        controls=[
                                            ft.Text(
                                                "Personas: ",
                                                size=FONT_SIZE_BADGE,
                                                color=COLOR_SUBTEXT,
                                            ),

                                            personas_text
                                        ]
                                    ),
                                    ft.Column(
                                        spacing=4,
                                        controls=[
                                            ft.Text(
                                                "Mesa: ",
                                                size=FONT_SIZE_BADGE,
                                                color=COLOR_SUBTEXT,
                                            ),

                                            mesas_text
                                        ]
                                    )
                                ]
                            ),

                            ft.Divider(),

                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(
                                        "Notas:",
                                        weight=ft.FontWeight.BOLD,
                                        color=COLOR_SUBTEXT
                                    ),

                                    notas_text
                                ]
                            )
                        ]
                    )
                ),

                fecha_envio_text
            ]
        )
    )