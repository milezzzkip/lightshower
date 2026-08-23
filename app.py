from flask import Flask, render_template, request

app = Flask(__name__)

CONTRASENA = "13/10/23"


@app.route("/", methods=["GET", "POST"])
def inicio():

    if request.method == "POST":

        contraseña = request.form["contraseña"]

        if contraseña == CONTRASENA:
            return render_template("transicion.html")

        return render_template(
            "login.html",
            error="Contraseña Incorrecta ;()"
        )

    return render_template("login.html")


@app.route("/inicio")
def pagina_principal():
    return render_template("inicio.html")


@app.route("/carta")
def carta():
    return render_template("carta.html")


@app.route("/detallitos")
def detallitos():
    return render_template("detallitos.html")


@app.route("/sabiasque")
def sabiasque():
    return render_template("sabiasque.html")
    
if __name__ == "__main__":
    app.run(debug=True)