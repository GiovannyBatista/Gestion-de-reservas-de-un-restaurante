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
from config.db_reserve import get_reservas
from config.reserve_config import load_table, open_reserve_dialog



def build_reserve_view(page: ft.Page) -> ft.Row:

    side_bar = build_side_bar(page)
    
    reservas = get_reservas()
    
    def search_reserve(e):

        texto = e.control.value.lower()

        filtrados = [

            c for c in reservas

            if (
                texto in c["nombre"].lower()
                or texto in f'mesa {c["id_mesa"]}'.lower()
            )

        ]

        load_table(page, filtrados, table)
    
    table = ft.DataTable(


        expand=True,

        columns=[

            ft.DataColumn(ft.Text("Cliente", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Fecha & Hora", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Mesa", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Personas", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Estado", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Acciones", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT))

        ],

        rows=[]
    )
    
    load_table(page,reservas, table)
    
    tittle = ft.Container(
        
        padding=ft.Padding(top=5, bottom=10, left=20, right=20),
        
        content=ft.Column(

            spacing=5,

            controls=[

                ft.Row(
                    
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    
                    controls=[

                        ft.Column(

                            spacing=2,

                            controls=[
                                ft.Text("Gestón de Reservas", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),
                                ft.Text("Administra todas las reservas del restaurante", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT),
                            ]
                        ),
                        ft.ElevatedButton(

                            content="Nueva Reserva",
                            icon=ft.Icons.ADD,
                            bgcolor=COLOR_PRIMARY,
                            color=COLOR_TEXT,
                            on_click=lambda e: open_reserve_dialog(page,table,"Nueva Reserva","Crear Reserva")
                        
                            
                        )
                    ]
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
        content=ft.SearchBar(bar_hint_text="Buscar por cliente o mesa...", bar_leading=ft.Icon(ft.Icons.SEARCH), bar_bgcolor="white",bar_overlay_color=COLOR_PRIMARY, width=float("inf"), on_change=search_reserve)
    )
    
    reserve_table = ft.Container(

        expand=True,
        padding=20,

        content=ft.Column(

            horizontal_alignment=ft.CrossAxisAlignment.START,

            controls=[

                ft.Text("Reservas", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),

                ft.Container(
                    
                    width=float("inf"),
                    bgcolor=COLOR_WP,

                    border_radius=RADIUS_CARD,

                    padding=10,

                    content=table
                )
            ]
        )
    )

    contenido = ft.Container(
        expand=True,
        
        padding=10,
        content=ft.Column(
            expand=True,

            scroll=ft.ScrollMode.AUTO,
            
            controls=[
                tittle,
                scearch_data,
                reserve_table
                
                
            ]
        )
    )

    reserve = ft.Row(
        expand=True,
        spacing=0,
        controls=[
            side_bar,
            contenido
        ]
    )

    return reserve