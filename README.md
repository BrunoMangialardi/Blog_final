# Blog Final - Proyecto Django

## Descripción

Este proyecto consiste en el desarrollo de un blog web utilizando Python y Django.

La aplicación permite a los usuarios registrarse, iniciar sesión, crear publicaciones, compartir imágenes y administrar su propio perfil.

El objetivo es implementar las principales funcionalidades de un sistema de gestión de contenidos (CRUD), junto con un sistema de autenticación y permisos.

## Tecnologías utilizadas

- Python 3.14
- Django 6.1.3
- SQLite3
- Pillow
- HTML
- Python-dotenv

## Funcionalidades

### Publicaciones
- Listar todas las publicaciones.
- Consultar el detalle de cada publicación.
- Crear nuevas publicaciones.
- Editar publicaciones propias.
- Eliminar publicaciones propias.
- Adjuntar imágenes a las publicaciones.

### Usuarios
- Registro de nuevos usuarios.
- Inicio de sesión.
- Cierre de sesión.
- Protección de páginas privadas.
- Restricción de edición y eliminación según el autor.

### Perfiles
- Visualización del perfil personal.
- Edición de biografía.
- Incorporación de un enlace web.
- Carga de una imagen de perfil (avatar).

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/BrunoMangialardi/Blog_final.git
cd Blog_final
```

Ingresar a la carpeta del proyecto.

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```
### 5. Configurar la clave secreta

Crear un archivo `.env` en la carpeta principal del proyecto y agregar:

DJANGO_SECRET_KEY=tu_clave_secreta

Reemplazar `tu_clave_secreta` por una clave generada localmente.

### 6. Aplicar las migraciones

```bash
python manage.py migrate
```

### 7. Crear un superusuario (opcional)

```bash
python manage.py createsuperuser
```

### 8. Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir el navegador en:

http://127.0.0.1:8000/

## Panel de administración

El panel administrativo de Django se encuentra disponible en:

http://127.0.0.1:8000/admin/

Para acceder es necesario contar con un superusuario.

## Estructura del proyecto

- `config/`: configuración principal del proyecto Django.
- `posts/`: aplicación encargada de las publicaciones.
- `accounts/`: aplicación encargada de los usuarios y perfiles.
- `media/`: archivos multimedia cargados durante la ejecución.
- `manage.py`: herramienta de administración de Django.
- `requirements.txt`: dependencias necesarias.
- `.gitignore`: archivos y carpetas excluidos del repositorio.

## Base de datos

El proyecto utiliza SQLite3 como sistema de gestión de base de datos.

Las migraciones permiten crear las tablas necesarias para el funcionamiento de la aplicación.

## Autor

Proyecto desarrollado como entrega final del curso de Python y Django.