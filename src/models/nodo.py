from  .. import db
from ..models.nodo_ruta import nodo_ruta
from geoalchemy2 import Geometry
from datetime import datetime

class Nodo(db.Model):
    __tablename__ = 'nodos'
    
    id_nodo = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # OLT, Router, Splitter
    
    # Geometría espacial (POINT en WGS84)
    geom = db.Column(Geometry('POINT', srid=4326), nullable=True)
    
    direccion = db.Column(db.Text)
    capacidad_mbps = db.Column(db.Integer)
    estado = db.Column(db.String(20), default='Activo')
    fecha_instalacion = db.Column(db.Date, default=datetime.now())
    
    #Relaciones 1 a muchos con Ruta
    rutas = db.relationship('Ruta', secondary= nodo_ruta, back_populates='nodos')
    def __repr__(self):
        return f'<Nodo {self.nombre}>'