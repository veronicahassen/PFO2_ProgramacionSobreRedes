import requests
import json

BASE_URL = 'http://localhost:5000'

def test_registro():
    print("=== Probando Registro ===")
    data = {"usuario": "testuser", "contraseña": "1234"}
    
    response = requests.post(f'{BASE_URL}/registro', json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_login():
    print("=== Probando Login ===")
    data = {"usuario": "testuser", "contraseña": "1234"}
    
    response = requests.post(f'{BASE_URL}/login', json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_tareas():
    print("=== Probando Tareas ===")
    response = requests.get(f'{BASE_URL}/tareas')
    print(f"Status: {response.status_code}")
    print("HTML recibido correctamente" if response.status_code == 200 else "Error")
    print()

if __name__ == '__main__':
    try:
        test_registro()
        test_login()
        test_tareas()
    except requests.exceptions.ConnectionError:
        print("Error: No se puede conectar al servidor. Asegúrate de que esté ejecutándose.")