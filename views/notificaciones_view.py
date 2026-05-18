import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_SUBTEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD
)

from component.side_bar import build_side_bar
from config.db_notificacion import get_notificaciones
from config.notificacion_config import card_confirmacion_reserva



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