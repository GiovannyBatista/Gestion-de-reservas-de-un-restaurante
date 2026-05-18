import flet as ft
import os
from config.theme import COLOR_BG
from router import setup_router
from config.db_login import cerrar_sesion


def main(page: ft.Page):

    page.title = "Reserva de restaurante"
    page.padding = 0
    page.spacing = 0
    page.bgcolor = COLOR_BG
    print("hola")

    def on_disconnect(e):

        print("Ventana cerrada")

        cerrar_sesion(page)

    # Detecta cuando el usuario cierra la app
    page.on_disconnect = on_disconnect

    setup_router(page)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    ft.run(main, host="0.0.0.0", port=port)