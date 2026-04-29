import pytest
from fastapi.testclient import TestClient
import parte2

#CASOS DE PRUEBA

#C1. GET vacio (sin notificaciones)
#C2. POST con datos validos e email como canal
#C3. POST con datos validos y sms como canal
#C4. POST con un campo faltante 
#C5. POST con canal no soportado 
#C6. GET con notificaciones en el historial

#cliente de pruebas para realizar las solicitudes a la API
client = TestClient(parte2.app)

#fixture para limpiar el historial de notificaciones antes y despues de cada prueba
@pytest.fixture(autouse=True)
def clear_history():
    parte2.notification_history.clear()
    yield
    parte2.notification_history.clear()

#C1. GET vacio (sin notificaciones)
def test_get_empty_history():
    r = client.get("/notifications")
    print(f"\nStatus Code: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 200
    assert r.json() == {"data": []}

#C2. POST con datos validos e email como canal
def test_post_email_success():
    payload = {"userId": "123", "message": "hola de email", "channel": "email"}
    r = client.post("/notifications", json=payload)
    print(f"\nStatus Code: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 200
    assert r.json() == payload
    r2 = client.get("/notifications")
    assert r2.json() == {"data": [payload]}

#C3. POST con datos validos y sms como canal
def test_post_sms_success():
    payload = {"userId": "456", "message": "saludo desde SMS", "channel": "sms"}
    r = client.post("/notifications", json=payload)
    print(f"\nStatus Code: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 200
    assert r.json() == payload
    r2 = client.get("/notifications")
    assert r2.json() == {"data": [payload]}
    assert parte2.notification_history[-1] == payload

#C4. POST con un campo faltante (debe retornar error 422)
def test_post_missing_field():
    payload = {"userId": "789", "message": "no tengo canal"}
    r = client.post("/notifications", json=payload)
    print(f"\nStatus Code: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 422
    assert "channel" in r.json()["detail"][0]["loc"]

#C5. POST con canal no soportado (debe retornar error 422)
def test_post_unsupported_channel():
    payload = {"userId": "101", "message": "canal desconocido", "channel": "whatsapp"}
    r = client.post("/notifications", json=payload)
    print(f"\nStatus Code: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 422
    assert "channel" in r.json()["detail"][0]["loc"]

#C6. GET con notificaciones en el historial
def test_get_with_history():
    payload = {"userId": "111", "message": "notificacion en historial", "channel": "email"}
    client.post("/notifications", json=payload)
    r = client.get("/notifications")
    print(f"\nStatus Code: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 200
    assert r.json() == {"data": [payload]}

#Se muestran los resultados de las pruebas por la terminal al ejecutarlas con pytest, incluyendo el status code y la respuesta de cada solicitud.