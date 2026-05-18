import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_TEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD,
    COLOR_SUBTEXT,
    COLOR_PURPLE,
    COLOR_GREEN,
    COLOR_BLUE
)

from component.side_bar import build_side_bar
from config.admin_config import (
    data_card,
    build_tabs,
    build_content,
    open_admin_dialog
)
from config.db_admin import get_admin_data


def build_admin_view(page: ft.Page) -> ft.Row:
    
    admin_data=get_admin_data()

    side_bar = build_side_bar(page)
    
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
                                ft.Text("Gestón de Administradores", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),
                                ft.Text("Administra el personal y monitorea las sesiones del sistema", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT),
                            ]
                        ),
                        ft.ElevatedButton(

                            content="Nuevo Admin",
                            icon=ft.Icons.ADD,
                            bgcolor=COLOR_PRIMARY,
                            color=COLOR_TEXT,
                            on_click=lambda e: open_admin_dialog(page,table,"Nuevo Administrador","Crear Administrador")
                            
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
    
    info= ft.Container(
        
        padding=20,
        
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=40,
            
            controls=[
                data_card("Total Admins", admin_data["total_admins"], ft.Icons.SUPERVISOR_ACCOUNT, COLOR_PURPLE),
                data_card("Sesiones Activas", admin_data["sesiones_activas"], ft.Icons.ONLINE_PREDICTION, COLOR_GREEN),
                data_card("Sesiones Hoy", admin_data["sesiones_hoy"], ft.Icons.HISTORY, COLOR_BLUE)
            ]
        )
    )
    
    selected_tab = 0
    
    table = ft.DataTable(
            expand=True,
            columns=[
                ft.DataColumn(ft.Text("Administrador", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                ft.DataColumn(ft.Text("Correo", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                ft.DataColumn(ft.Text("Estado", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                ft.DataColumn(ft.Text("Acciones", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT))
            ],
            rows=[]
        )

    content_area = ft.Container(
        padding=20
    )

    def change_tab(index):

        nonlocal selected_tab

        selected_tab = index

        tabs.content = build_tabs(
            selected_tab,
            change_tab
        )

        content_area.content = build_content(
            page,
            selected_tab,
            table
        )

        page.update()
        
    tabs = ft.Container(
        
        margin=ft.Margin.symmetric(horizontal=20),

        bgcolor="white",

        border_radius=30,

        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=8,
            color=ft.Colors.BLACK12,
            offset=ft.Offset(0, 2),
        ),

        content=build_tabs(
            selected_tab,
            change_tab
        )
    )
    
    # contenido inicial
    content_area.content = build_content(
        page,
        selected_tab,
        table
    )

    
    




    contenido = ft.Container(
        expand=True,
        
        padding=10,
        content=ft.Column(
            expand=True,

            scroll=ft.ScrollMode.AUTO,
            
            controls=[
                tittle,
                info,
                tabs,
                content_area
                
                
            ]
        )
    )

    admin = ft.Row(
        expand=True,
        spacing=0,
        controls=[
            side_bar,
            contenido
        ]
    )

    return admin