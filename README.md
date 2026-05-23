# Customer Management API

REST API desarrollada con Flask y SQLite para la gestión de clientes.

El proyecto implementa operaciones CRUD completas, arquitectura por capas, filtros dinámicos, paginación, ordenamiento y manejo global de errores.

Además incluye procesamiento y carga de datos desde archivos CSV usando Pandas.

## Technologies

- Python
- Flask
- SQLite
- Pandas
- NumPy
- REST API

## Features

- CRUD completo de clientes
- Arquitectura por capas
- Flask Blueprints
- Validaciones y manejo de errores
- Paginación
- Ordenamiento dinámico
- Filtros avanzados
- Base de datos SQLite
- Carga y limpieza de datos CSV

## Installation

1. Clonar el repositorio

```bash
git clone <repository-url>
```

2. Entrar a la carpeta del proyecto

```bash
cd customer-management-api
```

3. Crear entorno virtual

```bash
python -m venv venv
```

4. Activar entorno virtual

### Windows

```bash
venv\Scripts\activate
```

5. Instalar dependencias

```bash
pip install -r requirements.txt
```

## Run the API

Ejecutar el servidor Flask:

```bash
python app/api.py
```

La API estará disponible en:

```text
http://127.0.0.1:5000
```

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /customers | Crear cliente |
| GET | /customers | Obtener clientes |
| GET | /customers/email/<email> | Buscar cliente por email |
| GET | /customers/age/<age> | Filtrar clientes por edad |
| PUT | /customers/<id> | Actualizar cliente |
| DELETE | /customers/<id> | Eliminar cliente |
| GET | /stats | Estadísticas de clientes |


## Query Parameters

### GET /customers

| Parameter | Type | Description |
|---|---|---|
| page | int | Número de página |
| limit | int | Cantidad de resultados por página |
| sort | string | Campo para ordenar |
| order | string | asc o desc |
| name | string | Filtrar por nombre |
| min_age | int | Edad mínima |
| max_age | int | Edad máxima |

### Example

```bash
GET /customers?page=1&limit=5&sort=age&order=desc
```

## Project Structure

```text
project/
│
├── app/
│   ├── routes/
│   │   └── customers.py
│   │
│   ├── services/
│   │   └── customers_service.py
│   │
│   ├── __init__.py
│   ├── api.py
│   ├── cleaner.py
│   ├── errors.py
│   ├── loader.py
│   └── main.py
│
├── data/
│   └── customers.csv
│
├── database/
│   ├── __init__.py
│   ├── customers.db
│   ├── db.py
│   └── queries.py
│
├── reports/
│
├── venv/
│
├── .gitignore
├── README.md
└── requirements.txt
```