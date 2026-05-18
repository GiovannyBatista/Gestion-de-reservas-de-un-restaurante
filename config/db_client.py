import flet as ft
import os
from datetime import date
from dotenv import load_dotenv
from supabase import create_client
import re



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)



        
def get_clients():

    response = (

        supabase
        .table("cliente")
        .select("*")
        .eq("estado_cliente", "activo")
        .order("id_cliente", desc=False)
        .execute()

    )

    clientes = []

    for c in response.data:

        reservas = (

            supabase
            .table("reserva")
            .select("*", count="exact")
            .eq("id_cliente", c["id_cliente"])
            .execute()

        )

        clientes.append({
            
            "id_cliente": c["id_cliente"],
            "nombre": c["nombre"],
            "correo": c["correo"],
            "telefono": c["telefono"] if c["telefono"] else "",
            "telefono_view": f"+57 {c['telefono']}" if c["telefono"] else "Ninguno",
            "total_reservas": reservas.count

        })

    return clientes


def create_client(page, nombre, correo, telefono):

    if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", nombre):

        return False, "El nombre solo debe contener letras"

    if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", correo):

        return False, "Correo inválido"

    if telefono and not re.fullmatch(r"\d{10}", telefono):

        return False, "El teléfono debe tener 10 números"
    
    existing = (
        supabase
        .table("cliente")
        .select("correo")
        .eq("correo", correo)
        .execute()
    )

    if existing.data:

        return False, "Ese correo ya está registrado"

    try:

        response = (
            supabase.table("cliente")
            .insert(
                {
                    "nombre": nombre,
                    "correo": correo,
                    "telefono": telefono,
                    "estado_cliente": "activo"
                }
            )
            .execute()
        )

        if response.data:

            return True, "Cliente creado correctamente"

        return False, "No se pudo crear el cliente"

    except Exception as ex:

        return False, f"Error: {ex}"
    
def update_client(id_cliente, nombre, correo, telefono):

    if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", nombre):

        return False, "El nombre solo debe contener letras"

    if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", correo):

        return False, "Correo inválido"

    if telefono and not re.fullmatch(r"\d{10}", telefono):

        return False, "El teléfono debe tener 10 números"

    # VERIFICAR CORREO REPETIDO
    existing = (
        supabase
        .table("cliente")
        .select("id_cliente")
        .eq("correo", correo)
        .neq("id_cliente", id_cliente)
        .execute()
    )

    if existing.data:

        return False, "Ese correo ya está registrado"

    try:

        response = (
            supabase
            .table("cliente")
            .update(
                {
                    "nombre": nombre,
                    "correo": correo,
                    "telefono": telefono
                }
            )
            .eq("id_cliente", id_cliente)
            .execute()
        )

        if response.data:

            return True, "Cliente actualizado correctamente"

        return False, "No se pudo actualizar el cliente"

    except Exception as ex:

        return False, f"Error: {ex}"
    
def delete_client(id_cliente):
    try:
        response =(
            supabase
            .table("cliente")
            .update(
                {
                    "estado_cliente": "eliminado"
                }
            )
            .eq("id_cliente",id_cliente)
            .execute()
        )
        if response.data:
            return True, "Cliente eliminado correctamente"

        return False, "No se pudo eliminar el cliente"
    except Exception as ex:

        return False, f"Error: {ex}"