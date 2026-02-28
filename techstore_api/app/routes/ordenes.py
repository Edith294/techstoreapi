# app/routes/ordenes.py
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app import db
from app.models.orden import Orden
from app.models.detalle_orden import DetalleOrden
from app.models.producto import Producto
from app.models.cliente import Cliente

ordenes_bp = Blueprint('ordenes', __name__, url_prefix='/api/ordenes')


@ordenes_bp.route("/", methods=["POST"])
@jwt_required()
def procesar_orden():
    """
    Procesa una nueva orden de compra (requiere token)
    ---
    tags:
      - Órdenes
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            cliente_id:
              type: integer
              example: 1
            productos:
              type: array
              items:
                properties:
                  producto_id: {type: integer, example: 1}
                  cantidad: {type: integer, example: 2}
    responses:
      201:
        description: Orden procesada exitosamente
      400:
        description: Stock insuficiente u otros errores
    """
    datos = request.get_json()

    if not datos or "cliente_id" not in datos or "productos" not in datos:
        return jsonify({"error": "Se requiere cliente_id y lista de productos"}), 400

    # Verificar que el cliente existe
    cliente = Cliente.query.get(datos["cliente_id"])
    if not cliente:
        return jsonify({"error": "Cliente no encontrado"}), 404

    total = 0
    detalles = []
    errores = []

    # Validar stock de cada producto ANTES de crear la orden
    for item in datos["productos"]:
        producto = Producto.query.get(item.get("producto_id"))

        if not producto:
            errores.append(f"Producto ID {item.get('producto_id')} no existe")
            continue

        if not producto.activo:
            errores.append(f"El producto '{producto.nombre}' no está disponible")
            continue

        if producto.stock < item["cantidad"]:
            errores.append(f"Stock insuficiente para '{producto.nombre}'. Disponible: {producto.stock}, solicitado: {item['cantidad']}")
            continue

        subtotal = float(producto.precio) * item["cantidad"]
        total += subtotal
        detalles.append({
            "producto": producto,
            "cantidad": item["cantidad"],
            "precio_unitario": float(producto.precio)
        })

    # Si hay errores, no procesar nada
    if errores:
        return jsonify({"error": "No se pudo procesar la orden", "detalles": errores}), 400

    # Crear la orden en una sola transacción atómica
    try:
        orden = Orden(cliente_id=datos["cliente_id"], total=total)
        db.session.add(orden)
        db.session.flush()  # Obtener el ID sin hacer commit todavía

        for d in detalles:
            detalle = DetalleOrden(
                orden_id=orden.id,
                producto_id=d["producto"].id,
                cantidad=d["cantidad"],
                precio_unitario=d["precio_unitario"]
            )
            db.session.add(detalle)
            # Reducir stock automáticamente
            d["producto"].stock -= d["cantidad"]

        db.session.commit()  # Confirmar TODO junto

        return jsonify({
            "mensaje": "✅ Orden procesada exitosamente",
            "orden_id": orden.id,
            "cliente": cliente.nombre,
            "total": total,
            "productos_comprados": len(detalles)
        }), 201

    except Exception as e:
        db.session.rollback()  # Si algo falla, deshacer TODO
        return jsonify({"error": "Error interno al procesar la orden", "detalle": str(e)}), 500


@ordenes_bp.route("/", methods=["GET"])
@jwt_required()
def obtener_ordenes():
    """
    Lista todas las órdenes (requiere token)
    ---
    tags:
      - Órdenes
    security:
      - Bearer: []
    parameters:
      - name: estado
        in: query
        type: string
        description: Filtrar por estado (pendiente, completada, cancelada)
    responses:
      200:
        description: Lista de órdenes
    """
    estado = request.args.get("estado")
    query = Orden.query
    if estado:
        query = query.filter_by(estado=estado)

    ordenes = query.order_by(Orden.fecha.desc()).all()
    return jsonify([o.to_dict() for o in ordenes]), 200


@ordenes_bp.route("/<int:id>", methods=["GET"])
@jwt_required()
def obtener_orden(id):
    """
    Obtiene el detalle de una orden específica (requiere token)
    ---
    tags:
      - Órdenes
    security:
      - Bearer: []
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Detalle de la orden
    """
    orden = Orden.query.get_or_404(id, description="Orden no encontrada")
    return jsonify(orden.to_dict()), 200


@ordenes_bp.route("/<int:id>/estado", methods=["PUT"])
@jwt_required()
def actualizar_estado(id):
    """
    Actualiza el estado de una orden (requiere token)
    ---
    tags:
      - Órdenes
    security:
      - Bearer: []
    parameters:
      - name: id
        in: path
        type: integer
        required: true
      - in: body
        name: body
        schema:
          properties:
            estado: {type: string, example: "completada"}
    responses:
      200:
        description: Estado actualizado
    """
    orden = Orden.query.get_or_404(id)
    datos = request.get_json()
    estados_validos = ["pendiente", "completada", "cancelada"]

    if datos.get("estado") not in estados_validos:
        return jsonify({"error": f"Estado inválido. Opciones: {estados_validos}"}), 400

    orden.estado = datos["estado"]
    db.session.commit()
    return jsonify({"mensaje": f"Orden {id} actualizada a '{orden.estado}'"}), 200
