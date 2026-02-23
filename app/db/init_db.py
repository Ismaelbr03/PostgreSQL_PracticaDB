from sqlmodel import SQLModel
from .session import engine
from models.tables import Proveedor, Tienda, Producto, TiendaProducto

def init_db():
    """
    Crea todas las tablas en la base de datos segun los modelos ORM.
    Se puede ejecutar al inicio de la app.
    """
    SQLModel.metadata.create_all(engine)