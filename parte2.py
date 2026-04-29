from abc import ABC, abstractmethod
from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

#app
app = FastAPI()

#Historial en memoria durante la ejecucion (lista de notificaciones)
notification_history = []

#Clases para la solicitud y respuesta de notificaciones, así como para los proveedores de notificaciones

#Clase para la solicitud de notificaciones, con validaciones de campos (json)
class NotificationRequest(BaseModel):
    userId: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)
    channel: Literal["email", "sms"]

#Clase para la respuesta de notificaciones, con los mismos campos que la solicitud (json)
class NotificationResponse(BaseModel):
    userId: str
    message: str
    channel: str

#Clases para los proveedores de notificaciones, con una clase abstracta
class NotificationProvider(ABC):
    @abstractmethod
    def send(self, notification: NotificationRequest) -> None:
        pass

#Clases concretas para cada canal de notificacion, implementando el metodo send de la clase abstracta
class EmailProvider(NotificationProvider):
    def send(self, notification: NotificationRequest) -> None:
        #Print en consola para simular el envio de la notificacion por email
        print(f"Enviando EMAIL a user {notification.userId}: {notification.message}")

class SmsProvider(NotificationProvider):
    def send(self, notification: NotificationRequest) -> None:
        #Print en consola para simular el envio de la notificacion por sms
        print(f"Enviando SMS a user {notification.userId}: {notification.message}")

#Fabrica para obtener el proveedor de notificaciones segun el canal especificado en la solicitud
class NotificationProviderFactory:
    @staticmethod
    def get_provider(channel: str) -> NotificationProvider:
        if channel == "email":
            return EmailProvider()
        if channel == "sms":
            return SmsProvider()
        raise ValueError("Canal no soportado")

#POST /notifications
@app.post("/notifications", response_model=NotificationResponse)
def create_notification(notification: NotificationRequest):
    try:
        provider = NotificationProviderFactory.get_provider(notification.channel)
        provider.send(notification)
        notification_data = {
            "userId": notification.userId,
            "message": notification.message,
            "channel": notification.channel,
        }
        notification_history.append(notification_data)
        return notification_data
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

#GET /notifications
@app.get("/notifications")
def get_notifications():
    return {"data": notification_history}
