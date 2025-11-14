from flask import Blueprint, jsonify

# Crear Blueprint principal
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Ruta principal"""
    return jsonify({
        'message': 'Hello World!',
        'status': 'ok',
        'version': '1.0.0'
    })


@main_bp.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'database': 'connected'
    }), 200


@main_bp.route('/api/test')
def test():
    """Endpoint de prueba"""
    return jsonify({
        'message': 'API funcionando correctamente'
    })

@main_bp.route('/api/nodos')
def get_nodos():
    """Endpoint para obtener todos los nodos"""
    from ..models.nodo import Nodo
    nodos = Nodo.query.all()
    nodos_data = [{
        'id_nodo': nodo.id_nodo,
        'nombre': nodo.nombre,
        'tipo': nodo.tipo,
        'direccion': nodo.direccion,
        'capacidad_mbps': nodo.capacidad_mbps,
        'estado': nodo.estado,
        'fecha_instalacion': nodo.fecha_instalacion.isoformat()
    } for nodo in nodos]
    
    return jsonify(nodos_data)

@main_bp.route('/api/rutas')
def get_rutas():
    """Endpoint para obtener todas las rutas de cableado"""
    from ..models.ruta import Ruta
    rutas = Ruta.query.all()
    rutas_data = [{
        'id_ruta': ruta.id_ruta,
        'nombre_ruta': ruta.nombre_ruta,
        'tipo_cable': ruta.tipo_cable,
        'longitud_km': float(ruta.longitud_km) if ruta.longitud_km else None,
        'estado': ruta.estado,
        'fecha_instalacion': ruta.fecha_instalacion.isoformat(),
        'origen_nodo_id': ruta.origen_nodo_id,
        'destino_nodo_id': ruta.destino_nodo_id
    } for ruta in rutas]
    
    return jsonify(rutas_data)