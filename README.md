# 🛒 TechStore API — Flask + PostgreSQL

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-lightgrey?logo=flask)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15%2B-blue?logo=postgresql)
![JWT](https://img.shields.io/badge/Auth-JWT-orange)
![Swagger](https://img.shields.io/badge/Docs-Swagger-green)

API REST completa para una tienda de tecnología desarrollada con **Python Flask** y **PostgreSQL**. Proyecto **Ejercicio BOSS** de la Unidad 3 - Aplicaciones Web Orientadas a Servicios.

---

## 📸 Capturas de pantalla
<img width="1918" height="1079" alt="image" src="https://github.com/user-attachments/assets/d0fbf7a4-7df6-49b3-a7b7-08a3432c21ad" />

<img width="1889" height="927" alt="image" src="https://github.com/user-attachments/assets/7c161ee1-be1a-40de-a043-04454acedc19" />

<img width="1888" height="916" alt="image" src="https://github.com/user-attachments/assets/6f8c149d-4d39-4af7-87d9-6272910524dc" />

<img width="1887" height="909" alt="image" src="https://github.com/user-attachments/assets/8852bbc6-ee5e-4ff5-bffc-1eb902ec5523" />

<img width="1883" height="912" alt="image" src="https://github.com/user-attachments/assets/8ff30d32-54f8-490b-82ae-0b90606e1ade" />

<img width="1792" height="873" alt="image" src="https://github.com/user-attachments/assets/359d46cb-d820-4bd2-bee9-77bfd086058c" />

<img width="1876" height="893" alt="image" src="https://github.com/user-attachments/assets/f3790761-7830-46ca-888a-772a6b3cb911" />

<img width="1829" height="777" alt="image" src="https://github.com/user-attachments/assets/c58c3d79-2b7c-4b21-8f89-73cb7b6bc9cd" />

<img width="1819" height="887" alt="image" src="https://github.com/user-attachments/assets/a24cdae9-5b28-462a-ba7d-00e4594179fe" />

<img width="1786" height="912" alt="image" src="https://github.com/user-attachments/assets/2709f0bf-f1a9-4183-b0d9-fdb19425fe4c" />

<img width="1783" height="858" alt="image" src="https://github.com/user-attachments/assets/a5f397bd-2081-41c0-99e4-b464cb26a137" />

<img width="1784" height="867" alt="image" src="https://github.com/user-attachments/assets/52ad8da3-25fd-42d5-98b6-f828679ec464" />

<img width="1850" height="908" alt="image" src="https://github.com/user-attachments/assets/28df46d9-d141-4c14-b5bb-f78e4d594925" />

---

## 📋 Descripción

API REST para gestión completa de una tienda de tecnología. Permite administrar productos, clientes y órdenes de compra con actualización automática de inventario, reportes de ventas y autenticación segura con JWT.

**Funcionalidades principales:**

- **Autenticación JWT** — registro, login y protección de rutas
- **Categorías y Productos** — CRUD completo con búsqueda por nombre, categoría y rango de precio
- **Clientes** — gestión con historial de compras
- **Órdenes** — procesamiento de compras con validación de stock y transacciones atómicas
- **Reportes** — estadísticas de ventas por período, top productos y top clientes
- **Inventario** — alertas de productos con stock bajo
- **Documentación Swagger** — interfaz interactiva para probar todos los endpoints
- **Borrado lógico** — los registros nunca se eliminan físicamente

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso |
|------------|-----|
| Python 3.10+ | Lenguaje principal |
| Flask | Framework web |
| SQLAlchemy | ORM para base de datos |
| PostgreSQL | Base de datos relacional |
| Flask-JWT-Extended | Autenticación con tokens |
| Flasgger / Swagger | Documentación interactiva |
| Flask-CORS | Permitir peticiones desde otros dominios |
| python-dotenv | Variables de entorno |

---

## 🗄️ Diagrama de base de datos

```
┌──────────────┐     ┌─────────────────┐     ┌──────────────┐
│   usuarios   │     │    productos    │     │  categorias  │
├──────────────┤     ├─────────────────┤     ├──────────────┤
│ id (PK)      │     │ id (PK)         │────>│ id (PK)      │
│ username     │     │ sku             │     │ nombre       │
│ email        │     │ nombre          │     │ descripcion  │
│ password_hash│     │ precio          │     └──────────────┘
│ rol          │     │ stock           │
└──────────────┘     │ categoria_id(FK)│
                     └────────┬────────┘
                              │
┌──────────────┐     ┌────────▼────────┐
│   clientes   │     │ detalle_ordenes │
├──────────────┤     ├─────────────────┤
│ id (PK)      │     │ id (PK)         │
│ nombre       │     │ orden_id (FK)   │
│ email        │     │ producto_id(FK) │
│ telefono     │     │ cantidad        │
│ direccion    │     │ precio_unitario │
└──────┬───────┘     └────────▲────────┘
       │                      │
       │             ┌────────┴────────┐
       └────────────>│     ordenes     │
                     ├─────────────────┤
                     │ id (PK)         │
                     │ cliente_id (FK) │
                     │ total           │
                     │ estado          │
                     │ fecha           │
                     └─────────────────┘
```

---

## 📁 Estructura del proyecto

```
techstore_api/
├── app/
│   ├── __init__.py          # Inicializa Flask y registra extensiones
│   ├── config.py            # Configuración (lee el archivo .env)
│   ├── models/
│   │   ├── usuario.py       # Tabla usuarios
│   │   ├── categoria.py     # Tabla categorias
│   │   ├── producto.py      # Tabla productos
│   │   ├── cliente.py       # Tabla clientes
│   │   ├── orden.py         # Tabla ordenes
│   │   └── detalle_orden.py # Tabla detalle_ordenes
│   └── routes/
│       ├── __init__.py      # Rutas básicas (/, /health)
│       ├── auth.py          # Registro, login y JWT
│       ├── productos.py     # CRUD + búsqueda de productos
│       ├── clientes.py      # CRUD de clientes
│       ├── ordenes.py       # Procesamiento de compras
│       └── reportes.py      # Estadísticas y reportes
├── .env                     # Variables de entorno (NO subir a GitHub)
├── .gitignore
├── requirements.txt
└── run.py                   # Punto de entrada
```

---

## ⚙️ Instalación y configuración

### 1. Clona el repositorio

```bash
git clone https://github.com/tu-usuario/techstore_api.git
cd techstore_api
```

### 2. Crea el entorno virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Instala las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configura PostgreSQL

Abre pgAdmin o la terminal de PostgreSQL y ejecuta:

```sql
CREATE DATABASE techstore_db;
CREATE USER flask_user WITH PASSWORD 'password123';
GRANT ALL PRIVILEGES ON DATABASE techstore_db TO flask_user;
GRANT ALL ON SCHEMA public TO flask_user;
ALTER DATABASE techstore_db OWNER TO flask_user;
```

### 5. Configura las variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=tu-clave-secreta-aqui
DATABASE_URL=postgresql://flask_user:password123@localhost:5432/techstore_db
JWT_SECRET_KEY=tu-jwt-clave-secreta-aqui
```

### 6. Ejecuta el servidor

```bash
python run.py
```

Deberías ver:
```
✅ Tablas de TechStore creadas correctamente
🛒 TechStore API iniciada en http://localhost:5000
📖 Documentación Swagger en http://localhost:5000/docs/
```

---

## 🗺️ Endpoints disponibles

### Rutas generales
| Método | URL | Descripción | Token |
|--------|-----|-------------|-------|
| GET | `/` | Bienvenida | No |
| GET | `/health` | Estado de la API | No |

### Autenticación
| Método | URL | Descripción | Token |
|--------|-----|-------------|-------|
| POST | `/api/auth/registro` | Registrar usuario | No |
| POST | `/api/auth/login` | Login → obtener token JWT | No |
| GET | `/api/auth/perfil` | Ver perfil | ✅ Sí |

### Categorías
| Método | URL | Descripción | Token |
|--------|-----|-------------|-------|
| POST | `/api/categorias/` | Crear categoría | ✅ Sí |
| GET | `/api/categorias/` | Listar categorías | No |

### Productos
| Método | URL | Descripción | Token |
|--------|-----|-------------|-------|
| POST | `/api/productos/` | Crear producto | ✅ Sí |
| GET | `/api/productos/` | Listar / buscar productos | No |
| GET | `/api/productos/{id}` | Ver un producto | No |
| PUT | `/api/productos/{id}` | Actualizar producto | ✅ Sí |
| DELETE | `/api/productos/{id}` | Desactivar producto | ✅ Sí |

### Clientes
| Método | URL | Descripción | Token |
|--------|-----|-------------|-------|
| POST | `/api/clientes/` | Crear cliente | ✅ Sí |
| GET | `/api/clientes/` | Listar clientes | ✅ Sí |
| GET | `/api/clientes/{id}` | Cliente + historial de compras | ✅ Sí |
| PUT | `/api/clientes/{id}` | Actualizar cliente | ✅ Sí |
| DELETE | `/api/clientes/{id}` | Desactivar cliente | ✅ Sí |

### Órdenes
| Método | URL | Descripción | Token |
|--------|-----|-------------|-------|
| POST | `/api/ordenes/` | Procesar compra | ✅ Sí |
| GET | `/api/ordenes/` | Listar órdenes | ✅ Sí |
| GET | `/api/ordenes/{id}` | Ver detalle de orden | ✅ Sí |
| PUT | `/api/ordenes/{id}/estado` | Cambiar estado | ✅ Sí |

### Reportes
| Método | URL | Descripción | Token |
|--------|-----|-------------|-------|
| GET | `/api/reportes/ventas` | Ventas por mes | ✅ Sí |
| GET | `/api/reportes/inventario` | Productos con stock bajo | ✅ Sí |

---

## 🧪 Flujo de prueba en Postman

### Paso 1 — Registrar usuario
```http
POST http://localhost:5000/api/auth/registro
Content-Type: application/json

{
  "username": "admin_tienda",
  "email": "admin@techstore.com",
  "password": "Password123",
  "rol": "admin"
}
```

### Paso 2 — Login (guarda el token)
```http
POST http://localhost:5000/api/auth/login
Content-Type: application/json

{
  "username": "admin_tienda",
  "password": "Password123"
}
```
📌 Copia el valor de `"token"` de la respuesta y úsalo en los siguientes pasos como header: `Authorization: Bearer TU_TOKEN`

### Paso 3 — Crear categoría
```http
POST http://localhost:5000/api/categorias/
Authorization: Bearer TU_TOKEN

{
  "nombre": "Laptops",
  "descripcion": "Computadoras portátiles"
}
```

### Paso 4 — Crear producto
```http
POST http://localhost:5000/api/productos/
Authorization: Bearer TU_TOKEN

{
  "sku": "LAP-001",
  "nombre": "Laptop Dell XPS 15",
  "descripcion": "Intel i7, 16GB RAM, 512GB SSD",
  "precio": 25999.99,
  "stock": 10,
  "categoria_id": 1
}
```

### Paso 5 — Buscar productos
```http
GET http://localhost:5000/api/productos/?buscar=laptop
GET http://localhost:5000/api/productos/?precio_min=5000&precio_max=30000
GET http://localhost:5000/api/productos/?categoria_id=1
```

### Paso 6 — Crear cliente
```http
POST http://localhost:5000/api/clientes/
Authorization: Bearer TU_TOKEN

{
  "nombre": "Juan Pérez",
  "email": "juan@email.com",
  "telefono": "4771234567",
  "direccion": "Calle Falsa 123, León GTO"
}
```

### Paso 7 — Procesar una orden
```http
POST http://localhost:5000/api/ordenes/
Authorization: Bearer TU_TOKEN

{
  "cliente_id": 1,
  "productos": [
    {"producto_id": 1, "cantidad": 2},
    {"producto_id": 2, "cantidad": 1}
  ]
}
```
✅ Automáticamente calcula el total y descuenta el stock de cada producto.

### Paso 8 — Ver reporte de ventas
```http
GET http://localhost:5000/api/reportes/ventas?mes=2&anio=2026
Authorization: Bearer TU_TOKEN
```

**Respuesta:**
```json
{
  "periodo": "2/2026",
  "resumen": {
    "total_ordenes": 5,
    "ingresos_totales": 129999.95,
    "ticket_promedio": 25999.99
  },
  "top_productos": [
    { "producto": "Laptop Dell XPS 15", "unidades_vendidas": 8, "revenue": 207999.92 }
  ],
  "top_clientes": [
    { "cliente": "Juan Pérez", "ordenes": 3, "total_gastado": 77999.97 }
  ]
}
```

---

## 📖 Documentación interactiva

Una vez corriendo el servidor, accede a la documentación Swagger en:

```
http://localhost:5000/docs/
```

Desde ahí puedes probar todos los endpoints directamente en el navegador sin necesidad de Postman.

---

## ✅ Checklist del proyecto BOSS

- [x] Autenticación JWT implementada
- [x] CRUD completo de Categorías
- [x] CRUD completo de Productos con búsqueda
- [x] CRUD completo de Clientes con historial
- [x] Endpoint de procesar Orden con validación de stock
- [x] Actualización automática de inventario al comprar
- [x] Endpoint de Reportes de Ventas por período
- [x] Reporte de inventario con alertas de stock bajo
- [x] Documentación Swagger en todos los endpoints
- [x] Manejo de errores y transacciones atómicas
- [x] Variables de entorno en `.env`
- [x] Borrado lógico implementado

---

## 🎓 Conceptos aprendidos

- Diseño de base de datos relacional con múltiples tablas relacionadas
- **Transacciones atómicas** — si algo falla, se revierte todo con `rollback`
- **Búsqueda y filtros** en consultas SQL con SQLAlchemy
- **Agregaciones SQL** — `COUNT`, `SUM`, `AVG` para reportes
- Protección de rutas con **JWT** y roles de usuario
- **Paginación** de resultados para no sobrecargar las respuestas
- Validación de stock antes de procesar una compra

---

## 👩‍💻 Desarrollado por

  **Brenda Edith Grofaldo Delgadillo** 
Ingeniería en Tecnologías de la Información e Innovación Digital  
• Quinto Cuatrimestre
UTNG Creado con amor- Marca Registrada®
