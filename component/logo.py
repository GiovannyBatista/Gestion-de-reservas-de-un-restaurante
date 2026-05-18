import flet as ft
from config.theme import (
    COLOR_TEXT, COLOR_BGLOGO,
)

def build_logo(icon_logo: ft.Icons = ft.Icons.RESTAURANT, size_logo: int = 60) -> ft.Container:
    logo = ft.Icon(
        icon_logo,
        size=size_logo,
        color=COLOR_TEXT
    )
    return ft.Container(
        bgcolor=COLOR_BGLOGO,
        padding=0,
        width=size_logo*2,
        height=size_logo*2,
        border_radius=size_logo,
        alignment=ft.Alignment.CENTER,
        margin=ft.Margin(0, 0, 0, 0),
        content=logo,
    )

