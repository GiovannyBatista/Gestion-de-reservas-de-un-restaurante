import flet as ft
import os
import re
from datetime import date, datetime
from dotenv import load_dotenv
from supabase import create_client



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_sessions():

    try:

        response = (

            supabase
            .table("sesion")
            .select("""
                id_sesion,
                fecha_inicio,
                fecha_fin,
                direccion_ip,
                administrador (
                    id_administrador,
                    nombre
                )
            """)
            .order("id_sesion", desc=False)
            .execute()

        )

        sesiones = []

        for s in response.data:

            # =========================
            # DATOS
            # =========================

            admin = s["administrador"]

            nombre = admin["nombre"]
            admin_id = admin["id_administrador"]

            inicio = s["fecha_inicio"]
            fin = s["fecha_fin"]

            # =========================
            # FORMATEAR FECHAS
            # =========================

            inicio_dt = datetime.fromisoformat(inicio)

            inicio_formateado = inicio_dt.strftime(
                "%d/%m/%Y %I:%M %p"
            )

            # =========================
            # ESTADO
            # =========================

            if fin is None:

                estado = "Activa"
                cierre_formateado = "En curso"
                duracion = "Activa"

            else:

                fin_dt = datetime.fromisoformat(fin)

                cierre_formateado = fin_dt.strftime(
                    "%d/%m/%Y %I:%M %p"
                )

                diferencia = fin_dt - inicio_dt

                horas = diferencia.seconds // 3600
                minutos = (diferencia.seconds % 3600) // 60

                duracion = f"{horas}h {minutos}m"

                estado = "Finalizada"

            sesiones.append({

                "nombre": nombre,
                "admin_id": str(admin_id),
                "inicio_sesion": inicio_formateado,
                "cierre_sesion": cierre_formateado,
                "duracion": duracion,
                "direccion_ip": s["direccion_ip"],
                "estado": estado

            })

        return sesiones

    except Exception as ex:

        print(f"Error obteniendo sesiones: {ex}")

        return []

def get_admin():

    response = (

        supabase
        .table("administrador")
        .select("*")
        .eq("estado_administrador", "activo")
        .order("id_administrador", desc=False)
        .execute()

    )

    administradores = []

    for c in response.data:
        
        sesiones = (
            supabase
            .table("sesion")
            .select("fecha_fin")
            .eq("id_administrador", c["id_administrador"])
            .is_("fecha_fin", None)
            .execute()
        )

        estado = (
            "En línea"
            if len(sesiones.data) > 0
            else "Desconectado"
        )

        administradores.append({
            
            "id_administrador": c["id_administrador"],
            "usuario": c["usuario"],
            "nombre": c["nombre"],
            "correo": c["correo"],
            "estado": estado

        })

    return administradores

def get_admin_data():

    try:

        # Fecha de hoy
        hoy = str(date.today())

        # =========================
        # TOTAL ADMINS  
        # =========================
        admins = (
            supabase.table("administrador")
            .select("*", count="exact")
            .execute()
        )

        total_admins = admins.count

        # =========================
        # SESIONES ACTIVAS
        # =========================
        session = (
            supabase.table("sesion")
            .select("fecha_fin", count="exact")
            .is_("fecha_fin", None)
            .execute()
        )

        active_session = session.count

        # =========================
        # SESIONES HOY
        # =========================
        session_today = (
            supabase.table("sesion")
            .select("fecha_fin", count="exact")
            .or_(
                f"fecha_fin.gte.{hoy}T00:00:00,"
                f"fecha_fin.is.null"
            )
            .execute()
        )

        total_session_today = session_today.count

        

        return {
            "total_admins": total_admins,
            "sesiones_activas": active_session,
            "sesiones_hoy": total_session_today,
            
        }

    except Exception as ex:

        print(f"Error dashboard: {ex}")

        return {
            "total_admins": 0,
            "sesiones_activas": 0,
            "reservas_activas": 0,
            
        }
        
def create_admin(page, usuario, nombre, correo, contraseña, confirmar_contraseña):

    if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", nombre):

        return False, "El nombre solo debe contener letras"

    if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", correo):

        return False, "Correo inválido"

    if contraseña and len(contraseña) < 8:
        
        return False, "La contraseña debe tener al menos 8 caracteres"
    
    if contraseña != confirmar_contraseña:
        return False, "La contraseña no coincide"
    
    existing = (
        supabase
        .table("administrador")
        .select("correo")
        .eq("correo", correo)
        .execute()
    )

    if existing.data:

        return False, "Ese correo ya está registrado"

    try:

        response = (
            supabase.table("administrador")
            .insert(
                {
                    "usuario": usuario,
                    "nombre": nombre,
                    "correo": correo,
                    "contraseña": contraseña,
                    "estado_administrador": "activo"
                }
            )
            .execute()
        )

        if response.data:

            return True, "Administrador creado correctamente"

        return False, "No se pudo crear el administrador"

    except Exception as ex:

        return False, f"Error: {ex}"
    
def update_admin(id_administrador,usuario, nombre, correo):

    if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", nombre):

        return False, "El nombre solo debe contener letras"

    if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", correo):

        return False, "Correo inválido"

    existing = (
        supabase
        .table("administrador")
        .select("id_administrador")
        .eq("correo", correo)
        .neq("id_administrador", id_administrador)
        .execute()
    )

    if existing.data:

        return False, "Ese correo ya está registrado"

    try:

        response = (
            supabase
            .table("administrador")
            .update(
                {
                    "usuario": usuario,
                    "nombre": nombre,
                    "correo": correo,
                }
            )
            .eq("id_administrador", id_administrador)
            .execute()
        )

        if response.data:

            return True, "Administrador actualizado correctamente"

        return False, "No se pudo actualizar el Administrador"

    except Exception as ex:

        return False, f"Error: {ex}"
    
def delete_admin(id_administrador):
    try:
        response =(
            supabase
            .table("administrador")
            .update(
                {
                    "estado_administrador": "eliminado"
                }
            )
            .eq("id_administrador",id_administrador)
            .execute()
        )
        if response.data:
            return True, "Administrador eliminado correctamente"

        return False, "No se pudo eliminar el administrador"
    except Exception as ex:

        return False, f"Error: {ex}"