import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_TEXT,
    COLOR_GREY,
    COLOR_GREEN,
    COLOR_RED,
    COLOR_BLUE,
    COLOR_SUBTEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    FONT_SIZE_SUBTITLE,
    FONT_SIZE_BADGE,
    RADIUS_CARD
)

from component.side_bar import build_side_bar
from config.db_notificacion import get_notificaciones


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



def build_notificaciones_view(page: ft.Page) -> ft.Row:


    side_bar = build_side_bar(page)

    notificaciones = get_notificaciones()

    cards_column = ft.Column(
        spacing=15
    )
    
    def load_notifications(data):

        cards_column.controls = [

            card_confirmacion_reserva(

                tipo=notificacion["tipo"],

                correo=notificacion["reserva"]["cliente"]["correo"],

                estado=notificacion["estado_envio"],

                fecha=notificacion["reserva"]["fecha_reserva"],

                hora=str(
                    notificacion["reserva"]["hora_inicio"]
                )[:5],

                personas=notificacion["reserva"]["numero_persona"],

                mesas=notificacion["reserva"]["mesa"]["id_mesa"],

                notas=(
                    notificacion["reserva"]["comentario"]
                    if notificacion["reserva"]["comentario"]
                    else "Sin notas"
                ),

                fecha_envio=notificacion["fecha_envio"]

            )

            for notificacion in data
        ]

        page.update()
        
    def filtrar_notificaciones(e):

        texto = e.control.value.lower()

        filtradas = [

            notificacion

            for notificacion in notificaciones

            if (
                texto in notificacion["reserva"]["cliente"]["correo"].lower()

                or

                texto in notificacion["reserva"]["cliente"]["nombre"].lower()
            )
        ]

        load_notifications(filtradas)
    
    tittle = ft.Container(
        padding=ft.Padding(
            top=5,
            bottom=10,
            left=20,
            right=20
        ),

        content=ft.Column(
            spacing=5,
            controls=[

                ft.Text(
                    "Historial De Notificaciones",
                    size=FONT_SIZE_TITLE,
                    weight=ft.FontWeight.BOLD,
                    color=COLOR_SUBTEXT
                ),

                ft.Text(
                    "Registro de todas las notificaciones enviadas por correo electrónico",
                    size=FONT_SIZE_BODY,
                    color=COLOR_SUBTEXT
                ),

                ft.Container(
                    height=1,
                    margin=ft.Margin(top=5),
                    bgcolor=ft.Colors.BLACK,
                )
            ]
        )
    )
    
    scearch_data=ft.Container(
        bgcolor=COLOR_WP,
        margin=ft.Margin(left=20, right=20),
        padding=30,
        border_radius=RADIUS_CARD,
        content=ft.SearchBar(bar_hint_text="Buscar por nombre o correo...", bar_leading=ft.Icon(ft.Icons.SEARCH), bar_bgcolor="white",bar_overlay_color=COLOR_PRIMARY, width=float("inf"), on_change=filtrar_notificaciones)
    )
    
    notificaciones_data=ft.Container(
        padding=20,
        content= cards_column
        
    )
    
    load_notifications(notificaciones)

    contenido = ft.Container(
        expand=True,

        padding=10,

        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,

            controls=[
                tittle,
                scearch_data,
                notificaciones_data


            ]
        )
    )

    notificaciones_view = ft.Row(
        expand=True,
        spacing=0,

        controls=[
            side_bar,
            contenido
        ]
    )

    return notificaciones_view