from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.secret_key = "segredo"

usuarios = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome")
        endereco = request.form.get("endereco")
        email = request.form.get("email")
        senha = request.form.get("senha")

        novo_usuario = {
            "nome": nome,
            "endereco": endereco,
            "email": email,
            "senha": senha
        }

        usuarios.append(novo_usuario)

        return redirect(url_for("login"))
    
    return render_template("cadastro.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        nome = request.form.get("nome")
        senha = request.form.get("senha")

        for user in usuarios:
            if user["nome"] == nome and user["senha"] == senha:
                session["usuario"] = nome
                return redirect(url_for("index"))

    return render_template("login.html")

@app.route("/cadastro_roupa")
def cadastro_roupa():
    return render_template("cadastro_roupa.html")

@app.route("/catalogo")
def catalogo():
    return render_template("catalogo.html")


@app.route("/logout")
def logout():
    session.pop("usuario")
    return redirect(url_for("index"))