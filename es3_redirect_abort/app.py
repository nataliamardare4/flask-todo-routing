from flask import Flask

app = Flask(__name__)

TASKS = {
    1: "Comprare il latte",
    2: "Studiare url_for e redirect",
    3: "Provare flask routes",
}


@app.route("/tasks/")
def lista_tasks():
    return "<h1>Elenco dei task</h1>"
