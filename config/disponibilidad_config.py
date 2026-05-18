import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_WP,
    COLOR_TEXT,
    COLOR_SUBTEXT,
    COLOR_GREY,
    COLOR_GREEN,
    COLOR_RED,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD
)

from config.db_disponibilidad import get_mesas, create_mesa, update_mesa, delete_mesa
from component.input import build_input, mostrar_snack, alert_message

def save_mesa(
    e,
    page: ft.Page,
    dialog: ft.AlertDialog,
    cards_grid: ft.GridView,
    input_capacidad: ft.Container,
    input_ubicacion: ft.Container
) -> None:

    capacidad = input_capacidad.content.controls[1].value.strip()
    ubicacion = input_ubicacion.content.controls[1].value.strip()

    success, message = create_mesa(
        page,
        capacidad,
        ubicacion
    )

    if success:


        load_cards(page, cards_grid)

        dialog.open = False

        mostrar_snack(
            page,
            message,
            COLOR_GREEN
        )

    else:

        mostrar_snack(
            page,
            message,
            COLOR_RED
        )

    page.update()
    
def save_edit_mesa(
    e,
    page,
    dialog,
    cards_grid,
    mesa,
    input_capacidad,
    input_ubicacion
):

    capacidad = input_capacidad.content.controls[1].value.strip()
    ubicacion = input_ubicacion.content.controls[1].value.strip()

    success, message = update_mesa(
        mesa["id_mesa"],
        capacidad,
        ubicacion
    )

    mostrar_snack(
        page,
        message,
        ft.Colors.GREEN if success else ft.Colors.RED
    )

    if success:


        load_cards(page, cards_grid)

        dialog.open = False

    page.update()

def mesa_card(page, cards_grid, mesa_num: int, ubicacion: str, capacidad: int):

    mesa_text=ft.Text(value=f"Mesa {mesa_num}", color=COLOR_SUBTEXT,size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD)
    ubicacion_text=ft.Text(value=ubicacion, color=COLOR_SUBTEXT, size=FONT_SIZE_BODY)
    capacidad_text=ft.Text(value=f"{capacidad} personas", color=COLOR_SUBTEXT, size=FONT_SIZE_BODY, weight=ft.FontWeight.BOLD)

    btn_edit = ft.ElevatedButton(
        content="Modificar",
        bgcolor=ft.Colors.BLUE,
        color=ft.Colors.WHITE,
        on_click=lambda e: open_client_dialog(
            page=page,
            tittle="Editar Mesa",
            btn_name="Guardar cambios",
            cards_grid=cards_grid,
            mesa={
                "id_mesa": mesa_num,
                "capacidad": capacidad,
                "ubicacion": ubicacion
            },
            is_edit=True
        )
    )

    btn_delete = ft.ElevatedButton(
        content="Eliminar",
        bgcolor=ft.Colors.RED,
        color=ft.Colors.WHITE,
        on_click=lambda e: deleting_client_dialog(
            page=page,
            cards_grid=cards_grid,
            mesa={
                "id_mesa": mesa_num
            }
        )
        
    )


    return ft.Container(
        
        padding=20,
        border_radius=20,
        bgcolor=COLOR_WP,
        shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK12),
        content=ft.Column(
            spacing=10,
            controls=[

                mesa_text,

                ft.Row(
                    spacing=5,
                    controls=[
                    ft.Icon(ft.Icons.LOCATION_ON_OUTLINED, color=COLOR_SUBTEXT),
                    ubicacion_text
                ]),

                ft.Row(
                    spacing=15,
                    controls=[
                    ft.Text("Capacidad:", color=COLOR_SUBTEXT, size=FONT_SIZE_BODY),
                    capacidad_text
                ]),

                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        btn_edit,
                        btn_delete
                    ]
                )
            ]
        )
    )

def open_client_dialog(page: ft.Page, tittle: str, btn_name: str, cards_grid: ft.GridView, mesa: dict = None, is_edit: bool = False) -> None:

    # Inputs
    input_capacidad = build_input(
        label="Capacidad",
        hint="9",
        prefix_icon=ft.Icons.LOCATION_ON_OUTLINED
    )

    input_ubicacion = build_input(
        label="Ubicacion",
        hint="Salon principal",
        prefix_icon=ft.Icons.GROUP_OUTLINED
    )


    
    if mesa:

        input_capacidad.content.controls[1].value = mesa["capacidad"]

        input_ubicacion.content.controls[1].value = mesa["ubicacion"]


    # Cerrar
    def close_dialog(ev):

        dialog.open = False
        page.update()

    # Dialog
    dialog = ft.AlertDialog(

        modal=True,
        
        bgcolor="white",
        
        content_padding=ft.Padding.symmetric(horizontal=0, vertical=20),
              
        title=ft.Text(tittle, color=COLOR_SUBTEXT, size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD),

        content=ft.Container(
            
            width=400,

            content=ft.Column(
                
                spacing=20,
                
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,


                tight=True,

                controls=[
                    ft.Divider(
                        height=1,
                        thickness=1,
                        color="black"
                    ),
                    
                    input_capacidad,
                    input_ubicacion,
                    
                    ft.Divider(
                        height=1,
                        thickness=1,
                        color="black"
                    )
                ]

            )

        ),

        actions=[

            ft.TextButton(
                content=ft.Text("Cancelar", color=COLOR_GREY),
                on_click=close_dialog
            ),

            ft.ElevatedButton(
                content=ft.Text(btn_name,color=COLOR_TEXT, weight=ft.FontWeight.BOLD),
                bgcolor=COLOR_PRIMARY,
                on_click=lambda e: 
                    save_edit_mesa(
                        e,
                        page,
                        dialog,
                        cards_grid,
                        mesa,
                        input_capacidad,
                        input_ubicacion
                    )

                    if is_edit

                    else

                    save_mesa(
                        e,
                        page,
                        dialog,
                        cards_grid,
                        input_capacidad,
                        input_ubicacion
                    )
            
            )

        ]

    )
    
   
    
    page.overlay.append(dialog)

    # Abrir dialog
    dialog.open = True
    page.update()
    
def build_add_button(page, cards_grid):
        return ft.Container(
            border_radius=20,
            bgcolor=COLOR_WP,
            alignment=ft.Alignment.CENTER,
            border=ft.Border.all(width=2, color=COLOR_PRIMARY),
            content=ft.IconButton(
                icon=ft.Icons.ADD,
                icon_size=60,
                icon_color=COLOR_PRIMARY,
                on_click=lambda e: open_client_dialog(
                    page,
                    tittle="Crear Nueva Mesa",
                    btn_name="Crear mesa",
                    cards_grid=cards_grid
                )
            )
        )

def load_cards(page: ft.Page, cards_grid: ft.GridView):

    mesas = get_mesas()

    cards_grid.controls = [

        *[
            mesa_card(
                page=page,
                cards_grid=cards_grid,
                mesa_num=mesa["id_mesa"],
                ubicacion=mesa["ubicacion"],
                capacidad=mesa["capacidad"]
            )
            for mesa in mesas
        ],

        build_add_button(page, cards_grid)
    ]

    page.update()
    
def remove_mesa(
    page,
    cards_grid,
    dialog,
    id_mesa
):

    success, message = delete_mesa(id_mesa)

    mostrar_snack(
        page,
        message,
        COLOR_GREEN if success else COLOR_RED
    )

    if success:

        load_cards(page,cards_grid)
        
        dialog.open = False

    page.update()
    
def deleting_client_dialog(page: ft.Page, cards_grid: ft.GridView, mesa: dict) -> None:

    # Cerrar
    def close_dialog(ev):

        dialog.open = False
        page.update()

    # Dialog
    dialog = ft.AlertDialog(

        modal=True,
        
        bgcolor="white",
        
        content_padding=ft.Padding.symmetric(horizontal=0, vertical=20),
              
        title=ft.Text("Eliminar Mesa", color=COLOR_SUBTEXT, size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD),

        content=ft.Container(
            
            width=400,

            content=ft.Column(
                
                spacing=20,
                
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,


                tight=True,

                controls=[
                    ft.Divider(
                        height=1,
                        thickness=1,
                        color="black"
                    ),
                    
                    alert_message("¿Esta seguro que desea eliminar esta mesa?", COLOR_RED),
                    
                    ft.Divider(
                        height=1,
                        thickness=1,
                        color="black"
                    )
                ]

            )

        ),

        actions=[

            ft.TextButton(
                content=ft.Text("Cancelar", color=COLOR_GREY),
                on_click=close_dialog
            ),

            ft.ElevatedButton(
                content=ft.Text("Si",color=COLOR_TEXT, weight=ft.FontWeight.BOLD),
                bgcolor=COLOR_PRIMARY,
                on_click=lambda e: remove_mesa(page,cards_grid,dialog, mesa["id_mesa"])
            
            )

        ]

    )
    
   
    
    page.overlay.append(dialog)

    # Abrir dialog
    dialog.open = True
    page.update()