from flask import Flask, request, jsonify, render_template_string, render_template
import sqlite3
import hashlib


app = Flask(__name__)

DB_NAME = 'tareas.db'

def init_db():
    """Inicializa la base de datos con las tablas necesarias"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Tabla de usuarios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT UNIQUE NOT NULL,
            contraseña_hash TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

def hash_password(password):
    """Hashea la contraseña usando SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_user(usuario, contraseña):
    """Verifica las credenciales del usuario"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT contraseña_hash FROM usuarios WHERE usuario = ?', (usuario,))
    result = cursor.fetchone()
    conn.close()
    
    if result and result[0] == hash_password(contraseña):
        return True
    return False

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/registro-form')
def registro_form():
    """Formulario de registro"""
    return render_template('registro.html')

@app.route('/login-form')
def login_form():
    """Formulario de login"""
    return render_template('login.html')

@app.route('/registro', methods=['POST'])
def registro():
    """Endpoint para registrar nuevos usuarios"""
    data = request.get_json()
    
    if not data or 'usuario' not in data or 'contraseña' not in data:
        return jsonify({'error': 'Usuario y contraseña requeridos'}), 400
    
    usuario = data['usuario']
    contraseña = data['contraseña']
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute('INSERT INTO usuarios (usuario, contraseña_hash) VALUES (?, ?)',
                    (usuario, hash_password(contraseña)))
        conn.commit()
        conn.close()
        return jsonify({'mensaje': 'Usuario registrado exitosamente'}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'error': 'El usuario ya existe'}), 409

@app.route('/login', methods=['POST'])
def login():
    """Endpoint para iniciar sesión"""
    data = request.get_json()
    
    if not data or 'usuario' not in data or 'contraseña' not in data:
        return jsonify({'error': 'Usuario y contraseña requeridos'}), 400
    
    usuario = data['usuario']
    contraseña = data['contraseña']
    
    if verify_user(usuario, contraseña):
        return jsonify({'mensaje': 'Inicio de sesión exitoso'}), 200
    else:
        return jsonify({'error': 'Credenciales inválidas'}), 401

@app.route('/tareas', methods=['GET'])
def tareas():
    """Endpoint que muestra HTML de bienvenida"""
    html_template = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Tareas - PFO2</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #333; text-align: center; }
            .info { background: #e8f5e8; padding: 20px; border-radius: 5px; border-left: 4px solid #28a745; }
            .links { text-align: center; margin: 20px 0; }
            .links a { margin: 0 10px; color: #007bff; text-decoration: none; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎉 ¡Bienvenido al Sistema de Tareas!</h1>
            <div class="info">
                <h3>Acceso Exitoso</h3>
                <p>Has accedido correctamente al sistema de gestión de tareas.</p>
                <h4>API Endpoints disponibles:</h4>
                <ul>
                    <li><strong>POST /registro</strong> - Registrar nuevo usuario</li>
                    <li><strong>POST /login</strong> - Iniciar sesión</li>
                    <li><strong>GET /tareas</strong> - Esta página de bienvenida</li>
                </ul>
                <p><em>Sistema desarrollado con Flask y SQLite para PFO2.</em></p>
            </div>
            <div class="links">
                <a href="/">← Volver al inicio</a> | 
                <a href="/registro-form">Registrar otro usuario</a>
            </div>
        </div>
    </body>
    </html>
    '''
    return render_template_string(html_template)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)