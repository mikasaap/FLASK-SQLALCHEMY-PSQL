from src import create_app, db
from src.models.ruta import Ruta
from src.models.nodo import Nodo
app = create_app("development")
def insert_query():
    with app.app_context():
        r1=Ruta('Ruta Central El Alto','Fibra Optica',None,'Operativo','23/04/2024',None)
        n1=Nodo('Nodo Central - La Paz', 'OLT', 'Av. Mariscal Santa Cruz 123',10000.00,'Activo',None)
        n2=Nodo('Switch San Pedro','Switch', 'Plaza San Pedro',3000.00,'Activo','23/05/2024',None)

        r1.nodos.extend([n1,n2])
        db.session.add(r1)
        db.session.commit()
if __name__ == "__main__":
    insert_query()
    app.run()
