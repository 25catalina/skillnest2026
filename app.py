from flask import Flask

app = Flask(__name__)

@app.route("/crear_usuario")
def registro():
    return render_template("index.html")
datos = {"nombre": request.form["nombre"],
         "email": request.form["email"],
         "apellido": request.form ["apellido"], 
         "contrasenia": request.form ["contrasenia"]}
usuarios.save(datos)

@app.route("/nueva_receta")
def receta():
    return render_template("receta.html")

@app.route("/tabla_receta")
def tabla ():
    return render_template("tabla.html")

if __name__ == "__main__":

    app.run(debug=True)
