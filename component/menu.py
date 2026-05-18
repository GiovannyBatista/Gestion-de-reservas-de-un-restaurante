import flet as ft
from datetime import datetime
from config.theme import FONT_SIZE_BODY, COLOR_SUBTEXT, COLOR_GREY



def build_dropdown(
    page: ft.Page,
    hint: str,
    label: str,
    options=None,
    on_change=None
) -> ft.Container:

    if options is None:
        options = []

    def cambio(e):

        dropdown.color = "black"

        if on_change:
            on_change(e)

        page.update()

    dropdown = ft.Dropdown(
        expand=True,
        hint_text=hint,
        color="grey",
        border_color="grey",
        options=options,
        on_select=cambio
    )

    return ft.Container(
        expand=True,
        content=ft.Column(
            spacing=5,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Text(
                    label,
                    size=FONT_SIZE_BODY,
                    color=COLOR_SUBTEXT,
                    weight=ft.FontWeight.W_500
                ),
                dropdown
            ]
        )
    )
    
def build_date_picker(page: ft.Page, hint: str, label: str, on_change) -> ft.Container:

    texto_boton =ft.Text(hint, size=FONT_SIZE_BODY)

    def fecha_seleccionada(e):
        if e.control.value:
            texto_boton.value = e.control.value.strftime("%d/%m/%Y")
            texto_boton.color="black"
            
            if on_change:

                on_change(e)
            
            page.update()

    date_picker = ft.DatePicker(
        first_date=datetime.today(),
        on_change=fecha_seleccionada
    )

    page.overlay.append(date_picker)

    def abrir_fecha(e):
        date_picker.open = True
        page.update()

    boton_fecha = ft.ElevatedButton(
        height=50,
        width=float("inf"),
        bgcolor="white",
        color="grey",
            
        style=ft.ButtonStyle(
            alignment=ft.Alignment.CENTER_LEFT,
                
            padding=ft.Padding(
                left=16,
                top=0,
                right=0,
                bottom=0
            ),
            
            side={
                ft.ControlState.DEFAULT: ft.BorderSide(
                    1,
                    "grey"
                )
            },
                
                shape=ft.RoundedRectangleBorder(radius=5)
            ),

        content=texto_boton,

        on_click=abrir_fecha
        )

    container = ft.Container(
        expand=True,
        content=ft.Column(
            spacing=5,

            horizontal_alignment=ft.CrossAxisAlignment.START,

            controls=[

                ft.Text(
                    label,
                    size=FONT_SIZE_BODY,
                    color=COLOR_SUBTEXT,
                    weight=ft.FontWeight.W_500
                ),

                boton_fecha
            ]
        )
    )

    return container, date_picker, texto_boton
    
    
