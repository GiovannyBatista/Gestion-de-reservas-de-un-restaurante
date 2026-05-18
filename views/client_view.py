import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_TEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD,
    COLOR_SUBTEXT,
    COLOR_BLUE,
    COLOR_RED,
    COLOR_GREY
)

from config.client_config import open_client_dialog, load_table
from component.side_bar import build_side_bar
from config.db_client import get_clients




def build_client_view(page: ft.Page) -> ft.Row:

    side_bar = build_side_bar(page)
    
    clientes = get_clients()
    
    table = ft.DataTable(


        expand=True,

        columns=[

            ft.DataColumn(ft.Text("Nombre", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Correo", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Teléfono", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Reservas", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
            ft.DataColumn(ft.Text("Acciones", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT))

        ],

        rows=[]
    )

    # FUNCION PARA CARGAR CLIENTES
    

    # CARGAR TODOS AL INICIO
    load_table(page,clientes, table)

    # BUSCADOR
    def search_client(e):

        texto = e.control.value.lower()

        filtrados = [

            c for c in clientes

            if (
                texto in c["nombre"].lower()
                or texto in c["correo"].lower()
                or texto in c["telefono"].lower()
            )

        ]

        load_table(page, filtrados, table)
    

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
                                ft.Text("Gestón de Clientes", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),
                                ft.Text("Administra la informacion de tus clientes", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT),
                            ]
                        ),
                        ft.ElevatedButton(

                            content="Agregar Cliente",
                            icon=ft.Icons.ADD,
                            bgcolor=COLOR_PRIMARY,
                            color=COLOR_TEXT,
                            on_click=lambda e: open_client_dialog(page,table,"Nuevo Cliente","Crear Cliente")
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
        content=ft.SearchBar(bar_hint_text="Buscar por nombre, email o teléfono...", bar_leading=ft.Icon(ft.Icons.SEARCH), bar_bgcolor="white",bar_overlay_color=COLOR_PRIMARY, width=float("inf"), on_change=search_client)
    )
    
    
    client_table = ft.Container(

        expand=True,
        padding=20,

        content=ft.Column(

            horizontal_alignment=ft.CrossAxisAlignment.START,

            controls=[

                ft.Text("Usuarios", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),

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

            scroll=ft.ScrollMode.AUTO,
            
            controls=[
                tittle,
                scearch_data,
                client_table
                
            ]
        )
    )
    
    

    client_prueba = ft.Row(
        expand=True,
        spacing=0,
        controls=[
            side_bar,
            contenido,
            
        ]
    )

    return client_prueba