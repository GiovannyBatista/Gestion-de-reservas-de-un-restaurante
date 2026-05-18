import flet as ft
from config.theme import (
    COLOR_PRIMARY, COLOR_WP, COLOR_TEXT,
    FONT_SIZE_BODY, FONT_SIZE_TITLE, RADIUS_CARD)
from component.input import build_input
from component.logo import build_logo
from config.db_login import update_password



def build_create_new_password_view(page: ft.Page) -> ft.Column:
    from router import navigate_to
    
    container_logo = ft.Container(
    content=ft.Column(
        controls=[
            build_logo(ft.Icons.RESTAURANT),
            
            ft.Text(
                "Crear Nueva Contraseña",
                size= FONT_SIZE_TITLE,
                color=COLOR_TEXT,
                weight=ft.FontWeight.BOLD
            ),
            ft.Text(
                "Te ayudaremos a crear una nueva contraseña para tu cuenta",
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

    
    # Entrada
    container_new_password = build_input(
        label="Nueva contraseña",
        hint="••••••••",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True
    )
    
    container_repeat_new_password = build_input(
        label="Repetir nueva contraseña",
        hint="••••••••",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True
    )
    
    message = ft.Text(
        "")
    
    # Buttons
    new_password_button = ft.ElevatedButton(
        content="Crear nueva contraseña",
        bgcolor=COLOR_PRIMARY,
        color=COLOR_TEXT,
        width=400,
        height=40,
        on_click=lambda e: update_password(e, page, container_new_password, container_repeat_new_password, "/", message, "administrador", "correo", "contraseña")
    )
    

    # Layout
     # Form section
    form_container = ft.Container(
        content=ft.Column(
            controls=[
                container_new_password,
                container_repeat_new_password,
                message,
                new_password_button
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        ),
        bgcolor=COLOR_WP,
        padding=40,
        width=400,
    )

    # Main container
    create_np_container = ft.Container(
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

    return create_np_container