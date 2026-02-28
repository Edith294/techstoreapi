# app/routes/reportes.py
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app import db
from app.models.orden import Orden
from app.models.producto import Producto
from app.models.detalle_orden import DetalleOrden
from app.models.cliente import Cliente
from sqlalchemy import func, extract
from datetime import datetime

reportes_bp = Blueprint('reportes', __name__, url_prefix='/api/reportes')


@reportes_bp.route("/ventas", methods=["GET"])
@jwt_required()
def reporte_ventas():
    """
    Reporte de ventas por mes (requiere token)
    ---
    tags:
      - Reportes
    security:
      - Bearer: []
    parameters:
      - name: mes
        in: query
        type: integer
        description: Mes (1-12). Por defecto el mes actual.
      - name: anio
        in: query
        type: integer
        description: Año. Por defecto el año actual.
    responses:
      200:
        description: Reporte con estadísticas y top productos
    """
    mes = request.args.get("mes", datetime.now().month, type=int)
    anio = request.args.get("anio", datetime.now().year, type=int)

    # Estadísticas generales del período
    resultado = db.session.query(
        func.count(Orden.id).label("total_ordenes"),
        func.sum(Orden.total).label("ingresos_totales"),
        func.avg(Orden.total).label("ticket_promedio")
    ).filter(
        extract("month", Orden.fecha) == mes,
        extract("year", Orden.fecha) == anio,
        Orden.estado != "cancelada"
    ).first()

    # Top 5 productos más vendidos
    top_productos = db.session.query(
        Producto.nombre,
        func.sum(DetalleOrden.cantidad).label("unidades"),
        func.sum(DetalleOrden.cantidad * DetalleOrden.precio_unitario).label("revenue")
    ).join(DetalleOrden).join(Orden).filter(
        extract("month", Orden.fecha) == mes,
        extract("year", Orden.fecha) == anio,
        Orden.estado != "cancelada"
    ).group_by(Producto.nombre).order_by(
        func.sum(DetalleOrden.cantidad).desc()
    ).limit(5).all()

    # Clientes que más compraron
    top_clientes = db.session.query(
        Cliente.nombre,
        func.count(Orden.id).label("total_ordenes"),
        func.sum(Orden.total).label("total_gastado")
    ).join(Orden).filter(
        extract("month", Orden.fecha) == mes,
        extract("year", Orden.fecha) == anio,
        Orden.estado != "cancelada"
    ).group_by(Cliente.nombre).order_by(
        func.sum(Orden.total).desc()
    ).limit(5).all()

    return jsonify({
        "periodo": f"{mes}/{anio}",
        "resumen": {
            "total_ordenes": resultado.total_ordenes or 0,
            "ingresos_totales": float(resultado.ingresos_totales or 0),
            "ticket_promedio": round(float(resultado.ticket_promedio or 0), 2)
        },
        "top_productos": [
            {
                "producto": p.nombre,
                "unidades_vendidas": int(p.unidades),
                "revenue": float(p.revenue)
            }
            for p in top_productos
        ],
        "top_clientes": [
            {
                "cliente": c.nombre,
                "ordenes": int(c.total_ordenes),
                "total_gastado": float(c.total_gastado)
            }
            for c in top_clientes
        ]
    }), 200


@reportes_bp.route("/inventario", methods=["GET"])
@jwt_required()
def reporte_inventario():
    """
    Reporte de inventario - productos con bajo stock (requiere token)
    ---
    tags:
      - Reportes
    security:
      - Bearer: []
    parameters:
      - name: stock_minimo
        in: query
        type: integer
        default: 5
        description: Umbral de stock bajo
    responses:
      200:
        description: Productos con stock bajo
    """
    stock_minimo = request.args.get("stock_minimo", 5, type=int)

    productos_bajo_stock = Producto.query.filter(
        Producto.stock <= stock_minimo,
        Producto.activo == True
    ).order_by(Producto.stock.asc()).all()

    return jsonify({
        "umbral_stock": stock_minimo,
        "total_productos_alerta": len(productos_bajo_stock),
        "productos": [p.to_dict() for p in productos_bajo_stock]
    }), 200
