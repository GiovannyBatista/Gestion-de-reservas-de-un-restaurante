import flet as ft

from config.theme import (
    COLOR_WP,
    COLOR_SUBTEXT,
    COLOR_GREY,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD
)

from component.side_bar import build_side_bar
from component.menu import build_dropdown
from config.db_historial import get_clientes, get_reservas_by_cliente
from config.historial_config import cliente_card, reserva_card

def build_historial_view(page: ft.Page) -> ft.Row:

    side_bar = build_side_bar(page)

    clientes = get_clientes()

    datos_cliente = ft.Column(
        spacing=15
    )

    empty_state = ft.Container(
        expand=True,
        height=400,
        border_radius=RADIUS_CARD,
        bgcolor=COLOR_WP,
        alignment=ft.Alignment.CENTER,

        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20,

            controls=[

                ft.Icon(
                    ft.Icons.PERSON_SEARCH,
                    size=120,
                    color=COLOR_GREY
                ),

                ft.Text(
                    "Selecciona un cliente",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=COLOR_SUBTEXT
                ),

                ft.Text(
                    "Consulta el historial completo de reservas",
                    size=18,
                    color=COLOR_GREY
                )
            ]
        )
    )

    datos_cliente.controls = [empty_state]

  
    def change_cliente(e):

        id_cliente = e.control.value

        reservas = get_reservas_by_cliente(id_cliente)

        
        if not reservas:

            datos_cliente.controls = [

                ft.Container(
                    padding=40,
                    border_radius=RADIUS_CARD,
                    bgcolor=COLOR_WP,

                    content=ft.Text(
                        "Este cliente no tiene reservas",
                        size=20,
                        color=COLOR_SUBTEXT
                    )
                )
            ]

            page.update()
            return

        cliente = reservas[0]["cliente"]

        cliente_info = cliente_card(
            cliente=cliente["nombre"],
            correo=cliente["correo"],
            telefono=cliente["telefono"],
            total_reserva=len(reservas)
        )

        reservas_cards = [

            reserva_card(
                mesa_num=reserva["mesa"]["id_mesa"],
                estado=reserva["estado_reserva"],
                ubicacion=reserva["mesa"]["ubicacion"],
                capacidad_mesa=reserva["mesa"]["capacidad"],
                fecha=reserva["fecha_reserva"],
                hora_inicio=str(reserva["hora_inicio"])[:5],
                numero_persona=reserva["numero_persona"],
                id_reserva=reserva["id_reserva"],
                comentario=reserva["comentario"]
            )

            for reserva in reservas
        ]

        datos_cliente.controls = [
            cliente_info,
            *reservas_cards
        ]

        page.update()

    dropdown = build_dropdown(
        page,
        label="Elige un cliente",
        hint="Seleccionar un cliente",

        options=[
            ft.dropdown.Option(
                key=str(cliente["id_cliente"]),
                text=cliente["nombre"]
            )
            for cliente in clientes
        ],

        on_change=change_cliente
    )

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
                    "Historial De Reservas",
                    size=FONT_SIZE_TITLE,
                    weight=ft.FontWeight.BOLD,
                    color=COLOR_SUBTEXT
                ),

                ft.Text(
                    "Consulta el historial completo por cliente",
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

    dropdown_container = ft.Container(
        bgcolor=COLOR_WP,
        margin=ft.Margin(left=20, right=20),
        padding=30,
        border_radius=RADIUS_CARD,
        content=dropdown
    )

    contenido = ft.Container(
        expand=True,

        padding=10,

        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,

            controls=[
                tittle,
                dropdown_container,

                ft.Container(
                    padding=20,
                    content=datos_cliente
                )
            ]
        )
    )

    historial = ft.Row(
        expand=True,
        spacing=0,

        controls=[
            side_bar,
            contenido
        ]
    )

    return historial