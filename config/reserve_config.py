import flet as ft
from datetime import datetime
from config.theme import (
    COLOR_PRIMARY,
    COLOR_TEXT,
    FONT_SIZE_BODY,
    FONT_SIZE_TITLE,
    RADIUS_CARD,
    COLOR_SUBTEXT,
    COLOR_BLUE,
    COLOR_RED,
    COLOR_GREY,
    COLOR_GREEN
)

from component.menu import build_dropdown, build_date_picker
from component.input import build_input, mostrar_snack, alert_message
from config.db_reserve import get_data_reserva, get_horarios_disponibles, get_reservas, create_reserve,actualizar_reservas_completadas,update_reserve, delete_reserve

def save_edit_reserve(
    e,
    page,
    dialog,
    table,
    reserve,
    input_cliente_mesa,
    input_fecha,
    input_personas,
    input_hora_inicio,
    input_hora_final,
    input_comentario
):

    cliente = input_cliente_mesa.content.controls[0].content.controls[1].value
    mesa = input_cliente_mesa.content.controls[1].content.controls[1].value
    fecha=input_fecha.value
    personas= input_personas.content.controls[1].content.controls[1].value
    hora_inicio = input_hora_inicio.content.controls[1].value
    hora_final = input_hora_final.content.controls[1].value
    comentario = input_comentario.content.content.controls[1].value.strip()
    
    success, message = update_reserve(
        page,
        reserve["id_reserva"],
        cliente,
        mesa,
        fecha,
        personas,
        hora_inicio,
        hora_final,
        comentario
    )

    mostrar_snack(
        page,
        message,
        ft.Colors.GREEN if success else ft.Colors.RED
    )

    if success:

        reservas = get_reservas()

        load_table(page, reservas, table)

        dialog.open = False

    page.update()
    


def save_reserve(
    e,
    page: ft.Page,
    dialog: ft.AlertDialog,
    table: ft.DataTable,
    cliente_mesa: ft.Container,
    fecha_selec: ft.Container,
    personas_selec: ft.Container,
    hora_inicial: ft.Container,
    hora_finalizada: ft.Container,
    comentario_selec: ft.Container
    ) -> None:
    
    cliente = cliente_mesa.content.controls[0].content.controls[1].value
    mesa = cliente_mesa.content.controls[1].content.controls[1].value
    fecha=fecha_selec.value
    personas= personas_selec.content.controls[1].content.controls[1].value
    hora_inicio = hora_inicial.content.controls[1].value
    hora_final = hora_finalizada.content.controls[1].value
    comentario = comentario_selec.content.content.controls[1].value.strip()
    
    success, message = create_reserve(
        page,
        cliente,
        mesa,
        fecha,
        personas,
        hora_inicio,
        hora_final,
        comentario
    )

    if success:

        reservas = get_reservas()

        load_table(page, reservas, table)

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

    

def open_reserve_dialog(
    page: ft.Page,
    table: ft.DataTable,
    tittle: str,
    btn_name: str,
    reserve: dict = None,
    is_edit: bool = False
) -> None:
        
    fecha_seleccionada = None
    mesa_seleccionada = None

    data = get_data_reserva(
        reserve["id_cliente"] if reserve else None
    )

    clientes = data["clientes"]
    mesas = data["mesas"]
    max_capacidad = data["max_capacidad"]
    mesa_capacidad = {
        str(m["id_mesa"]): m["capacidad"]

        for m in mesas
    }
    
    def actualizar_personas(reset=True):

        if not mesa_seleccionada:
            return

        capacidad = mesa_capacidad.get(
            mesa_seleccionada,
            1
        )

        dropdown_personas = input_fecha_personas.content.controls[1].content.controls[1]

        dropdown_personas.options = [

            ft.DropdownOption(str(i))

            for i in range(1, capacidad + 1)
        ]

        if reset:
            dropdown_personas.value = None

    # =========================
    # ACTUALIZAR HORARIOS
    # =========================
    
    def actualizar_horarios():

        if not fecha_seleccionada:
            return

        if not mesa_seleccionada:
            return

        horas_disponibles = get_horarios_disponibles(
            fecha_seleccionada,
            mesa_seleccionada,
            reserve["id_reserva"] if reserve else None
        )

        opciones = [

            ft.DropdownOption(
                key=hora,
                text=hora
            )

            for hora in horas_disponibles
        ]

        dropdown_inicio = dropdown_hora_inicio.content.controls[1]

        dropdown_final = dropdown_hora_final.content.controls[1]

        dropdown_inicio.options = opciones
        dropdown_final.options = opciones

    # =========================
    # EVENTOS
    # =========================
    def cambio_mesa(e):

        nonlocal mesa_seleccionada

        mesa_seleccionada = e.control.value

        actualizar_personas()

        actualizar_horarios()

    def cambio_fecha(e):

        nonlocal fecha_seleccionada

        fecha_seleccionada = date_picker.value.strftime("%Y-%m-%d")

        actualizar_horarios()

    def cambio_hora_inicio(e):

        hora_inicio = e.control.value

        if not hora_inicio:
            return

        dropdown_final = dropdown_hora_final.content.controls[1]

        horas_validas = []

        for option in dropdown_hora_inicio.content.controls[1].options:

            if option.key > hora_inicio:

                horas_validas.append(

                    ft.DropdownOption(
                        key=option.key,
                        text=option.text
                    )
                )

        dropdown_final.options = horas_validas

        dropdown_final.value = None

        dropdown_final.update()

    # =========================
    # INPUT CLIENTE + MESA
    # =========================
    input_cliente_mesa = ft.Container(

        padding=ft.Padding.symmetric(horizontal=20, vertical=0),

        content=ft.Row(

            spacing=10,

            controls=[

                build_dropdown(
                    page,
                    label="Cliente",
                    hint="Seleccionar Cliente",

                    options=[
                        ft.DropdownOption(
                            key=str(c["id_cliente"]),
                            text=c["nombre"]
                        )
                        for c in clientes
                    ]
                ),

                build_dropdown(
                    page,
                    label="Mesa",
                    hint="Seleccionar Mesa",

                    options=[
                        ft.DropdownOption(
                            key=str(m["id_mesa"]),
                            text=f'Mesa {m["id_mesa"]} ({m["capacidad"]} personas)'
                        )
                        for m in mesas
                    ],

                    on_change=cambio_mesa
                )
            ]
        )
    )

    input_fecha, date_picker, texto_fecha = build_date_picker(
        page,
        label="Fecha",
        hint="Seleccionar Fecha...",
        on_change=cambio_fecha
    )

    # =========================
    # INPUT FECHA + PERSONAS
    # =========================
    input_fecha_personas = ft.Container(

        padding=ft.Padding.symmetric(horizontal=20, vertical=0),

        content=ft.Row(

            spacing=10,

            controls=[

                input_fecha,

                build_dropdown(
                    page,
                    label="Número De Personas",
                    hint="Seleccionar Cantidad De Personas",

                    options=[]
                )
            ]
        )
    )

    # =========================
    # DROPDOWNS HORARIOS
    # =========================
    dropdown_hora_inicio = build_dropdown(
        page,
        label="Hora Inicial",
        hint="Seleccionar Hora Inicial...",
        options=[],
        on_change=cambio_hora_inicio
    )

    dropdown_hora_final = build_dropdown(
        page,
        label="Hora Final",
        hint="Seleccionar Hora Final...",
        options=[]
    )

    # =========================
    # INPUT HORAS
    # =========================
    input_horai_horaf = ft.Container(

        padding=ft.Padding.symmetric(horizontal=20, vertical=0),

        content=ft.Row(

            spacing=10,

            controls=[
                dropdown_hora_inicio,
                dropdown_hora_final
            ]
        )
    )

    # =========================
    # COMENTARIO
    # =========================
    input_comentario = ft.Container(

        padding=ft.Padding.symmetric(horizontal=20, vertical=0),

        content=build_input(
            label="Comentario (Opcional)",
            hint="Alergias, Preferencias, Ocación Especial...",
            is_expand=True,
            lines=3
        )
    )

    # =========================
    # CERRAR DIALOG
    # =========================
    def close_dialog(ev):

        dialog.open = False
        page.update()

    # =========================
    # DIALOG
    # =========================
    dialog = ft.AlertDialog(

        modal=True,

        bgcolor="white",

        content_padding=ft.Padding.symmetric(
            horizontal=0,
            vertical=20
        ),

        title=ft.Text(
            tittle,
            color=COLOR_SUBTEXT,
            size=FONT_SIZE_TITLE,
            weight=ft.FontWeight.BOLD
        ),

        content=ft.Container(

            width=600,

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

                    input_cliente_mesa,

                    input_fecha_personas,

                    input_horai_horaf,

                    input_comentario,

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
                content=ft.Text(
                    "Cancelar",
                    color=COLOR_GREY
                ),

                on_click=close_dialog
            ),

            ft.ElevatedButton(

                content=ft.Text(
                    btn_name,
                    color=COLOR_TEXT,
                    weight=ft.FontWeight.BOLD,
                    
                ),

                bgcolor=COLOR_PRIMARY,
                on_click=lambda e: save_edit_reserve(e, page, dialog, table, reserve, input_cliente_mesa, date_picker, input_fecha_personas, dropdown_hora_inicio, dropdown_hora_final, input_comentario)
                if is_edit
                
                else
                
                save_reserve(e, page, dialog, table, input_cliente_mesa,date_picker, input_fecha_personas,dropdown_hora_inicio,dropdown_hora_final,input_comentario)
            )
        ]
    )

    page.overlay.append(dialog)
    
    if reserve:
        

        input_cliente_mesa.content.controls[0].content.controls[1].value = str(
            reserve["id_cliente"]
        )
        
        mesa_seleccionada = str(reserve["id_mesa"])
        fecha_seleccionada = reserve["fecha_reserva"]

        actualizar_personas(reset=False)
        actualizar_horarios()

        input_cliente_mesa.content.controls[0].content.controls[1].value = str(
            reserve["id_cliente"]
        )

        input_cliente_mesa.content.controls[1].content.controls[1].value = str(
            reserve["id_mesa"]
        )

        date_picker.value = datetime.strptime(
            reserve["fecha_reserva"],
            "%Y-%m-%d"
        )
        
        texto_fecha.value = datetime.strptime(
            reserve["fecha_reserva"],
            "%Y-%m-%d"
        ).strftime("%d/%m/%Y")

        input_fecha_personas.content.controls[1].content.controls[1].value = str(
            reserve["numero_persona"]
        )

        dropdown_hora_inicio.content.controls[1].value = reserve["hora_inicio"][:5]

        dropdown_hora_final.content.controls[1].value = reserve["hora_fin"][:5]

        input_comentario.content.content.controls[1].value = (
            reserve["comentario"] or ""
        )

    dialog.open = True
    
    page.update()
    
    
def remove_reserve(
    page,
    dialog,
    table,
    id_reserva
):

    success, message = delete_reserve(id_reserva)

    mostrar_snack(
        page,
        message,
        COLOR_GREEN if success else COLOR_RED
    )

    if success:

        reserve = get_reservas()

        load_table(
            page,
            reserve,
            table
        )
        
        dialog.open = False

    page.update()
    
def deleting_reserve_dialog(page: ft.Page, table: ft.DataTable, reserve: dict) -> None:

    # Cerrar
    def close_dialog(ev):

        dialog.open = False
        page.update()

    # Dialog
    dialog = ft.AlertDialog(

        modal=True,
        
        bgcolor="white",
        
        content_padding=ft.Padding.symmetric(horizontal=0, vertical=20),
              
        title=ft.Text("Cancelar Reserva", color=COLOR_SUBTEXT, size=FONT_SIZE_TITLE, weight=ft.FontWeight.BOLD),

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
                    
                    alert_message("¿Esta seguro que desea cancelar esta reserva?", COLOR_RED),
                    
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
                on_click=lambda e: remove_reserve(page,dialog,table,reserve["id_reserva"])
            
            )

        ]

    )
    
   
    
    page.overlay.append(dialog)

    # Abrir dialog
    dialog.open = True
    page.update()


def load_table(page: ft.Page, data: list = None, table: ft.DataTable = None) -> None:
    
        actualizar_reservas_completadas()


        if data is None:
            data = get_reservas()

        table.rows.clear()

        for c in data:

            table.rows.append(

                ft.DataRow(

                    cells=[

                        ft.DataCell(
                            ft.Column(
                                spacing=5,
                                
                                controls=[
                                    ft.Text(c["nombre"], 
                                    size=FONT_SIZE_BODY,
                                    color=COLOR_SUBTEXT),
                                    ft.Text(c["comentario"],
                                    size=10,
                                    color=COLOR_SUBTEXT)
                                ]
                                
                            )
                            
                
                        ),

                        ft.DataCell(
                            
                            ft.Column(
                                spacing=5,
                                
                                controls=[
                                    ft.Text(c["fecha_reserva"], 
                                    size=FONT_SIZE_BODY,
                                    color=COLOR_SUBTEXT),
                                    ft.Text(c["hora_inicio"][:5],
                                    size=FONT_SIZE_BODY,
                                    color=COLOR_SUBTEXT)
                                ]
                                
                            )
                        ),
                        
                        ft.DataCell(
                            ft.Text(f"Mesa {c["id_mesa"]}",
                            size=FONT_SIZE_BODY,
                            color=COLOR_SUBTEXT),
                        ),


                        ft.DataCell(
                            ft.Text(str(c["numero_persona"]),
                            size=FONT_SIZE_BODY,
                            color=COLOR_SUBTEXT),
                        ),

                        ft.DataCell(

                            ft.Container(

                                content=ft.Container(

                                    padding=ft.Padding.symmetric(
                                        horizontal=10,
                                        vertical=5
                                    ),

                                    border_radius=RADIUS_CARD,

                                    bgcolor=(

                                        ft.Colors.with_opacity(0.1, COLOR_GREEN)
                                        if c["estado_reserva"] == "confirmada" else

                                        ft.Colors.with_opacity(0.1, COLOR_RED)
                                        if c["estado_reserva"] == "cancelada" else

                                        ft.Colors.with_opacity(0.1, COLOR_GREY)

                                    ),

                                    content=ft.Text(

                                        c["estado_reserva"],

                                        size=FONT_SIZE_BODY,
                                        weight=ft.FontWeight.BOLD,

                                        color=(

                                            COLOR_GREEN
                                            if c["estado_reserva"] == "confirmada" else

                                            COLOR_RED
                                            if c["estado_reserva"] == "cancelada" else

                                            COLOR_GREY
                                        )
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
                                        on_click=lambda e, reserve=c: open_reserve_dialog(
                                            page,
                                            table,
                                            "Editar Reserva",
                                            "Guardar Cambios",
                                            reserve,
                                            True
                                        )

                                    )

                                    if c["estado_reserva"] == "confirmada"

                                    else ft.Container(),

                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color=COLOR_RED,
                                        on_click=lambda e, reserve=c: deleting_reserve_dialog(
                                            page,
                                            table,
                                            reserve
                                        )

                                    )

                                    if c["estado_reserva"] == "confirmada"

                                    else ft.Container()

                                ]

                            )

                        )

                    ]

                )

            )

        page.update()