from flask import Flask, render_template, request, redirect, url_for
import random

# 1. PRIMERO defines la clase Anuncio
class Anuncio:
    def __init__(self, id_anuncio, marca, imagen, url_destino, cpc):
        self.id_anuncio = id_anuncio
        self.marca = marca
        self.imagen = imagen
        self.url_destino = url_destino
        self.cpc = cpc

# 2. SEGUNDO defines la clase SistemaMonetizacion
class SistemaMonetizacion:
    def __init__(self):
        self.ingresos_totales = 0.0
        self.contador_clics = 0

    def registrar_ingreso(self, cpc):
        self.ingresos_totales += cpc
        self.contador_clics += 1

# 3. TERCERO defines PortalRed (que usa las clases de arriba)
class PortalRed:
    def __init__(self):
        # Ahora Python ya sabe qué es "Anuncio"
        self.inventario_anuncios = [
            Anuncio(1, "Global Tech", "/static/img/tech.jpg", "https://tech.com", 0.50),
            Anuncio(2, "Café Aroma", "/static/img/cafe.jpg", "https://cafe.com", 0.25),
            Anuncio(3, "Gamer Shop", "/static/img/games.jpg", "https://games.com", 0.40)
        ]
        self.anuncio_actual = None
        self.finanzas = SistemaMonetizacion()

    def obtener_anuncio_aleatorio(self):
        self.anuncio_actual = random.choice(self.inventario_anuncios)
        return self.anuncio_actual

# 4. CUARTO: Instancias y rutas
app = Flask(__name__)
portal = PortalRed()

@app.route('/')
def index():
    anuncio_para_mostrar = portal.obtener_anuncio_aleatorio()
    return render_template('login.html', anuncio=anuncio_para_mostrar)

@app.route('/registrar_clic')
def registrar_clic():
    if portal.anuncio_actual:
        portal.finanzas.registrar_ingreso(portal.anuncio_actual.cpc)
        return redirect(portal.anuncio_actual.url_destino)
    return redirect(url_for('index'))

@app.route('/acceso_concedido')
def acceso_concedido():
    return render_template('success.html', total=portal.finanzas.ingresos_totales)

if __name__ == '__main__':
    app.run(debug=True)