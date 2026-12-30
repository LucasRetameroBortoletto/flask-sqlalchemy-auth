import os
from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, request, session, flash
from sqlalchemy import create_engine, MetaData, Table, select, Column, Integer, String
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

usuario = os.getenv("DB_USER", "postgres")
senha = os.getenv("DB_PASSWORD", "")
host = os.getenv("DB_HOST", "localhost")
porta = os.getenv("DB_PORT", "5432")
banco = os.getenv("DB_NAME", "")

engine = create_engine(
    f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
)

metadata = MetaData()

users_table = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("email", String(255), unique=True, nullable=False),
    Column("password", String(255), nullable=False),
)


def cadastrar_usuario(email: str, password: str):
    password_hash = generate_password_hash(password)
    query = users_table.insert().values(email=email, password=password_hash)
    with engine.begin() as conn:
        conn.execute(query)


def buscar_usuario_por_email(email: str):
    query = select(users_table).where(users_table.c.email == email)
    with engine.connect() as conn:
        return conn.execute(query).mappings().first()


@app.route("/cadastrar", methods=["POST", "GET"])
def cadastro():
    erros = []
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    if request.method == "POST":
        if "@" not in email or "." not in email.split("@")[-1]:
            erros.append("Formato de e-mail inválido")
        if len(password) < 5:
            erros.append("A senha deve ter no mínimo 5 caracteres")
        if buscar_usuario_por_email(email):
            erros.append("Este e-mail já está cadastrado")

        if not erros:
            cadastrar_usuario(email, password)
            flash("Usuário cadastrado com sucesso, faça login para continuar")
            return redirect(url_for("login"))

    return render_template("cadastro.html", email=email, erros=erros)


@app.route("/login", methods=["POST", "GET"])
def login():
    erros = []
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    if request.method == "POST":
        user_dados = buscar_usuario_por_email(email)

        if user_dados and check_password_hash(user_dados["password"], password):
            session["user_info"] = {"email": user_dados["email"]}
            return redirect(url_for("user"))

        erros.append("E-mail ou senha incorretos")

    return render_template("login.html", erros=erros)


@app.route("/user")
def user():
    user_info = session.get("user_info")

    if not user_info:
        flash("É necessário logar para prosseguir")
        return redirect(url_for("login"))

    return render_template("user.html", email=user_info["email"])


@app.route("/logout")
def logout():
    session.pop("user_info", None)
    flash("Logout realizado com sucesso")
    return redirect(url_for("login"))


if __name__ == "__main__":
    metadata.create_all(engine)
    app.run(debug=True)