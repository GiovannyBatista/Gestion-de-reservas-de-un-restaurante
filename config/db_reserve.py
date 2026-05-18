import flet as ft
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from supabase import create_client
import re



load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


from datetime import datetime

def actualizar_reservas_completadas():

    try:

        response = (

            supabase
            .table("reserva")
            .select("""
                id_reserva,
                fecha_reserva,
                hora_fin
            """)
            .eq("estado_reserva", "confirmada")
            .execute()

        )

        reservas = response.data

        ahora = datetime.now()

        for r in reservas:

            fecha_hora_fin = datetime.strptime(
                f'{r["fecha_reserva"]} {r["hora_fin"][:5]}',
                "%Y-%m-%d %H:%M"
            )

            # SI YA TERMINO
            if fecha_hora_fin < ahora:

                (
                    supabase
                    .table("reserva")
                    .update({
                        "estado_reserva": "completada"
                    })
                    .eq("id_reserva", r["id_reserva"])
                    .execute()
                )

    except Exception as ex:

        print("Error actualizando reservas:", ex)
        
def get_reservas():

    response = (

        supabase
        .table("reserva")
        .select("""
                id_reserva,
                id_cliente,
                comentario,
                estado_reserva,
                numero_persona,
                fecha_reserva,
                hora_inicio,
                hora_fin,

                cliente (
                    nombre
                ),

            
                mesa (
                    id_mesa,
                    capacidad
                )
            """)
        .order("id_reserva", desc=False)
        .execute()

    )

    reservas = []

    for c in response.data:


        reservas.append({
            
            "id_reserva": c["id_reserva"],
            
            "id_cliente": c["id_cliente"],

            "comentario": c["comentario"],

            "nombre": c["cliente"]["nombre"],

            "hora_inicio": c["hora_inicio"],

            "hora_fin": c["hora_fin"],
            
            "id_mesa": c["mesa"]["id_mesa"],

            "capacidad": c["mesa"]["capacidad"],

            "estado_reserva": c["estado_reserva"],

            "fecha_reserva": c["fecha_reserva"],

            "numero_persona": c["numero_persona"]
        })

    return reservas

def create_reserve(
    page,
    cliente,
    mesa,
    fecha,
    personas,
    hora_inicio,
    hora_final,
    comentario
):

    try:
        #Validaciones
        if cliente is None:
            return False, "Seleccione un cliente"
        if mesa is None:
            return False, "Seleccione una mesa"
        if fecha is None:
            return False, "Seleccione una fecha"
        if personas is None:
            return False, "Seleccione la cantidad de personas"
        if hora_inicio is None:
            return False, "Seleccione una hora inicial"
        if hora_final is None:
            return False, "Seleccione una hora final"

        # =========================
        # VALIDAR SOLAPAMIENTOS
        # =========================

        reservas = (

            supabase
            .table("reserva")
            .select("""
                hora_inicio,
                hora_fin
            """)
            .eq("fecha_reserva", fecha)
            .eq("id_mesa", mesa)
            .neq("estado_reserva", "cancelada")
            .execute()

        )

        for r in reservas.data:

            existente_inicio = r["hora_inicio"][:5]
            existente_fin = r["hora_fin"][:5]

            # SOLAPAMIENTO
            if (

                hora_inicio < existente_fin

                and

                hora_final > existente_inicio

            ):

                return False, "La mesa ya está reservada en ese horario"

        # =========================
        # CREAR RESERVA
        # =========================

        reserva_response = (

            supabase
            .table("reserva")
            .insert(
                {

                    "estado_reserva": "confirmada",

                    "numero_persona": int(personas),

                    "fecha_reserva": fecha.strftime("%Y-%m-%d"),

                    "hora_inicio": hora_inicio,

                    "hora_fin": hora_final,

                    "comentario": comentario,

                    "id_cliente": int(cliente),

                    "id_mesa": int(mesa),

                    "id_administrador": page.user_id
                }
            )
            .execute()

        )

        if not reserva_response.data:

            return False, "No se pudo crear la reserva"
        

        reserva = reserva_response.data[0]

        # =========================
        # CREAR NOTIFICACION
        # =========================

        supabase.table("notificacion").insert(
            {

                "fecha_envio": datetime.now().strftime("%Y-%m-%d"),

                "estado_envio": "enviada",

                "tipo": "realizada",

                "id_reserva": reserva["id_reserva"]
            }
        ).execute()

        return True, "Reserva creada correctamente"

    except Exception as ex:

        return False, f"Error: {ex}"
    
def update_reserve(page,id_reserva, cliente, mesa, fecha, personas, hora_inicio, hora_final, comentario):

    try:
        
        #Validaciones
        if cliente is None:
            return False, "Seleccione un cliente"
        if mesa is None:
            return False, "Seleccione una mesa"
        if fecha is None:
            return False, "Seleccione una fecha"
        if personas is None:
            return False, "Seleccione la cantidad de personas"
        if hora_inicio is None:
            return False, "Seleccione una hora inicial"
        if hora_final is None:
            return False, "Seleccione una hora final"
        
         # =========================
        # VALIDAR SOLAPAMIENTOS
        # =========================

        reservas = (

            supabase
            .table("reserva")
            .select("""
                hora_inicio,
                hora_fin
            """)
            .eq("fecha_reserva", fecha)
            .eq("id_mesa", mesa)
            .neq("id_reserva", id_reserva)
            .neq("estado_reserva", "cancelada")
            .execute()

        )

        for r in reservas.data:

            existente_inicio = r["hora_inicio"][:5]
            existente_fin = r["hora_fin"][:5]

            # SOLAPAMIENTO
            if (

                hora_inicio < existente_fin

                and

                hora_final > existente_inicio

            ):

                return False, "La mesa ya está reservada en ese horario"

        reserva_response = (
            supabase
            .table("reserva")
            .update(
                {
                    "estado_reserva": "confirmada",

                    "numero_persona": int(personas),

                    "fecha_reserva": str(fecha),

                    "hora_inicio": hora_inicio,

                    "hora_fin": hora_final,

                    "comentario": comentario,

                    "id_cliente": int(cliente),

                    "id_mesa": int(mesa),

                    "id_administrador": page.user_id
                }
            )
            .eq("id_reserva", id_reserva)
            .execute()
        )
        
        if not reserva_response.data:

            return False, "No se pudo editar la reserva"

        reserva = reserva_response.data[0]

        # =========================
        # CREAR NOTIFICACION
        # =========================

        supabase.table("notificacion").insert(
            {

                "fecha_envio": datetime.now().strftime("%Y-%m-%d"),

                "estado_envio": "enviada",

                "tipo": "modificada",

                "id_reserva": reserva["id_reserva"]
            }
        ).execute()

        return True, "Reserva creada correctamente"

    except Exception as ex:

        return False, f"Error: {ex}"

        

def get_data_reserva(id_cliente_actual=None):
    
    query = (
        supabase
        .table("cliente")
        .select("id_cliente, nombre, estado_cliente")
    )

    clientes_response = query.execute()

    clientes = []

    for c in clientes_response.data:

        if (
            c["estado_cliente"] == "activo"
            or c["id_cliente"] == id_cliente_actual
        ):
            clientes.append(c)


    # MESAS
    mesas_response = (

        supabase
        .table("mesa")
        .select("*")
        .order("capacidad")
        .execute()

    )

    # CAPACIDAD MAXIMA
    capacidad_response = (

        supabase
        .table("mesa")
        .select("capacidad")
        .order("capacidad", desc=True)
        .limit(1)
        .execute()

    )

    max_capacidad = 1

    if capacidad_response.data:

        max_capacidad = capacidad_response.data[0]["capacidad"]

    return {

        "clientes": clientes,

        "mesas": mesas_response.data,

        "max_capacidad": max_capacidad
    }
    
def get_horarios_disponibles(fecha, id_mesa, id_reserva=None):

    # CONVERTIR FECHA A STRING YYYY-MM-DD
    if isinstance(fecha, datetime):

        fecha = fecha.date()

    fecha_str = str(fecha)

    # HORARIOS POSIBLES
    inicio = datetime.strptime("10:00", "%H:%M")
    fin = datetime.strptime("22:00", "%H:%M")

    bloques = []

    while inicio < fin:

        bloques.append(
            inicio.strftime("%H:%M")
        )

        inicio += timedelta(hours=1)

    # =========================
    # RESERVAS EXISTENTES
    # =========================
    reservas_query = (
        supabase
        .table("reserva")
        .select("""
            hora_inicio,
            hora_fin,
            id_reserva
        """)
        .eq("fecha_reserva", fecha_str)
        .eq("id_mesa", id_mesa)
        .neq("estado_reserva", "cancelada")
    )

    # EXCLUIR RESERVA ACTUAL EN EDICION
    if id_reserva:

        reservas_query = reservas_query.neq(
            "id_reserva",
            id_reserva
        )

    reservas_response = reservas_query.execute()

    reservas = reservas_response.data

    ahora = datetime.now()

    disponibles = []

    for hora in bloques:

        hora_actual = datetime.strptime(
            hora,
            "%H:%M"
        ).time()

        # SI LA FECHA ES HOY
        if fecha_str == ahora.strftime("%Y-%m-%d"):

            if hora_actual <= ahora.time():

                continue

        ocupada = False

        # VALIDAR SOLAPAMIENTOS
        for r in reservas:

            reserva_inicio = datetime.strptime(
                r["hora_inicio"][:5],
                "%H:%M"
            ).time()

            reserva_fin = datetime.strptime(
                r["hora_fin"][:5],
                "%H:%M"
            ).time()

            if reserva_inicio <= hora_actual < reserva_fin:

                ocupada = True
                break

        if not ocupada:

            disponibles.append(hora)

    return disponibles

def delete_reserve(id_reserva):

    try:

        response = (
            supabase
            .table("reserva")
            .update(
                {
                    "estado_reserva": "cancelada"
                }
            )
            .eq("id_reserva", id_reserva)
            .execute()
        )

        supabase.table("notificacion").insert(
            {

                "fecha_envio": datetime.now().strftime("%Y-%m-%d"),

                "estado_envio": "enviada",

                "tipo": "cancelada",

                "id_reserva": id_reserva
            }
        ).execute()

        if response.data:

            return True, "Reserva cancelada correctamente"

        return False, "No se pudo cancelar la reserva"

    except Exception as ex:

        return False, f"Error: {ex}"