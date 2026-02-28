# app/routes/productos.py
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app import db
from app.models.producto import Producto
from app.models.categoria import Categoria

productos_bp = Blueprint('productos', __name__, url_prefix='/api')


# ─── CATEGORÍAS ─────────────────────────────────────────────────────────────

@productos_bp.route("/categorias/", methods=["POST"])
@jwt_required()
def crear_categoria():
    """
    Crea una nueva categoría (requiere token)
    ---
    tags:
      - Categorías
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            nombre: {type: string, example: "Laptops"}
            descripcion: {type: string, example: "Computadoras portátiles"}
    responses:
      201:
        description: Categoría creada
    """
    datos = request.get_json()
    if Categoria.query.filter_by(nombre=datos.get("nombre")).first():
        return jsonify({"error": "La categoría ya existe"}), 409

    cat = Categoria(nombre=datos["nombre"], descripcion=datos.get("descripcion"))
    db.session.add(cat)
    db.session.commit()
    return jsonify(cat.to_dict()), 201


@productos_bp.route("/categorias/", methods=["GET"])
def obtener_categorias():
    """
    Lista todas las categorías
    ---
    tags:
      - Categorías
    responses:
      200:
        description: Lista de categorías
    """
    categorias = Categoria.query.all()
    return jsonify([c.to_dict() for c in categorias]), 200


# ─── PRODUCTOS ──────────────────────────────────────────────────────────────

@productos_bp.route("/productos/", methods=["POST"])
@jwt_required()
def crear_producto():
    """
    Crea un nuevo producto (requiere token)
    ---
    tags:
      - Productos
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            sku: {type: string, example: "LAP-001"}
            nombre: {type: string, example: "Laptop Dell XPS 15"}
            descripcion: {type: string, example: "Laptop de alto rendimiento"}
            precio: {type: number, example: 25999.99}
            stock: {type: integer, example: 10}
            categoria_id: {type: integer, example: 1}
    responses:
      201:
        description: Producto creado
      409:
        description: SKU ya existe
    """
    datos = request.get_json()

    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400

    campos = ["sku", "nombre", "precio"]
    for campo in campos:
        if campo not in datos:
            return jsonify({"error": f"El campo '{campo}' es requerido"}), 400

    if Producto.query.filter_by(sku=datos["sku"]).first():
        return jsonify({"error": "El SKU ya existe"}), 409

    producto = Producto(
        sku=datos["sku"],
        nombre=datos["nombre"],
        descripcion=datos.get("descripcion"),
        precio=datos["precio"],
        stock=datos.get("stock", 0),
        categoria_id=datos.get("categoria_id")
    )
    db.session.add(producto)
    db.session.commit()
    return jsonify({"mensaje": "Producto creado", "producto": producto.to_dict()}), 201


@productos_bp.route("/productos/", methods=["GET"])
def obtener_productos():
    """
    Lista productos con filtros y búsqueda
    ---
    tags:
      - Productos
    parameters:
      - name: buscar
        in: query
        type: string
        description: Buscar por nombre
      - name: categoria_id
        in: query
        type: integer
        description: Filtrar por categoría
      - name: precio_min
        in: query
        type: number
      - name: precio_max
        in: query
        type: number
      - name: pagina
        in: query
        type: integer
        default: 1
      - name: por_pagina
        in: query
        type: integer
        default: 10
    responses:
      200:
        description: Lista paginada de productos
    """
    buscar = request.args.get("buscar")
    categoria_id = request.args.get("categoria_id", type=int)
    precio_min = request.args.get("precio_min", type=float)
    precio_max = request.args.get("precio_max", type=float)
    pagina = request.args.get("pagina", 1, type=int)
    por_pagina = request.args.get("por_pagina", 10, type=int)

    query = Producto.query.filter_by(activo=True)

    # Búsqueda por nombre
    if buscar:
        query = query.filter(Producto.nombre.ilike(f"%{buscar}%"))

    # Filtro por categoría
    if categoria_id:
        query = query.filter_by(categoria_id=categoria_id)

    # Filtro por precio
    if precio_min is not None:
        query = query.filter(Producto.precio >= precio_min)
    if precio_max is not None:
        query = query.filter(Producto.precio <= precio_max)

    paginacion = query.paginate(page=pagina, per_page=por_pagina, error_out=False)

    return jsonify({
        "total": paginacion.total,
        "paginas": paginacion.pages,
        "pagina_actual": pagina,
        "productos": [p.to_dict() for p in paginacion.items]
    }), 200


@productos_bp.route("/productos/<int:id>", methods=["GET"])
def obtener_producto(id):
    """
    Obtiene un producto por ID
    ---
    tags:
      - Productos
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Producto encontrado
      404:
        description: Producto no encontrado
    """
    producto = Producto.query.get_or_404(id, description="Producto no encontrado")
    return jsonify(producto.to_dict()), 200


@productos_bp.route("/productos/<int:id>", methods=["PUT"])
@jwt_required()
def actualizar_producto(id):
    """
    Actualiza un producto (requiere token)
    ---
    tags:
      - Productos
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
            nombre: {type: string}
            descripcion: {type: string}
            precio: {type: number}
            stock: {type: integer}
            categoria_id: {type: integer}
    responses:
      200:
        description: Producto actualizado
    """
    producto = Producto.query.get_or_404(id)
    datos = request.get_json()

    if "nombre" in datos:
        producto.nombre = datos["nombre"]
    if "descripcion" in datos:
        producto.descripcion = datos["descripcion"]
    if "precio" in datos:
        producto.precio = datos["precio"]
    if "stock" in datos:
        producto.stock = datos["stock"]
    if "categoria_id" in datos:
        producto.categoria_id = datos["categoria_id"]

    db.session.commit()
    return jsonify({"mensaje": "Producto actualizado", "producto": producto.to_dict()}), 200


@productos_bp.route("/productos/<int:id>", methods=["DELETE"])
@jwt_required()
def eliminar_producto(id):
    """
    Desactiva un producto - borrado lógico (requiere token)
    ---
    tags:
      - Productos
    security:
      - Bearer: []
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Producto desactivado
    """
    producto = Producto.query.get_or_404(id)
    producto.activo = False
    db.session.commit()
    return jsonify({"mensaje": f"Producto '{producto.nombre}' desactivado"}), 200
