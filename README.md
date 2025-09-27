# Sistema de Gestión de Tareas con API y Base de Datos

## Descripción
Sistema de gestión de tareas que implementa una API REST con autenticación básica y almacenamiento en SQLite. El sistema permite registro de usuarios, inicio de sesión y gestión de tareas.

## Características
- API REST con Flask
- Autenticación de usuarios con Basic Auth
- Base de datos SQLite con manejo de errores
- Contraseñas hasheadas por seguridad
- Protección contra XSS (Cross-Site Scripting)
- Manejo robusto de errores de red y base de datos
- Configuración segura mediante variables de entorno
- Endpoints para gestión de tareas

## Requisitos
- Python 3.8+
- Flask
- SQLite3
- Werkzeug (para hasheo de contraseñas)

## Instalación
1. Clonar el repositorio:
```bash
git clone https://github.com/veronicahassen/PFO2_ProgramacionSobreRedes
cd PFO2_ProgramacionSobreRedes
```
2. Crear y activar virtualenv:
```bash
python3 -m venv venv
source venv/bin/activate
```
3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Configuración
1. Copiar el archivo de configuración:
```bash
cp .env.example .env
```

2. Editar `.env` según tus necesidades:
```
FLASK_DEBUG=False
FLASK_HOST=127.0.0.1
FLASK_PORT=5000
```

## Uso
1. Iniciar el servidor:
```bash
python servidor.py
# El servidor escuchará en http://127.0.0.1:5000 por defecto
```

2. Abrir el cliente de consola (en otra terminal):
```bash
python cliente.py
```

3. Acceder a los endpoints:
- Registro: `POST /registro`
- Login: `POST /login`
- Tareas: `GET /tareas`

## Estructura de Endpoints

### POST /registro
```json
{
    "usuario": "nombre",
    "contraseña": "1234"
}
```

### POST /login
```json
{
    "usuario": "nombre",
    "contraseña": "1234"
}
```

### GET /tareas (usar basic auth):
```bash
curl -u juan:1234 http://127.0.0.1:5000/tareas
```

### Crear tarea
```bash
curl -u juan:1234 -X POST -H "Content-Type: application/json"
-d '{"titulo":"Comprar leche"}' http://127.0.0.1:5000/tareas
```

## Respuestas Conceptuales

### ¿Por qué hashear contraseñas?
El hasheo de contraseñas es fundamental para la seguridad porque:
- Protege la información sensible de los usuarios
- Evita el almacenamiento de contraseñas en texto plano
- Dificulta los ataques de fuerza bruta
- Cumple con las mejores prácticas de seguridad

### Ventajas de usar SQLite en este proyecto
- No requiere configuración de servidor
- Base de datos contenida en un solo archivo
- Ideal para aplicaciones pequeñas y medianas
- Excelente rendimiento para operaciones simples
- Fácil de implementar y mantener
- Portabilidad total

### Mejoras de Seguridad Implementadas
- **Protección XSS**: Escape de caracteres HTML en la salida
- **Manejo de errores**: Captura de excepciones de base de datos y red
- **Configuración segura**: Host por defecto en localhost (127.0.0.1)
- **Variables de entorno**: Configuración mediante archivos .env
- **Dependencias actualizadas**: Versiones sin vulnerabilidades conocidas
- **Validación de entrada**: Verificación de datos JSON requeridos

## Capturas de Pantalla
- Registro exitoso:

![Registro](templates/screenshots/newuser.PNG)

- Login y ver tareas, sin tareas aún:

![Registro](templates/screenshots/loginsintareas.PNG)

- Carga de tarea exitosa: 

![Carga Tarea](templates/screenshots/newtask.PNG)

![Carga Tarea](templates/screenshots/othertask.PNG)

- Página /tareas mostrando la lista de tareas:

![Tareas](templates/screenshots/vertareas.PNG)


## Licencia
[MIT](https://choosealicense.com/licenses/mit/)