import flet as ft

from config.theme import (
    COLOR_PRIMARY,
    COLOR_TEXT,
    COLOR_WP,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD,
    COLOR_SUBTEXT,
    COLOR_BLUE,
    COLOR_RED,
    COLOR_GREY,
    COLOR_GREEN
)

from component.input import build_input, mostrar_snack, alert_message, session_card
from config.db_admin import get_admin, create_admin, update_admin, delete_admin, get_sessions

def save_admin(
    e,
    page: ft.Page,
    dialog: ft.AlertDialog,
    table: ft.DataTable,
    input_usuario: ft.Container,
    input_nombre: ft.Container,
    input_correo: ft.Container,
    input_contraseña: ft.Container,
    input_confirmar_contraseña: ft.Container,
) -> None:

    usuario = input_usuario.content.controls[1].value.strip()
    nombre = input_nombre.content.controls[1].value.strip()
    correo = input_correo.content.controls[1].value.strip()
    contraseña = input_contraseña.content.controls[1].value.strip()
    confirmar_contraseña = input_confirmar_contraseña.content.controls[1].value.strip()

    success, message = create_admin(
        page,
        usuario,
        nombre,
        correo,
        contraseña,
        confirmar_contraseña
    )

    if success:

        admins = get_admin()

        load_table(page, admins, table)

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

def save_edit_admin(
    e,
    page,
    dialog,
    table,
    admin,
    input_usuario: ft.Container,
    input_nombre: ft.Container,
    input_correo: ft.Container,
):

    usuario = input_usuario.content.controls[1].value.strip()
    nombre = input_nombre.content.controls[1].value.strip()
    correo = input_correo.content.controls[1].value.strip()

    success, message = update_admin(
        admin["id_administrador"],
        usuario,
        nombre,
        correo,

    )

    mostrar_snack(
        page,
        message,
        ft.Colors.GREEN if success else ft.Colors.RED
    )

    if success:

        admins = get_admin()

        load_table(page, admins, table)

        dialog.open = False

    page.update()
    
def remove_client(
    page,
    dialog,
    table,
    id_administrador
):

    success, message = delete_admin(id_administrador)

    mostrar_snack(
        page,
        message,
        COLOR_GREEN if success else COLOR_RED
    )

    if success:

        admins = get_admin()

        load_table(
            page,
            admins,
            table
        )
        
        dialog.open = False

    page.update()
    
    
def deleting_admin_dialog(page: ft.Page, table: ft.DataTable, admin: dict) -> None:

    # Cerrar
    def close_dialog(ev):

        dialog.open = False
        page.update()

    # Dialog
    dialog = ft.AlertDialog(

        modal=True,
        
        bgcolor="white",
        
        content_padding=ft.Padding.symmetric(horizontal=0, vertical=20),
              
        title=ft.Text("Eliminar Administrador", color=COLOR_SUBTEXT, size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD),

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
                    
                    alert_message("¿Esta seguro que desea eliminar este administrador?", COLOR_RED),
                    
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
                on_click=lambda e: remove_client(page,dialog,table,admin["id_administrador"])
            
            )

        ]

    )
    
   
    
    page.overlay.append(dialog)

    # Abrir dialog
    dialog.open = True
    page.update()

def open_admin_dialog(page: ft.Page, table: ft.DataTable, tittle: str,btn_name: str, admin: dict = None, is_edit: bool = False) -> None:

    # Inputs
    input_usuario = build_input(
        label="Usuario",
        hint="jtorres",
        prefix_icon=ft.Icons.ACCOUNT_CIRCLE
    )
    
    input_nombre = build_input(
        label="Nombre Completo",
        hint="Jhon David Torres Velasco",
        prefix_icon=ft.Icons.PERSON_OUTLINE
    )

    input_correo = build_input(
        label="Correo electrónico",
        hint="Jhontorr@gmail.com",
        prefix_icon=ft.Icons.MAIL_OUTLINE
    )

    input_contraseña = build_input(
        label="Contraseña",
        hint="••••••••",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True
    )
    
    input_confirmar_contraseña = build_input(
        label="Confirmar Contraseña",
        hint="••••••••",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True
    )
    
    if admin:
        
        input_usuario.content.controls[1].value = admin["usuario"]

        input_nombre.content.controls[1].value = admin["nombre"]

        input_correo.content.controls[1].value = admin["correo"]

        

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
                    
                    input_usuario,
                    input_nombre,
                    input_correo,
                    
                    *(
                        []
                        if is_edit
                        else [
                            input_contraseña,
                            input_confirmar_contraseña,
                        ]
                    ),
                    
                    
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
                    save_edit_admin(
                        e,
                        page,
                        dialog,
                        table,
                        admin,
                        input_usuario,
                        input_nombre,
                        input_correo,
                    )

                    if is_edit

                    else

                    save_admin(
                        e,
                        page,
                        dialog,
                        table,
                        input_usuario,
                        input_nombre,
                        input_correo,
                        input_contraseña,
                        input_confirmar_contraseña
                    )
            
            )

        ]

    )
    
   
    
    page.overlay.append(dialog)

    # Abrir dialog
    dialog.open = True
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
                            ft.Container(
                                padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                                border_radius=RADIUS_CARD,
                                bgcolor=(
                                    ft.Colors.with_opacity(0.1, COLOR_GREEN)
                                                if c["estado"] == "En línea" else
                                                ft.Colors.with_opacity(0.1, COLOR_RED)
                                                
                                                ),
                                            content=ft.Text(c["estado"], size=FONT_SIZE_BODY, weight=ft.FontWeight.BOLD,
                                                            color=(
                                                                COLOR_GREEN if c["estado"] == "En línea" else
                                                                COLOR_RED 
                                                                )
                                                            )
                                        )
                        ),

                        ft.DataCell(

                            ft.Row(

                                spacing=5,

                                controls=[

                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        icon_color=COLOR_BLUE,
                                        on_click=lambda e, admin=c: open_admin_dialog(page, table, "Editar Administrador", "Guardar Cambios", admin, True)
                                        
                                    ),

                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color=COLOR_RED,
                                        on_click=lambda e, admin=c: deleting_admin_dialog(page, table, admin)
                                    )

                                ]

                            )

                        )

                    ]

                )

            )

        page.update()

def data_card(title: str, value: str, icon: ft.Icons, color_icon: str) -> ft.Container:
    return ft.Container(
        expand=True,   
    
        padding=20,
        bgcolor=COLOR_WP,
        border_radius=RADIUS_CARD,
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Row(
                    controls=[
                       ft.Container(
                            width=60,
                            height=60,
                            border_radius=10,
                            bgcolor=ft.Colors.with_opacity(0.2, color_icon),
                            content=ft.Icon(icon, size=30, color= color_icon)
                        ),
                       
                        ft.Column(
                            spacing=10,
                            controls=[
                                ft.Text(title, size=FONT_SIZE_BODY, color=COLOR_SUBTEXT),
                                ft.Text(value, size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT) 
                            ]
                        ) 
                    ]
                )
                
            ]
        )
    )
    
def build_tab(
    text,
    icon,
    index,
    selected_tab,
    change_tab
):

    active = selected_tab == index

    return ft.Container(
        expand=True,
        height=55,

        border=ft.Border.only(
            bottom=ft.BorderSide(
                3,
                "orange" if active else "transparent"
            )
        ),

        alignment=ft.Alignment.CENTER,

        on_click=lambda e, i=index: change_tab(i),

        content=ft.Row(
            [
                ft.Icon(
                    icon,
                    color="orange" if active else "#8a8a8a",
                    size=20
                ),

                ft.Text(
                    text,
                    color="orange" if active else "#8a8a8a",
                    weight=ft.FontWeight.W_600,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        ),
    )


def build_tabs(
    selected_tab,
    change_tab
):

    return ft.Row(
        spacing=0,

        controls=[

            build_tab(
                "Administradores",
                ft.Icons.PERSON_OUTLINE,
                0,
                selected_tab,
                change_tab
            ),

            build_tab(
                "Historial de Sesiones",
                ft.Icons.ACCESS_TIME,
                1,
                selected_tab,
                change_tab
            ),
        ]
    )


def build_content(page, selected_tab, table):

    if selected_tab == 0:
        
        admins=get_admin()
        

        # CARGAR TODOS AL INICIO
        load_table(page,admins, table)
        
        def search_client(e):

            texto = e.control.value.lower()

            filtrados = [

                c for c in admins

                if (
                    texto in c["nombre"].lower()
                    or texto in c["correo"].lower()
                )

            ]

            load_table(page, filtrados, table)
        
        
        scearch_data = ft.Container(
            bgcolor=COLOR_WP,
            padding=20,
            border_radius=RADIUS_CARD,

            content=ft.SearchBar(
                width=float("inf"),
                bar_hint_text="Buscar por nombre o email...",
                bar_leading=ft.Icon(ft.Icons.SEARCH),
                bar_bgcolor="white",
                bar_overlay_color=COLOR_PRIMARY,
                on_change=search_client
            )
        )
        
        client_table = ft.Container(

            expand=True,
            

            content=ft.Column(

                horizontal_alignment=ft.CrossAxisAlignment.START,

                controls=[

                    ft.Text("Administradores", size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD, color=COLOR_SUBTEXT),

                    ft.Container(
                        
                        width=float("inf"),
                        bgcolor=COLOR_WP,

                        border_radius=RADIUS_CARD,

                        padding=10,

                        content=table
                    )
                ]
            )
        )

        return ft.Column(

            spacing=20,

            controls=[

                ft.Container(
                    expand=True,
                    padding=10,

                    content=ft.Column(
                        spacing=10,
                        
                        controls=[
                            scearch_data,
                            client_table
                        ]
                    )
                )
            ]
        )

    elif selected_tab == 1:
        
        sesiones = get_sessions()

        cards = []

        for s in sesiones:

            cards.append(

                session_card(

                    nombre=s["nombre"],
                    admin_id=s["admin_id"],
                    inicio_sesion=s["inicio_sesion"],
                    cierre_sesion=s["cierre_sesion"],
                    duracion=s["duracion"],
                    direccion_ip=s["direccion_ip"],
                    estado=s["estado"]

                )

            )
        

        return ft.Column(

            spacing=20,

            controls=[

                ft.Container(
                    bgcolor="white",
                    border_radius=15,
                    padding=20,

                    content=ft.Column(
                        spacing=10,
                        
                        controls=(cards)
                    )
                )
            ]
        )
