import flet as ft
import os
import re
from dotenv import load_dotenv
from supabase import create_client



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_clientes():

    response = (
        supabase
        .table("cliente")
        .select("*")
        .order("nombre")
        .execute()
    )

    return response.data


def get_reservas_by_cliente(id_cliente):

    response = (
        supabase
        .table("reserva")
        .select("""
            id_reserva,
            fecha_reserva,
            hora_inicio,
            numero_persona,
            comentario,
            estado_reserva,
            mesa (
                id_mesa,
                ubicacion,
                capacidad
            ),
            cliente (
                id_cliente,
                nombre,
                correo,
                telefono
            )
        """)
        .eq("id_cliente", id_cliente)
        .order("id_reserva", desc=True)
        .execute()
    )

    return response.data