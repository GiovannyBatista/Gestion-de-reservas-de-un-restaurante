import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_TEXT,
    COLOR_SUBTEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD
)

from component.side_bar import build_side_bar
from config.disponibilidad_config import load_cards, mesa_card, build_add_button
from config.db_disponibilidad import get_mesas


def build_disponibilidad_view(page: ft.Page) -> ft.Row:
    
    def filtrar_mesas(e):

        texto = e.control.value.lower()

        mesas_filtradas = [

            mesa for mesa in get_mesas()

            if texto in f"mesa {mesa['id_mesa']}".lower()
            or texto in mesa["ubicacion"].lower()
        ]

        cards_grid.controls = [

            *[
                mesa_card(
                    page=page,
                    cards_grid=cards_grid,
                    mesa_num=mesa["id_mesa"],
                    ubicacion=mesa["ubicacion"],
                    capacidad=mesa["capacidad"]
                )
                for mesa in mesas_filtradas
            ],
            build_add_button(page, cards_grid)
        ]

        page.update()
    
    mesas = get_mesas()

    rows = []
    
    cards_grid = ft.GridView(
        expand=True,
        runs_count=3,
        max_extent=350,
        child_aspect_ratio=1.6,
        spacing=20,
        run_spacing=20,
    )
    
    
    for i in range(0, len(mesas), 3):

        fila = ft.Row(
            spacing=20,
            alignment=ft.MainAxisAlignment.START,
            controls=[
                mesa_card(
                    page=page,
                    cards_grid=cards_grid,
                    mesa_num=mesa["id_mesa"],
                    ubicacion=mesa["ubicacion"],
                    capacidad=mesa["capacidad"]
                )
                for mesa in mesas[i:i+3]
            ]
        )

        rows.append(fila)

    tittle= ft.Container(
        padding=ft.Padding(top= 5, bottom=10, left=20, right=20),
        
        content= ft.Column(
            spacing=5,
            controls=[
            ft.Text("Disponibilidad De Mesas", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),
            ft.Text("Consulta la disponibilidad en tiempo real", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT),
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
        content=ft.SearchBar(bar_hint_text="Buscar por mesa o ubicacion...", bar_leading=ft.Icon(ft.Icons.SEARCH), bar_bgcolor="white",bar_overlay_color=COLOR_PRIMARY, width=float("inf"), on_change=filtrar_mesas)
    )
    
    cards = ft.Container(
        padding=20,
        expand=True,
        content=cards_grid
    )
    
    load_cards(page, cards_grid)
    

    side_bar = build_side_bar(page)

    contenido = ft.Container(
        expand=True,
        
        padding=10,
        content=ft.Column(
            expand=True,

            scroll=ft.ScrollMode.AUTO,
            
            controls=[
                tittle,
                scearch_data,
                cards
                
                
            ]
        )
    )

    disponibilidad = ft.Row(
        expand=True,
        spacing=0,
        controls=[
            side_bar,
            contenido
        ]
    )

    return disponibilidad