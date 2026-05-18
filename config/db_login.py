import flet as ft
import os
import socket
from dotenv import load_dotenv
from datetime import datetime
from supabase import create_client



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def send_recovery(e, page, container_input, route, message, table_name, column_name):
    from router import navigate_to

    valor = container_input.content.controls[1].value.strip()

    try:

        # Buscar valor en la tabla y columna indicadas
        response = (
            supabase.table(table_name)
            .select("*")
            .eq(column_name, valor)
            .execute()
        )

        # Si existe
        if response.data:

            # Guardar valor temporalmente
            page.recovery_value = valor
            

            # Navegar
            navigate_to(page, route)

        else:

            # Mensaje error
            message.value = (
                f"El gmail no existe en {table_name}"
            )

            message.color = ft.Colors.RED

            page.update()

    except Exception as ex:

        message.value = f"Error: {ex}"
        message.color = ft.Colors.RED

        page.update()
        
def update_password(
    e,
    page,
    container_new_password,
    container_repeat_password,
    route,
    message,
    table_name,
    email_column,
    password_column
):
    
    from router import navigate_to

    nueva_password = (
        container_new_password
        .content
        .controls[1]
        .value
        .strip()
    )

    repetir_password = (
        container_repeat_password
        .content
        .controls[1]
        .value
        .strip()
    )

    # Verificar contraseñas
    if nueva_password != repetir_password:

        message.value = "Las contraseñas no coinciden"
        message.color = ft.Colors.RED

        page.update()

        return

    try:

        # Obtener correo guardado
        correo = page.recovery_value

        # Actualizar contraseña
        response = (
            supabase.table(table_name)
            .update(
                {
                    password_column: nueva_password
                }
            )
            .eq(email_column, correo)
            .execute()
        )

        if response.data:

            # Limpiar valor de recuperación
            page.recovery_value = None

            # Navegar
            navigate_to(page, route)

        else:

            message.value = "No se pudo actualizar la contraseña"
            message.color = ft.Colors.RED

        page.update()

    except Exception as ex:

        message.value = f"Error: {ex}"
        message.color = ft.Colors.RED

        page.update()
        
def login_admin(
    e,
    page,
    data_email,
    data_password,
    message
):

    from router import navigate_to

    email = data_email.content.controls[1].value.strip()
    password = data_password.content.controls[1].value.strip()

    try:

        response = (
            supabase.table("administrador")
            .select("*")
            .eq("correo", email)
            .eq("contraseña", password)
            .execute()
        )

        if response.data:

            admin = response.data[0]

            # Guardar datos del usuario
            page.user_email = admin["correo"]
            page.user_name = admin["nombre"]
            page.user_id = admin["id_administrador"]

            # Obtener IP
            hostname = socket.gethostname()
            ip = socket.gethostbyname(hostname)

            # Crear sesión
            sesion = (
                supabase.table("sesion")
                .insert(
                    {
                        "id_administrador": admin["id_administrador"],
                        "direccion_ip": ip,
                        "fecha_inicio": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "fecha_fin": None
                    }
                )
                .execute()
            )

            # Guardar id sesión actual
            page.session_id = sesion.data[0]["id_sesion"]

            navigate_to(page, "/dashboard")

        else:

            data_password.content.controls[1].value = ""

            message.value = "Correo o contraseña incorrectos"
            message.color = ft.Colors.RED

            page.update()

    except Exception as ex:

        message.value = f"Error: {ex}"
        message.color = ft.Colors.RED
        print(ex)

        page.update()
        
def cerrar_sesion(page):

    from router import navigate_to
    from datetime import datetime

    try:

        if hasattr(page, "session_id"):

            (
                supabase.table("sesion")
                .update(
                    {
                        "fecha_fin": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                )
                .eq("id_sesion", page.session_id)
                .execute()
            )
            
            page.session_id = None

    except Exception as ex:

        print(ex)

    navigate_to(page, "/")