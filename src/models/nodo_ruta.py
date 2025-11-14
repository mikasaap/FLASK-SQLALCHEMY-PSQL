from  .. import db

#
nodo_ruta=db.Table( 'nodo_ruta',
    id_origen=db.Column(db.Integer, db.ForeignKey('nodos.id_nodo'), primary_key=True),
    id_destino=db.Column(db.Integer, db.ForeignKey('nodos.id_nodo'), primary_key=True),
    id_ruta=db.Column(db.Integer, db.ForeignKey('rutas_cableado.id_ruta'), primary_key=True)
)

