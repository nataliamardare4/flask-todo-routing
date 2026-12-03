from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "<h1>Todo List</h1>"


@app.route("/about/")
def about():
    return "<h1>About</h1><p>Informazioni sulla Todo List.</p>"


@app.route("/task/<int:id>")
def task(id):
    return f"<h1>Task #{id}</h1><p>Tipo di id: {type(id).__name__}</p>"


@app.route("/utente/<nome>")
def utente(nome):
    return f"<h1>Utente: {nome}</h1>"
