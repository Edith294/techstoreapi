# app/models/detalle_orden.py
from app import db

class DetalleOrden(db.Model):
    __tablename__ = 'detalle_ordenes'

    id = db.Column(db.Integer, primary_key=True)
    orden_id = db.Column(db.Integer, db.ForeignKey('ordenes.id'), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)

    orden = db.relationship('Orden', back_populates='detalles')
    producto = db.relationship('Producto', back_populates='detalles')

    def to_dict(self):
        return {
            "producto": self.producto.nombre,
            "sku": self.producto.sku,
            "cantidad": self.cantidad,
            "precio_unitario": float(self.precio_unitario),
            "subtotal": float(self.precio_unitario) * self.cantidad
        }
