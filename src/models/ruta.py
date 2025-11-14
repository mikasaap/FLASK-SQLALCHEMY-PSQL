from .. import db
from ..models.nodo_ruta import nodo_ruta    
from geoalchemy2 import Geometry
from datetime import datetime

class Ruta(db.Model):
    __tablename__ = 'rutas_cableado'
    
    id_ruta = db.Column(db.Integer, primary_key=True)
    nombre_ruta = db.Column(db.String(100), nullable=False)
    tipo_cable = db.Column(db.String(50), nullable=False)  # Fibra, Cobre, Coaxial
    
    # Geometría espacial (LINESTRING en WGS84)
    geom = db.Column(Geometry('LINESTRING', srid=4326), nullable=True)
    
    longitud_km = db.Column(db.Numeric(10, 2))
    estado = db.Column(db.String(30), default='Operativo')
    fecha_instalacion = db.Column(db.Date, default=datetime.now())
    
    # Claves foráneas
    #origen_nodo_id = db.Column(db.Integer, db.ForeignKey('nodos.id_nodo'))
    #destino_nodo_id = db.Column(db.Integer, db.ForeignKey('nodos.id_nodo'))
    
   #relaciones 1 a muchos con Nodo
    nodos = db.relationship('Nodo', secondary= nodo_ruta, back_populates='rutas')
    
    def __repr__(self):
        return f'<Ruta {self.nombre_ruta}>'