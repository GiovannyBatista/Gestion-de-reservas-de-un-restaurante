import flet as ft

from config.theme import (
    COLOR_SUBTEXT,
    COLOR_WP,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD,
    COLOR_ORANGE,
    COLOR_BLUE,
    COLOR_GREEN,
    COLOR_PURPLE,
    COLOR_RED,
    COLOR_GREY
)

from component.side_bar import build_side_bar
from config.db_dashboard import get_dashboard_data, get_next_reservations

def data_card(title: str, value: str, icon: ft.Icons, color_icon: str) -> ft.Container:
    return ft.Container(
        expand=True,   
    
        padding=20,
        bgcolor=COLOR_WP,
        border_radius=RADIUS_CARD,
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Container(
                    width=40,
                    height=40,
                    border_radius=10,
                    bgcolor=ft.Colors.with_opacity(0.2, color_icon),
                    content=ft.Icon(icon, size=20, color= color_icon)
                ),
                ft.Text(title, size=FONT_SIZE_BODY, color=COLOR_SUBTEXT),
                ft.Text(value, size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT)
            ]
        )
    )

def build_dashboard_view(page: ft.Page) -> ft.Row:

    side_bar = build_side_bar(page)
    
    tittle= ft.Container(
        padding=ft.Padding(top= 5, bottom=10, left=20, right=20),
        
        content= ft.Column(
            spacing=5,
            controls=[
            ft.Text("Dashboard", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),
            ft.Text("Resumen general del sistema de reservas", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT),
            ft.Container(
                height=1,
                margin=ft.Margin(top=5),
                bgcolor=ft.Colors.BLACK,
                )
            ]
        )
    )
    
    dashboard_data = get_dashboard_data()
    
    info= ft.Container(
        
        padding=20,
        
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20,
            
            controls=[
                data_card("Reservas Hoy", dashboard_data["reservas_hoy"], ft.Icons.CALENDAR_MONTH, COLOR_BLUE),
                data_card("Clientes Totales", dashboard_data["clientes_totales"], ft.Icons.PEOPLE, COLOR_GREEN),
                data_card("Reservas Activas", dashboard_data["reservas_activas"], ft.Icons.ACCESS_TIME, COLOR_ORANGE),
                data_card("Tasa de Ocupación", dashboard_data["tasa_ocupacion"], ft.Icons.EVENT_SEAT, COLOR_PURPLE)
            ]
        )
    )
    
    reservas = get_next_reservations()
    
    dashboard_table = ft.Container(

        expand=True,
        padding=20,

        content=ft.Column(

            horizontal_alignment=ft.CrossAxisAlignment.START,

            controls=[

                ft.Text("Próximas Reservas", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),

                ft.Container(
                    
                    width=float("inf"),
                    bgcolor=COLOR_WP,

                    border_radius=RADIUS_CARD,

                    padding=10,

                    content=ft.DataTable(

                        expand=True,
                        columns=[

                            ft.DataColumn(ft.Text("Cliente", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                            ft.DataColumn(ft.Text("Fecha", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                            ft.DataColumn(ft.Text("Hora", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                            ft.DataColumn(ft.Text("Mesa", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                            ft.DataColumn(ft.Text("Capacidad", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),
                            ft.DataColumn(ft.Text("Estado", size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)),

                        ],

                        rows=[

                            ft.DataRow(

                                cells=[

                                    ft.DataCell(
                                        ft.Text(r["cliente"], size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)
                                    ),

                                    ft.DataCell(
                                        ft.Text(str(r["fecha"]), size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)
                                    ),

                                    ft.DataCell(
                                        ft.Text(str(r["hora"][:5]), size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)
                                    ),

                                    ft.DataCell(
                                        ft.Text(str(r["mesa"]), size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)
                                    ),

                                    ft.DataCell(
                                        ft.Text(str(r["capacidad"]), size=FONT_SIZE_BODY, color=COLOR_SUBTEXT)
                                    ),

                                    ft.DataCell(
                                        ft.Container(
                                            
                                            padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                                            border_radius=RADIUS_CARD,
                                            bgcolor=(
                                                ft.Colors.with_opacity(0.1, COLOR_GREEN)
                                                if r["estado"] == "confirmada" else
                                                ft.Colors.with_opacity(0.1, COLOR_RED)
                                                if r["estado"] == "cancelada" else
                                                ft.Colors.with_opacity(0.1, COLOR_GREY)
                                                ),
                                            content=ft.Text(r["estado"], size=FONT_SIZE_BODY, weight=ft.FontWeight.BOLD,
                                                            color=(
                                                                COLOR_GREEN if r["estado"] == "confirmada" else
                                                                COLOR_RED if r["estado"] == "cancelada" else
                                                                COLOR_GREY
                                                            )
                                                            )
                                        )
                                    ),

                                ]

                            )

                            for r in reservas

                        ]

                    )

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
                info,
                dashboard_table
            ]
        )
    )

    dashboard = ft.Row(
        expand=True,
        spacing=0,
        controls=[
            side_bar,
            contenido
        ]
    )

    return dashboard