import flet as ft
from config.theme import (
    COLOR_PRIMARY, COLOR_WP, COLOR_TEXT,
    FONT_SIZE_BODY, FONT_SIZE_TITLE, RADIUS_CARD)

from component.input import build_input
from component.logo import build_logo
from config.db_login import login_admin



def build_login_view(page: ft.Page) -> ft.Column:
    from router import navigate_to
    
    container_logo = ft.Container(
    content=ft.Column(
        controls=[
            build_logo(ft.Icons.RESTAURANT),
            
            ft.Text(
                "Sistema De Reserva",
                size= FONT_SIZE_TITLE,
                color=COLOR_TEXT,
                weight=ft.FontWeight.BOLD
            ),
            ft.Text(
                "Bienvenido de nuevo, por favor inicia sesión para continuar",
                size=FONT_SIZE_BODY,
                color=COLOR_TEXT,
                text_align=ft.TextAlign.CENTER),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=10,
    ),
    bgcolor=COLOR_PRIMARY,
    padding=30,
    width=400,
    )

    
    # Entradas
    container_email = build_input(
        label="Correo electrónico",
        hint="Jhontorr@gmail.com",
        prefix_icon=ft.Icons.MAIL_OUTLINE
    )

    container_password = build_input(
        label="Contraseña",
        hint="••••••••",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True
    )
    
    # Forgot password
    container_forgot_password = ft.Container(
        content=ft.Text(
            "¿Olvidaste tu contraseña?",
            size=FONT_SIZE_BODY,
            color=COLOR_PRIMARY,
            weight=ft.FontWeight.BOLD,
            
        ), on_click=lambda _: navigate_to(page, "/forgot-password"),
            ink=True,
    )

    # Buttons
    login_button = ft.ElevatedButton(
        content="Iniciar sesión",
        bgcolor=COLOR_PRIMARY,
        color=COLOR_TEXT,
        width=400,
        height=40,
        on_click=lambda e: login_admin(e, page, container_email, container_password, message)
    )
    
    message = ft.Text(
        "")

    # Layout
     # Form section
    form_container = ft.Container(
        content=ft.Column(
            controls=[
                container_email,
                container_password,
                login_button,
                message,
                container_forgot_password
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        ),
        bgcolor=COLOR_WP,
        padding=40,
        width=400,
    )

    # Main container
    login_container = ft.Container(
        content=ft.Column(
            controls=[
                container_logo,
                form_container,
            ],
            spacing=0,
        ),
        width=400,
        border_radius=RADIUS_CARD,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
    )

    return login_container