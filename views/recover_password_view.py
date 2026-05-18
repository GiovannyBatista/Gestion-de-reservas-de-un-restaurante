import flet as ft
from config.theme import (
    COLOR_PRIMARY, COLOR_WP, COLOR_TEXT,
    FONT_SIZE_BODY, FONT_SIZE_TITLE, RADIUS_CARD)
from component.input import build_input
from component.logo import build_logo
from config.db_login import send_recovery



def build_recover_password_view(page: ft.Page) -> ft.Column:
    from router import navigate_to
        
    container_logo = ft.Container(
    content=ft.Column(
        controls=[
            build_logo(ft.Icons.RESTAURANT),
            
            ft.Text(
                "Recuperar Contraseña",
                size= FONT_SIZE_TITLE,
                color=COLOR_TEXT,
                weight=ft.FontWeight.BOLD
            ),
            ft.Text(
                "Ingresa tu correo electrónico para recuperar tu contraseña",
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
    container_email = build_input(
        label="Correo electrónico",
        hint="Jhontorr@gmail.com",
        prefix_icon=ft.Icons.MAIL_OUTLINE
    )
    
    message = ft.Text(
        "")
    
    # Buttons
    send_button = ft.ElevatedButton(
        content="Enviar enlace de recuperación",
        bgcolor=COLOR_PRIMARY,
        color=COLOR_TEXT,
        width=400,
        height=40,
        on_click=lambda e: send_recovery(e, page, container_email, "/create-new-password", message, "administrador", "correo")
    )
    
    
    
    back_login_btn = ft.Container(
        content=ft.Row(
            controls=[ft.Icon(ft.Icons.ARROW_BACK_IOS_NEW_ROUNDED, color=COLOR_PRIMARY, size=14),
                      ft.Text("Volver al inicio de sesión", size=14, color=COLOR_PRIMARY, weight=ft.FontWeight.BOLD)
                      ], spacing=4, tight=True
        ), on_click=lambda _: navigate_to(page, "/"),
        ink=True
    )

    # Layout
     # Form section
    form_container = ft.Container(
        content=ft.Column(
            controls=[
                container_email,
                message,
                ft.Text(
                    "Ingresa el correo asociado a tu cuenta. Te enviaremos un enlace para restablecer tu contraseña.",
                    size=FONT_SIZE_BODY,
                    color=ft.Colors.BLACK54,
                    width=400,
                    text_align=ft.TextAlign.CENTER
                ),
                send_button,
                back_login_btn
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        ),
        bgcolor=COLOR_WP,
        padding=40,
        width=400,
    )

    # Main container
    recover_container = ft.Container(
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

    return recover_container