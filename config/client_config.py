import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_TEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    COLOR_SUBTEXT,
    COLOR_BLUE,
    COLOR_RED,
    COLOR_GREY,
    COLOR_GREEN
)

from component.input import build_input, mostrar_snack, alert_message
from config.db_client import create_client, get_clients, update_client, delete_client


def save_client(
    e,
    page: ft.Page,
    dialog: ft.AlertDialog,
    table: ft.DataTable,
    input_nombre: ft.Container,
    input_correo: ft.Container,
    input_telefono: ft.Container
) -> None:

    nombre = input_nombre.content.controls[1].value.strip()
    correo = input_correo.content.controls[1].value.strip()
    telefono = input_telefono.content.controls[1].value.strip()

    success, message = create_client(
        page,
        nombre,
        correo,
        telefono
    )

    if success:

        clientes = get_clients()

        load_table(page, clientes, table)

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

def load_table(page: ft.Page, data: list, table: ft.DataTable) -> None:

        table.rows.clear()

        for c in data:

            table.rows.append(

                ft.DataRow(

                    cells=[

                        ft.DataCell(
                            ft.Text(c["nombre"], 
                            size=FONT_SIZE_BODY,
                            color=COLOR_SUBTEXT),
                        ),

                        ft.DataCell(
                            ft.Text(c["correo"], 
                            size=FONT_SIZE_BODY,
                            color=COLOR_SUBTEXT),
                        ),

                        ft.DataCell(
                            ft.Text(c["telefono_view"],
                            size=FONT_SIZE_BODY,
                            color=COLOR_SUBTEXT),
                        ),

                        ft.DataCell(
                            ft.Text(str(c["total_reservas"]), 
                            size=FONT_SIZE_BODY,
                            color=COLOR_SUBTEXT),
                        ),

                        ft.DataCell(

                            ft.Row(

                                spacing=5,

                                controls=[

                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        icon_color=COLOR_BLUE,
                                        on_click=lambda e, client=c: open_client_dialog(page, table, "Editar Cliente", "Guardar Cambios", client, True)
                                    ),

                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color=COLOR_RED,
                                        on_click=lambda e, client=c: deleting_client_dialog(page, table, client)
                                    )

                                ]

                            )

                        )

                    ]

                )

            )

        page.update()

def open_client_dialog(page: ft.Page, table: ft.DataTable, tittle: str,btn_name: str, client: dict = None, is_edit: bool = False) -> None:

    # Inputs
    input_nombre = build_input(
        label="Nombre completo",
        hint="Jhon David Torres Velasco",
        prefix_icon=ft.Icons.PERSON_OUTLINE
    )

    input_correo = build_input(
        label="Correo electrónico",
        hint="Jhontorr@gmail.com",
        prefix_icon=ft.Icons.MAIL_OUTLINE
    )

    input_telefono = build_input(
        label="Teléfono (opcional)",
        hint="+57 3203256890",
        prefix_icon=ft.Icons.PHONE_OUTLINED
    )
    
    if client:

        input_nombre.content.controls[1].value = client["nombre"]

        input_correo.content.controls[1].value = client["correo"]

        input_telefono.content.controls[1].value = client["telefono"]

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
                    
                    input_nombre,
                    input_correo,
                    input_telefono,
                    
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
                    save_edit_client(
                        e,
                        page,
                        dialog,
                        table,
                        client,
                        input_nombre,
                        input_correo,
                        input_telefono
                    )

                    if is_edit

                    else

                    save_client(
                        e,
                        page,
                        dialog,
                        table,
                        input_nombre,
                        input_correo,
                        input_telefono
                    )
            
            )

        ]

    )
    
   
    
    page.overlay.append(dialog)

    # Abrir dialog
    dialog.open = True
    page.update()
    
def save_edit_client(
    e,
    page,
    dialog,
    table,
    client,
    input_nombre,
    input_correo,
    input_telefono
):

    nombre = input_nombre.content.controls[1].value.strip()
    correo = input_correo.content.controls[1].value.strip()
    telefono = input_telefono.content.controls[1].value.strip()

    success, message = update_client(
        client["id_cliente"],
        nombre,
        correo,
        telefono
    )

    mostrar_snack(
        page,
        message,
        ft.Colors.GREEN if success else ft.Colors.RED
    )

    if success:

        clientes = get_clients()

        load_table(page, clientes, table)

        dialog.open = False

    page.update()
    
def remove_client(
    page,
    dialog,
    table,
    id_cliente
):

    success, message = delete_client(id_cliente)

    mostrar_snack(
        page,
        message,
        COLOR_GREEN if success else COLOR_RED
    )

    if success:

        clientes = get_clients()

        load_table(
            page,
            clientes,
            table
        )
        
        dialog.open = False

    page.update()
    
def deleting_client_dialog(page: ft.Page, table: ft.DataTable, client: dict) -> None:

    # Cerrar
    def close_dialog(ev):

        dialog.open = False
        page.update()

    # Dialog
    dialog = ft.AlertDialog(

        modal=True,
        
        bgcolor="white",
        
        content_padding=ft.Padding.symmetric(horizontal=0, vertical=20),
              
        title=ft.Text("Eliminar Cliente", color=COLOR_SUBTEXT, size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD),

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
                    
                    alert_message("¿Esta seguro que desea eliminar este cliente?", COLOR_RED),
                    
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
                on_click=lambda e: remove_client(page,dialog,table,client["id_cliente"])
            
            )

        ]

    )
    
   
    
    page.overlay.append(dialog)

    # Abrir dialog
    dialog.open = True
    page.update()