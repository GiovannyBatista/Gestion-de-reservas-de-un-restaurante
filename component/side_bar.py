import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_TEXT,
    FONT_SIZE_BODY,
)

from component.logo import build_logo
from config.db_login import cerrar_sesion


def option_btn(
    icon: ft.Icons,
    selected_icon: ft.Icons,
    label: str
) -> ft.NavigationRailDestination:

    return ft.NavigationRailDestination(
        icon=ft.Icon(icon, color="white"),
        selected_icon=ft.Icon(selected_icon, color="orange"),
        label=label
    )


def build_side_bar(page: ft.Page) -> ft.Container:
    
    def change_page(e):
        from router import navigate_to

        routes = {
            0: "/dashboard",
            1: "/client",
            2: "/admin",
            3: "/reserve",
            4: "/disponibilidad",
            5: "/historial",
            6: "/notificaciones"
            
        }

        route = routes.get(e.control.selected_index)

        if route:
            navigate_to(page, route)

    header = ft.Container(
        padding=20,

        border=ft.Border(
            bottom=ft.BorderSide(1, "#ffffffff")
        ),

        content=ft.Row(
            controls=[
                build_logo(ft.Icons.RESTAURANT, 30),

                ft.Column(
                    spacing=0,
                    controls=[
                        ft.Text(
                            "Restaurante",
                            size=FONT_SIZE_BODY,
                            color=COLOR_TEXT,
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Text(
                            f"Usuario: {page.user_name}",
                            size=FONT_SIZE_BODY,
                            color=COLOR_TEXT
                        )
                    ]
                )
            ]
        )
    )
    
    route_index = {
    "/dashboard": 0,
    "/client": 1,
    "/admin": 2,
    "/reserve": 3,
    "/disponibilidad": 4,
    "/historial": 5,
    "/notificaciones": 6
    }

    navigation = ft.Container(
        expand=True,
        padding=10,

        content=ft.NavigationRail(
            selected_index=route_index.get(page.route, 0),
            on_change=change_page,
            
            min_width=80,
            min_extended_width=250,
            extended=True,
            bgcolor=COLOR_PRIMARY,
            label_type=ft.NavigationRailLabelType.NONE,
            group_alignment=-1.0,
            indicator_color="white",

            destinations=[
                option_btn(
                    ft.Icons.DASHBOARD_OUTLINED,
                    ft.Icons.DASHBOARD,
                    "Dashboard"
                ),

                option_btn(
                    ft.Icons.PEOPLE_OUTLINED,
                    ft.Icons.PEOPLE,
                    "Clientes"
                ),
                
                option_btn(
                    ft.Icons.SHIELD_OUTLINED, 
                    ft.Icons.SHIELD, 
                    "Administradores"
                    ),
                option_btn(
                    ft.Icons.CALENDAR_MONTH_OUTLINED, 
                    ft.Icons.CALENDAR_MONTH, 
                    "Reservas"
                    ),
                option_btn(
                    ft.Icons.GRID_VIEW_OUTLINED, 
                    ft.Icons.GRID_VIEW, 
                    "Disponibilidad"
                    ),
                option_btn(
                    ft.Icons.HISTORY_OUTLINED, 
                    ft.Icons.HISTORY, 
                    "Historial"
                    ),
                option_btn(
                    ft.Icons.MAIL_OUTLINE, 
                    ft.Icons.MAIL, 
                    "Notificaciones"
                    ),

                
            ]
        )
    )

    logout_out = ft.Container(
    padding=20,
    ink=True,
    on_click=lambda e: cerrar_sesion(page),

    content=ft.Row(
        width=float("inf"),
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Icon(
                ft.Icons.LOGOUT,
                color="white"
            ),

            ft.Text(
                "Cerrar sesión",
                size=FONT_SIZE_BODY,
                color=COLOR_TEXT
            )
        ]
    )
)

    side_bar = ft.Container(
        width=250,
        bgcolor=COLOR_PRIMARY,

        content=ft.Column(
            expand=True,
            spacing=0,

            controls=[
                header,
                navigation,
                logout_out
            ]
        )
    )

    return side_bar 
