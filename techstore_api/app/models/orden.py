# app/models/orden.py
from app import db
from datetime import datetime

class Orden(db.Model):
    __tablename__ = 'ordenes'

    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    total = db.Column(db.Numeric(10, 2), nullable=False)
    estado = db.Column(db.String(20), default='pendiente')  # pendiente, completada, cancelada
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    cliente = db.relationship('Cliente', back_populates='ordenes')
    detalles = db.relationship('DetalleOrden', back_populates='orden')

    def to_dict(self):
        return {
            "id": self.id,
            "cliente": self.cliente.nombre,
            "total": float(self.total),
            "estado": self.estado,
            "fecha": self.fecha.isoformat(),
            "productos": [d.to_dict() for d in self.detalles]
        }
