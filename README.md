# Gestión de Reservas de Restaurante

## Descripción del proyecto

Este proyecto es una aplicación de escritorio/web desarrollada en Python con Flet, que permite la gestión de reservas en un restaurante. El sistema está conectado a una base de datos en Supabase, donde se administran clientes, mesas y reservas.

---

## Funcionalidades principales

* Registro y gestión de clientes
* Creación, edición y cancelación de reservas
* Gestión de mesas según capacidad
* Control de estados de clientes (activo o eliminado)
* Control de estados de reservas
* Asignación de mesas a reservas
* Filtrado de datos en tiempo real

---

## Base de datos

La base de datos está diseñada en PostgreSQL y está compuesta por las siguientes tablas y restricciones:

---

### Tabla: cliente

```sql
CREATE TABLE cliente (
    id_cliente SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    correo VARCHAR(60) UNIQUE NOT NULL,
    telefono VARCHAR(50),
    estado_cliente VARCHAR(20),

    CONSTRAINT chk_correo_cliente CHECK (correo LIKE '%@%'),
    CONSTRAINT chk_estado_cliente CHECK (
        estado_cliente IN ('activo', 'eliminado')
    )
);


```

---

### Tabla: administrador

```sql
CREATE TABLE administrador (
    id_administrador SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    contraseña VARCHAR(50) NOT NULL,
    usuario VARCHAR(50) NOT NULL,
    correo VARCHAR(50) UNIQUE NOT NULL,
    estado_administrador(20=) DEFAULT "Activo"

    CONSTRAINT chk_correo_administrador CHECK (correo LIKE '%@%')
    CONSTRAINT chk_estado_cliente CHECK (estado_cliente IN ('activo', 'eliminado')
);

```

---

### Tabla: mesa

```sql
CREATE TABLE mesa (
    id_mesa SERIAL PRIMARY KEY,
    capacidad INT NOT NULL,
    ubicacion VARCHAR(60) NOT NULL,

    CONSTRAINT chk_capacidad CHECK (capacidad > 0)
);
```

---

### Tabla: reserva

```sql
CREATE TABLE reserva (
    id_reserva SERIAL PRIMARY KEY,
    estado_reserva VARCHAR(100) NOT NULL,
    numero_persona INT NOT NULL,
    fecha_reserva DATE NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL,
    comentario TEXT,

    id_cliente INT NOT NULL REFERENCES cliente(id_cliente),
    id_mesa INT NOT NULL REFERENCES mesa(id_mesa),
    id_horario INT NOT NULL REFERENCES horario(id_horario),
    id_administrador INT NOT NULL REFERENCES administrador(id_administrador),

    CONSTRAINT chk_estado_reserva CHECK (estado_reserva IN ('confirmada', 'cancelada', 'completada')),
    CONSTRAINT chk_numero_persona CHECK (numero_persona > 0),
    CONSTRAINT unica_reserva UNIQUE (id_mesa, id_horario, fecha_reserva),
    CONSTRAINT chk_hora CHECK (hora_fin > hora_inicio)
);

```

---

### Tabla: sesion

```sql
CREATE TABLE sesion (
    id_sesion SERIAL PRIMARY KEY,
    fecha_inicio TIMESTAMP NOT NULL,
    fecha_fin TIMESTAMP NOT NULL,
    direccion_ip VARCHAR(50) NOT NULL,

    id_administrador INT NOT NULL REFERENCES administrador(id_administrador),

    CONSTRAINT chk_fecha CHECK (fecha_fin >= fecha_inicio)
);
```

---

### Tabla: notificacion

```sql
CREATE TABLE notificacion (
    id_notificacion SERIAL PRIMARY KEY,
    fecha_envio DATE NOT NULL,
    estado_envio VARCHAR(50) NOT NULL,
    tipo VARCHAR(50) NOT NULL,

    id_reserva INT NOT NULL REFERENCES reserva(id_reserva),

    CONSTRAINT chk_estado_envio CHECK (estado_envio IN ('enviada', 'fallida')),
    CONSTRAINT chk_tipo CHECK (tipo IN ('realizada', 'modificada', 'cancelada'))
);
```

---

## Tecnologías utilizadas

* Python 3.13.2
* Flet 0.85.0
* Supabase 2.30.0
* PostgreSQL
* Git & GitHub

---

## Estructura del proyecto

```text
src/
│
├── config/
│   ├── client_view.py
│   ├── admin_view.py
│   ├── reserve_view.py
│   ├── disponibilidad_view.py
│   ├── historial_view.py
│   ├── notificacion_view.py
│   ├── db_client.py
│   ├── db_admin.py
│   ├── db_notificacion.py
│   ├── db_historial.py
│   ├── db_reserve.py
│   ├── db_disponibilidad.py
│   ├── db_dashboard.py
│   ├── db_reserve.py
│   ├── db_login.py
│   └── theme.py
│
├── views/
│   ├── recover_new_view.py
│   ├── create_new_view.py
│   ├── login_view.py
│   ├── dashboard_view.py
│   ├── client_view.py
│   ├── admin_view.py
│   ├── reserve_view.py
│   ├── disponibilidad_view.py
│   ├── historial_view.py
│   ├── notificaciones_view.py
│
├── component/
│   ├── side_bar.py
│   ├── input.py
│   ├── menu.py
│   ├── logo.py
│
├── router.py
├── main.py
```

---

## Lógica del sistema

* Los clientes con estado "eliminado" no se muestran en la interfaz
* Las reservas se filtran según estado
* Consultas directas a Supabase

---

## 📌 Autor

* Desarrollado por: **Giovanny Batista, Brayan Vega**
* Proyecto personal para parcial de base de datos
