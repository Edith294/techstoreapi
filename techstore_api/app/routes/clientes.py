# app/routes/clientes.py
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app import db
from app.models.cliente import Cliente

clientes_bp = Blueprint('clientes', __name__, url_prefix='/api/clientes')


@clientes_bp.route("/", methods=["POST"])
@jwt_required()
def crear_cliente():
    """
    Crea un nuevo cliente (requiere token)
    ---
    tags:
      - Clientes
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            nombre: {type: string, example: "Juan Pérez"}
            email: {type: string, example: "juan@email.com"}
            telefono: {type: string, example: "4771234567"}
            direccion: {type: string, example: "Calle Falsa 123, León GTO"}
    responses:
      201:
        description: Cliente creado
      409:
        description: Email ya registrado
    """
    datos = request.get_json()

    if Cliente.query.filter_by(email=datos.get("email")).first():
        return jsonify({"error": "El email ya está registrado"}), 409

    cliente = Cliente(
        nombre=datos["nombre"],
        email=datos["email"],
        telefono=datos.get("telefono"),
        direccion=datos.get("direccion")
    )
    db.session.add(cliente)
    db.session.commit()
    return jsonify({"mensaje": "Cliente creado", "cliente": cliente.to_dict()}), 201


@clientes_bp.route("/", methods=["GET"])
@jwt_required()
def obtener_clientes():
    """
    Lista todos los clientes (requiere token)
    ---
    tags:
      - Clientes
    security:
      - Bearer: []
    responses:
      200:
        description: Lista de clientes
    """
    clientes = Cliente.query.filter_by(activo=True).all()
    return jsonify([c.to_dict() for c in clientes]), 200


@clientes_bp.route("/<int:id>", methods=["GET"])
@jwt_required()
def obtener_cliente(id):
    """
    Obtiene un cliente por ID con historial de compras (requiere token)
    ---
    tags:
      - Clientes
    security:
      - Bearer: []
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Cliente con historial de órdenes
    """
    cliente = Cliente.query.get_or_404(id, description="Cliente no encontrado")
    datos = cliente.to_dict()
    datos["historial_ordenes"] = [o.to_dict() for o in cliente.ordenes]
    return jsonify(datos), 200


@clientes_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def actualizar_cliente(id):
    """
    Actualiza datos de un cliente (requiere token)
    ---
    tags:
      - Clientes
    security:
      - Bearer: []
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Cliente actualizado
    """
    cliente = Cliente.query.get_or_404(id)
    datos = request.get_json()

    if "nombre" in datos:
        cliente.nombre = datos["nombre"]
    if "telefono" in datos:
        cliente.telefono = datos["telefono"]
    if "direccion" in datos:
        cliente.direccion = datos["direccion"]

    db.session.commit()
    return jsonify({"mensaje": "Cliente actualizado", "cliente": cliente.to_dict()}), 200


@clientes_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def eliminar_cliente(id):
    """
    Desactiva un cliente - borrado lógico (requiere token)
    ---
    tags:
      - Clientes
    security:
      - Bearer: []
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Cliente desactivado
    """
    cliente = Cliente.query.get_or_404(id)
    cliente.activo = False
    db.session.commit()
    return jsonify({"mensaje": f"Cliente '{cliente.nombre}' desactivado"}), 200
