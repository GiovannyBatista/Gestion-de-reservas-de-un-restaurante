import flet as ft
import os
import re
from dotenv import load_dotenv
from supabase import create_client



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_mesas():

    response = (
        supabase
        .table("mesa")
        .select("*")
        .neq("estado_mesa", "eliminado")
        .order("id_mesa")
        .execute()
    )

    return response.data

def create_mesa(page, capacidad, ubicacion):
    

    if capacidad is None or capacidad.strip() == "":
        return False, "Escriba una capacidad"

    if ubicacion is None or ubicacion.strip() == "":
        return False, "Escriba una ubicación"

    if not capacidad.isdigit():
        return False, "La capacidad solo puede contener números"

    
    try:

        response = (
            supabase.table("mesa")
            .insert(
                {
                    "capacidad": capacidad,
                    "ubicacion": ubicacion,
                    "estado_mesa": "activo"
                }
            )
            .execute()
        )

        if response.data:

            return True, "Mesa creada correctamente"

        return False, "No se pudo crear la mesa"

    except Exception as ex:

        return False, f"Error: {ex}"
    
def update_mesa(id_mesa, capacidad, ubicacion):

    if capacidad is None or capacidad.strip() == "":
        return False, "Escriba una capacidad"

    if ubicacion is None or ubicacion.strip() == "":
        return False, "Escriba una ubicación"

    if not capacidad.isdigit():
        return False, "La capacidad solo puede contener números"

    try:

        response = (
            supabase
            .table("mesa")
            .update(
                {
                    "capacidad": capacidad,
                    "ubicacion": ubicacion,
                }
            )
            .eq("id_mesa", id_mesa)
            .execute()
        )

        if response.data:

            return True, "Mesa actualizada correctamente"

        return False, "No se pudo actualizar la mesa"

    except Exception as ex:

        return False, f"Error: {ex}"
    
def delete_mesa(id_mesa):
    try:
        response =(
            supabase
            .table("mesa")
            .update(
                {
                    "estado_mesa": "eliminado"
                }
            )
            .eq("id_mesa",id_mesa)
            .execute()
        )
        if response.data:
            return True, "Mesa eliminada correctamente"

        return False, "No se pudo eliminar la mesa"
    except Exception as ex:

        return False, f"Error: {ex}"