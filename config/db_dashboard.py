import flet as ft
import os
from datetime import date
from dotenv import load_dotenv
from supabase import create_client



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_dashboard_data():

    try:

        # Fecha de hoy
        hoy = str(date.today())

        # =========================
        # RESERVAS HOY
        # =========================
        reservas_hoy = (
            supabase.table("reserva")
            .select("*", count="exact")
            .eq("fecha_reserva", hoy)
            .execute()
        )

        total_reservas_hoy = reservas_hoy.count

        # =========================
        # CLIENTES TOTALES
        # =========================
        clientes = (
            supabase.table("cliente")
            .select("*", count="exact")
            .execute()
        )

        total_clientes = clientes.count

        # =========================
        # RESERVAS ACTIVAS
        # =========================
        reservas_activas = (
            supabase.table("reserva")
            .select("*", count="exact")
            .eq("estado_reserva", "confirmada")
            .execute()
        )

        total_reservas_activas = reservas_activas.count

        # =========================
        # TASA DE OCUPACIÓN
        # =========================

        # Total mesas
        mesas = (
            supabase.table("mesa")
            .select("*", count="exact")
            .execute()
        )

        total_mesas = mesas.count

        # =========================
        # MESAS OCUPADAS HOY
        # =========================
        mesas_ocupadas = (
            supabase.table("reserva")
            .select("id_mesa")
            .gte("fecha_reserva", hoy)
            .eq("estado_reserva", "confirmada")
            .execute()
        )

        # eliminar mesas repetidas
        mesas_unicas = set(

            r["id_mesa"]

            for r in mesas_ocupadas.data
        )

        total_mesas_ocupadas = len(mesas_unicas)

        # =========================
        # CALCULAR PORCENTAJE
        # =========================
        if total_mesas > 0:

            tasa_ocupacion = round(
                (
                    total_mesas_ocupadas
                    / total_mesas
                ) * 100
            )

        else:

            tasa_ocupacion = 0

        return {
            "reservas_hoy": total_reservas_hoy,
            "clientes_totales": total_clientes,
            "reservas_activas": total_reservas_activas,
            "tasa_ocupacion": f"{tasa_ocupacion}%"
        }

    except Exception as ex:

        print(f"Error dashboard: {ex}")

        return {
            "reservas_hoy": 0,
            "clientes_totales": 0,
            "reservas_activas": 0,
            "tasa_ocupacion": "0%"
        }
        
def get_next_reservations():

    try:

        response = (
            supabase.table("reserva")
            .select(
                """
                estado_reserva,
                fecha_reserva,
                hora_inicio,

                cliente (
                    nombre
                ),

                mesa (
                    id_mesa,
                    capacidad
                )

                """
            )
            .order("fecha_reserva")
            .limit(10)
            .execute()
        )

        reservas = []

        for reserva in response.data:

            reservas.append({

                "cliente":
                    reserva["cliente"]["nombre"],

                "fecha":
                    reserva["fecha_reserva"],

                "hora":
                    reserva["hora_inicio"],

                "mesa":
                    reserva["mesa"]["id_mesa"],

                "capacidad":
                    reserva["mesa"]["capacidad"],

                "estado":
                    reserva["estado_reserva"]

            })

        return reservas

    except Exception as ex:

        print(f"Error reservas: {ex}")

        return []