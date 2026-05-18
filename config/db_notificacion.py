
import os
from dotenv import load_dotenv
from supabase import create_client



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def get_notificaciones():

    response = (
        supabase
        .table("notificacion")
        .select("""
            *,
            reserva (
                fecha_reserva,
                hora_inicio,
                numero_persona,
                comentario,
                cliente (
                    nombre,
                    correo
                ),
                mesa (
                    id_mesa
                )
            )
        """)
        .order("id_notificacion", desc=True)
        .execute()
    )

    return response.data