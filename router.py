"""
Router — Flet 0.80+
"""

import flet as ft

from config.theme import COLOR_BG
from views.login_view import build_login_view
from views.recover_password_view import build_recover_password_view
from views.create_new_pasword import build_create_new_password_view
from views.dashboard_view import build_dashboard_view
from views.client_view import build_client_view
from views.admin_view import build_admin_view
from views.reserve_view import build_reserve_view
from views.disponibilidad_view import build_disponibilidad_view
from views.historial_view import build_historial_view
from views.notificaciones_view import build_notificaciones_view


def _view_profiles(page: ft.Page) -> ft.View:
    return ft.View(
        route="/",
        bgcolor=COLOR_BG,

        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,

        controls=[
            ft.SafeArea(
                content=build_login_view(page)
            )
        ],
    )


def _view_forgot_password(page: ft.Page) -> ft.View:
    return ft.View(
        route="/forgot-password",
        bgcolor=COLOR_BG,
        
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,

        controls=[
            ft.SafeArea(
                content=build_recover_password_view(page)
            )
        ],
    )
    
def _view_create_new_password(page: ft.Page) -> ft.View:
    return ft.View(
        route="/create-new-password",
        bgcolor=COLOR_BG,
        
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,

        controls=[
            ft.SafeArea(
                content=build_create_new_password_view(page)
            )
        ],
    )

def _view_dashboard(page: ft.Page) -> ft.View:
    return ft.View(
        route="/dashboard",
        bgcolor=COLOR_BG,
        padding=0,
        spacing=0,

        controls=[
            build_dashboard_view(page)
        ],
    )

def _view_client(page: ft.Page) -> ft.View:
    return ft.View(
        route="/client",
        bgcolor=COLOR_BG,
        padding=0,
        spacing=0,

        controls=[
            build_client_view(page)
        ],
    )
    
def _view_admin(page: ft.Page) -> ft.View:
    return ft.View(
        route="/admin",
        bgcolor=COLOR_BG,
        padding=0,
        spacing=0,

        controls=[
            build_admin_view(page)
        ],
    )

    
def _view_reserve(page: ft.Page) -> ft.View:
    return ft.View(
        route="/reserve",
        bgcolor=COLOR_BG,
        padding=0,
        spacing=0,

        controls=[
            build_reserve_view(page)
        ],
    )

def _view_disponibilidad(page: ft.Page) -> ft.View:
    return ft.View(
        route="/disponibilidad",
        bgcolor=COLOR_BG,
        padding=0,
        spacing=0,

        controls=[
            build_disponibilidad_view(page)
        ],
    )

def _view_historial(page: ft.Page) -> ft.View:
    return ft.View(
        route="/historial",
        bgcolor=COLOR_BG,
        padding=0,
        spacing=0,

        controls=[
            build_historial_view(page)
        ],
    )

def _view_notificaciones(page: ft.Page) -> ft.View:
    return ft.View(
        route="/notificaciones",
        bgcolor=COLOR_BG,
        padding=0,
        spacing=0,

        controls=[
            build_notificaciones_view(page)
        ],
    )

ROUTES = {
    "/": _view_profiles,
    "/forgot-password": _view_forgot_password,
    "/create-new-password": _view_create_new_password,
    "/client": _view_client,
    "/dashboard": _view_dashboard,
    "/admin": _view_admin,
    "/reserve": _view_reserve,
    "/disponibilidad": _view_disponibilidad,
    "/historial": _view_historial,
    "/notificaciones": _view_notificaciones
}

def navigate_to(page: ft.Page, route: str) -> None:

    page.route = route

    page.views.clear()

    view_builder = ROUTES.get(route)

    if view_builder:
        page.views.append(view_builder(page))

    page.update()


def setup_router(page: ft.Page) -> None:

    def view_pop(e: ft.ViewPopEvent) -> None:
        if len(page.views) > 1:
            page.views.pop()
            page.update()

    page.on_view_pop = view_pop

    navigate_to(page, "/")
