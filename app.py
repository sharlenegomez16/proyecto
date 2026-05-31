from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


MENU = {
    1: {"nombre": "Pupusas Revueltas", "precio": 1.00},
    2: {"nombre": "Tamal de Elote", "precio": 1.25},
    3: {"nombre": "Yuca Frita", "precio": 3.50},
    4: {"nombre": "Sopa de Res", "precio": 4.50},
    5: {"nombre": "Ceviche Mixto", "precio": 6.00},
    6: {"nombre": "Pollo Encebollado", "precio": 5.50},
    7: {"nombre": "Lomo Entomatado", "precio": 7.00},
    8: {"nombre": "Horchata de Morro", "precio": 1.50},
    9: {"nombre": "Cebada", "precio": 1.25},
    10: {"nombre": "Café de Palo", "precio": 0.75},
    11: {"nombre": "Flan de Vainilla", "precio": 2.00},
    12: {"nombre": "Quesadilla", "precio": 1.50}
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/pedido', methods=['POST'])
def procesar_pedido():
    data = request.json
    items_detalle = []
    subtotal = 0
    
    for item in data.get('items', []):
        p = MENU.get(int(item['id']))
        if p:
            st = p['precio'] * item['cantidad']
            subtotal += st
            items_detalle.append({"nombre": p['nombre'], "cant": item['cantidad'], "st": round(st, 2)})

    iva = subtotal * 0.13
    total = subtotal + iva
    
    return jsonify({
        "cliente": data.get('cliente', 'Consumidor Final'),
        "mesa": data.get('mesa', '1'),
        "metodo": data.get('metodo', 'Efectivo'),
        "items": items_detalle,
        "subtotal": round(subtotal, 2),
        "iva": round(iva, 2),
        "total": round(total, 2)
    })

if __name__ == '__main__':
    app.run(debug=True)