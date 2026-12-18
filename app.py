from flask import Flask, render_template
from datetime import datetime



app = Flask(__name__)

PRODUCTOS = [
    {"id": 1, "nombre": "camiseta", "precio": 12.50, "categoria": "Ropa", "emoji": "👕"},
    {"id": 2, "nombre": "gorra", "precio": 8.00, "categoria": "Ropa", "emoji": "🧢"},
    {"id": 3, "nombre": "Taza", "precio": 10.50, "categoria": "Hogar", "emoji": "☕"},
    {"id": 4, "nombre": "Mochila", "precio": 25.00, "categoria": "Accesorios", "emoji": "🎒"},
    {"id": 5, "nombre": "Audifonos", "precio": 125.00, "categoria": "Accesorios", "emoji": "🎧"},   
]





@app.route("/")
def inicio():
    return render_template("index.html", productos=PRODUCTOS)





@app.route("/hora")
def hora():
    return f"<h1>La hora actual es : {datetime.now():%H:%M:%S}</h1>"


if __name__ == "__main__":
    app.run(debug=True)


