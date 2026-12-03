from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "<h1>Todo List</h1>"


@app.route("/task/<int:id>")
def task(id):
    return f"<h1>Task #{id}</h1><p>Tipo di id: {type(id).__name__}</p>"
