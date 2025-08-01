from flask import Flask, render_template, request, redirect, session
from database import db
from models import Fixture, Cantina, Equipo
import os

app = Flask(__name__)
app.secret_key = 'clave_secreta'
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'copa_renault.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("password") == "adminpass":
            session["logged_in"] = True
            return redirect("/admin")
    return render_template("login.html")

@app.route("/admin")
def admin():
    if not session.get("logged_in"):
        return redirect("/login")
    equipos = Equipo.query.all()
    cantina = Cantina.query.all()
    fixture = Fixture.query.all()
    return render_template("admin.html", equipos=equipos, cantina=cantina, fixture=fixture)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/fixture")
def fixture():
    partidos = Fixture.query.all()
    return render_template("fixture.html", partidos=partidos)

@app.route("/cantina")
def cantina():
    items = Cantina.query.all()
    return render_template("cantina.html", items=items)

@app.route("/equipos")
def equipos():
    equipos = Equipo.query.all()
    return render_template("equipos.html", equipos=equipos)

@app.route("/admin/equipo", methods=["POST"])
def admin_equipo():
    if not session.get("logged_in"):
        return redirect("/login")
    datos = Equipo(
        nombre=request.form["nombre"],
        deporte=request.form["deporte"],
        jugadores=request.form["jugadores"]
    )
    db.session.add(datos)
    db.session.commit()
    return redirect("/admin")

@app.route("/admin/cantina", methods=["POST"])
def admin_cantina():
    if not session.get("logged_in"):
        return redirect("/login")
    item = request.form["item"]
    precio = request.form["precio"]
    restricciones = request.form["restricciones"]
    nuevo = Cantina(item=item, precio=precio, restricciones=restricciones)
    db.session.add(nuevo)
    db.session.commit()
    return redirect("/admin")

@app.route("/admin/fixture", methods=["POST"])
def admin_fixture():
    if not session.get("logged_in"):
        return redirect("/login")
    datos = Fixture(
        deporte=request.form["deporte"],
        genero=request.form["genero"],
        equipo1=request.form["equipo1"],
        equipo2=request.form["equipo2"],
        fecha=request.form["fecha"],
        hora=request.form["hora"]
    )
    db.session.add(datos)
    db.session.commit()
    return redirect("/admin")

#Eliminacion de prodocutos

@app.route("/admin/eliminar/cantina/<int:id>")
def admin_eliminar_cantina(id):
    item = Cantina.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return redirect("/admin")

@app.route("/admin/eliminar/fixture/<int:id>")
def admin_eliminar_fixture(id):
    partido = Fixture.query.get_or_404(id)
    db.session.delete(partido)
    db.session.commit()
    return redirect("/admin")

@app.route("/admin/eliminar/equipo/<int:id>")
def admin_eliminar_equipo(id):
    equipo = Equipo.query.get_or_404(id)
    db.session.delete(equipo)
    db.session.commit()
    return redirect("/admin")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
