Sistema de Gestión de Inventario

API REST para gestión de inventario con autenticación JWT, control de
roles, manejo de stock por almacén y registro de movimientos.

Este proyecto fue desarrollado como prueba técnica para demostrar diseño
de API, autenticación, lógica de negocio y estructura backend escalable.

------------------------------------------------------------------------

TECNOLOGÍAS UTILIZADAS

Backend: - FastAPI - SQLAlchemy - JWT (JSON Web Token) - SQLite -
Uvicorn

Frontend: - (Completar según implementación: React, Vue, HTML + JS,
etc.)

Base de Datos: - SQLite (configurable a PostgreSQL)

------------------------------------------------------------------------

INSTRUCCIONES PARA EJECUTAR

1)  Clonar el repositorio

git clone cd sistema-inventario

2)  Crear entorno virtual

python -m venv venv venv

3)  Instalar dependencias

pip install -r requirements.txt

4)  Ejecutar el servidor

uvicorn app.main:app –reload

5)  Abrir documentación interactiva

http://127.0.0.1:8000/docs

------------------------------------------------------------------------

AUTENTICACIÓN

La API utiliza JWT.

1)  Hacer login en: POST /api/auth/login

2)  Copiar el access_token.

3)  Usar el header: Authorization: Bearer

------------------------------------------------------------------------

ROLES

OWNER: - Puede crear productos - Puede actualizar inventario

EMPLOYEE: - Puede consultar información - No puede realizar acciones
restringidas

------------------------------------------------------------------------

FUNCIONALIDADES IMPLEMENTADAS

-   Registro y autenticación de usuarios
-   Autorización basada en roles
-   CRUD de productos
-   Inventario por almacén
-   Registro automático de movimientos (IN / OUT)
-   Validación para evitar stock negativo
-   Historial de movimientos con paginación
-   Documentación automática con Swagger

------------------------------------------------------------------------

ARQUITECTURA DEL BACKEND

app/ ├── models/ ├── schemas/ ├── routes/ ├── dependencies.py ├──
database.py └── main.py

Separación clara de responsabilidades: - Models: persistencia - Schemas:
validación - Routes: endpoints - Dependencies: seguridad

------------------------------------------------------------------------

PREGUNTAS TÉCNICAS

1)  ¿Qué framework/librería elegiste y por qué?

Elegí FastAPI por su alto rendimiento y documentación automática.
Utilicé SQLAlchemy como ORM por su robustez y control del modelo de
datos. SQLite fue elegido por simplicidad para ejecución local.

2)  ¿Qué arquitectura usaste en el backend y por qué?

Usé una arquitectura modular por capas (models, schemas, routes y
dependencies) para separar responsabilidades, facilitar mantenimiento y
permitir escalabilidad.

3)  ¿Qué fue lo más complicado de implementar?

La actualización de inventario con validación para evitar stock
negativo, registro automático de movimientos y control de permisos por
rol.

4)  ¿Qué mejorarías con más tiempo?

-   Tests automatizados (pytest)
-   Dockerización
-   PostgreSQL en lugar de SQLite
-   Refresh tokens
-   Mejor manejo de errores
-   Logs estructurados

------------------------------------------------------------------------

COMMITS SEMÁNTICOS

-   feat: nueva funcionalidad
-   fix: corrección de errores
-   refactor: mejora interna
-   docs: documentación
-   chore: tareas menores

------------------------------------------------------------------------

OBJETIVO DEL PROYECTO

Demostrar diseño de APIs REST, autenticación y autorización, modelado de
base de datos, lógica de negocio real y estructura escalable.
