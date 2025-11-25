from flask import Flask, render_template, request, jsonify
import mysql.connector
from mysql.connector import Error
import google.generativeai as genai

app = Flask(__name__)

# Configuración de Gemini
genai.configure(api_key="AIzaSyCUtRd8Wm0k5F9M3ZY-EcWbOH1ytc7zd5Q")
model = genai.GenerativeModel('gemini-2.0-flash')

def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='gestioninventario'
        )
        return conexion
    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
        return None

def obtener_proveedores():
    conexion = conectar_bd()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Proveedores")
        proveedores = cursor.fetchall()
        return proveedores
    except Error as e:
        print(f"Error al consultar proveedores: {e}")
        return []
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()

def obtener_clientes():
    conexion = conectar_bd()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Clientes")
        clientes = cursor.fetchall()
        return clientes
    except Error as e:
        print(f"Error al consultar clientes: {e}")
        return []
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()

def obtener_categorias_de_productos():
    conexion = conectar_bd()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM categorias")
        categorias = cursor.fetchall()
        return categorias
    except Error as e:
        print(f"Error al consultar categorias: {e}")
        return []
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()

def obtener_devoluciones_de_productos():
    conexion = conectar_bd()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM devoluciones")
        devoluciones = cursor.fetchall()
        return devoluciones
    except Error as e:
        print(f"Error al consultar devoluciones: {e}")
        return []
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()

def obtener_pedidos_de_productos():
    conexion = conectar_bd()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM pedidos")
        pedidos = cursor.fetchall()
        return pedidos
    except Error as e:
        print(f"Error al consultar pedidos: {e}")
        return []
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()

def obtener_productos():
    conexion = conectar_bd()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()
        return productos
    except Error as e:
        print(f"Error al consultar pedidos: {e}")
        return []
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()

def obtener_ventas():
    conexion = conectar_bd()
    if conexion is None:
        return []
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM ventas")
        ventas = cursor.fetchall()
        return ventas
    except Error as e:
        print(f"Error al consultar pedidos: {e}")
        return []
    finally:
        if conexion.is_connected():
            cursor.close()
            conexion.close()
@app.route('/')

def template():
    return render_template("form.html")

@app.route('/usuario', methods=['POST'])

def usuario():
    data = request.get_json()
    mensaje_chat = data.get('mensaje', '')

    como_responder = """
    Instrucciones para responder:
    1. Cuando te saluden, responde el saludo de manera cortés y amigable, con emojis.
    2. Mantén tus respuestas concisas y profesionales.
    3. Si te preguntan por proveedores, clientes, categorias, devoluciones, pedidos, productos, o ventas consulta la información de proveedores, clientes, categorias, o devoluciones disponible en "contexto_proveedores, contexto_clientes o contexto_categorias_de_productos,
        contexto_devoluciones_de_productos, contexto_pedidos_de_productos, contexto_de_productos, contexto_de_ventas".
    4. Contesta solo lo que te pidan, no agreges mas información.
    5. Para Información de cuaquier contexto no muestres los ID
    """

    def chat_with_gemini(prompt, contexto_proveedores, contexto_clientes, contexto_categorias_de_productos, contexto_devoluciones_de_productos, 
                         contexto_pedidos_de_productos, contexto_de_productos, contexto_de_ventas):
        full_prompt = f"""
        Responder siguiendo las instrucciones proporcionadas:
        {como_responder}

        Contexto de proveedores disponibles:
        {contexto_proveedores}

        Contexto de Clientes disponibles:
        {contexto_clientes}

        Contexto de Categorias de productos disponibles:
        {contexto_categorias_de_productos}

        Contexto de Categorias de productos disponibles:
        {contexto_devoluciones_de_productos}

        Contexto de Categorias de productos disponibles:
        {contexto_pedidos_de_productos}

        Contexto de Categorias de productos disponibles:
        {contexto_de_productos}

        Contexto de Categorias de productos disponibles:
        {contexto_de_ventas}
        
        Pregunta del usuario: {prompt}
        """
        response = model.generate_content(full_prompt)
        return response.text
    
    proveedores = obtener_proveedores()
    if not proveedores:
        contexto_clientes = "No hay proveedores registrados en el sistema."
    else:
        contexto_proveedores = "\n".join([
            f"Proveedor ID: {p['codigo_proveedor']}, Nombre: {p['nombre']}, NIT: {p['nit']}, "
            f"Teléfono: {p['telefono']}, Email: {p['email']}, Estado: {p['estado']}"
            for p in proveedores
        ])

    clientes = obtener_clientes()
    if not clientes:
        contexto_clientes = "No hay clientes registrados en el sistema."
    else:
        contexto_clientes = "\n".join([
            f"Cliente ID: {cl['codigo_cliente']}, Nombre: {cl['nombre']}, NIT: {cl['nit']}, Dirección: {cl['direccion']}, "
            f"Teléfono: {cl['telefono']}, Email: {cl['email']}, Fecha de Registro: {cl['fecha_registro']}, "
            f"Tipo de Cliente: {cl['tipo_cliente']}, Estado: {cl['estado']}"
            for cl in clientes
        ])

    categorias = obtener_categorias_de_productos()
    if not categorias:
        contexto_categorias_de_productos = "No hay categorias registradas en el sistema."
    else:
        contexto_categorias_de_productos = "\n".join([
            f"Categoria ID: {cat['codigo_categoria']}, Nombre Categoria: {cat['nombre']}, Descripcion Categoria: {cat['descripcion']}"
            for cat in categorias
        ])

    devoluciones = obtener_devoluciones_de_productos()
    if not devoluciones:
        contexto_devoluciones_de_productos = "No hay Devoluciones registradas en el sistema."
    else:
        contexto_devoluciones_de_productos = "\n".join([
            f"Devolucion ID: {dev['codigo_devolucion']}, Codigo Venta: {dev['codigo_venta']}, Codigo Prodcuto: {dev['codigo_producto']}, Cantidad: {dev['cantidad']}, Motivo: {dev['motivo']}, Monto Devuelto: {dev['monto_devuelto']}, Fecha Devolucion: {dev['fecha_devolucion']}, Fecha Registro: {dev['fecha_registro']}, Estado: {dev['estado']}, Nombre Cliente: {dev['nombre_cliente']}, Nombre Producto: {dev['nombre_producto']}, Observaciones: {dev['observaciones']} "
            for dev in devoluciones
        ])
        
    pedidos = obtener_pedidos_de_productos()
    if not pedidos:
        contexto_pedidos_de_productos = "No hay pedidos registrados en el sistema."
    else:
        contexto_pedidos_de_productos = "\n".join([
            f"Pedido ID: {ped['codigo_pedido']}, Codigo cliente: {ped['codigo_cliente']}, Codigo Prodcuto: {ped['codigo_producto']}, Cantidad: {ped['cantidad']}, Precio unitario: {ped['precio_unitario']}, Monto total: {ped['monto_total']}, Fecha pedido: {ped['fecha_pedido']}, Fecha entrega: {ped['fecha_entrega']}, Estado: {ped['estado']}, Observaciones: {ped['observaciones']}, Nombre Cliente: {ped['nombre_cliente']}, Nombre Producto: {ped['nombre_producto']} "
            for ped in pedidos
        ])

    productos = obtener_productos()
    if not productos:
        contexto_de_productos = "No hay productos registrados en el sistema."
    else:
        contexto_de_productos = "\n".join([
            f"Producto ID: {pro['codigo_producto']}, Nombre: {pro['nombre']}, Descripcion: {pro['descripcion']}, Precio: {pro['precio']}, Precio Mayorista: {pro['precio_mayorista']}, Costo: {pro['costo']}, Stock: {pro['stock']}, Stock Minimo: {pro['stock_minimo']}, Codigo Categoria: {pro['codigo_categoria']}, Estado: {pro['estado']}, Codigo Proveedor: {pro['codigo_proveedor']}, Fecha Creacion: {pro['fecha_creacion']}, Fecha Actualizacion: {pro['fecha_actualizacion']}, Nombre proveedor: {pro['nombre_proveedor']}, Nombre Categotia: {pro['nombre_categoria']} "
            for pro in productos
        ])

    ventas = obtener_ventas()
    if not ventas:
        contexto_de_ventas = "No hay productos registrados en el sistema."
    else:
        contexto_de_ventas = "\n".join([
            f"Venta ID: {ven['codigo_venta']}, Codigo Cliente: {ven['codigo_cliente']}, Codigo Producto: {ven['codigo_producto']}, Cantidad: {ven['cantidad']}, Precio Unitario: {ven['precio_unitario']}, Monto total: {ven['monto_total']}, Fecha Venta: {ven['fecha_venta']}, Tipo Pago: {ven['tipo_pago']}, Estado Pago: {ven['estado_pago']}, Nombre cliente: {ven['nombre_cliente']}, Nombre Producto: {ven['nombre_producto']} "
            for ven in ventas
        ])
    # Respuestas del chatbot
    if  contexto_proveedores or contexto_clientes or contexto_categorias_de_productos or contexto_devoluciones_de_productos or contexto_pedidos_de_productos or contexto_de_productos or contexto_de_ventas:
        respuesta_chatbot = chat_with_gemini(mensaje_chat, contexto_proveedores, contexto_clientes, contexto_categorias_de_productos, contexto_devoluciones_de_productos,
                                             contexto_pedidos_de_productos, contexto_de_productos, contexto_de_ventas)
    else:
        respuesta_chatbot = "Servicio no disponible. No se pudo cargar la información de productos o proveedores."

    # Enviar la respuesta al frontend
    return jsonify({'mensaje': respuesta_chatbot})

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)