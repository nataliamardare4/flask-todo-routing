from flask import Flask, redirect, url_for, abort

app = Flask(__name__)

TASKS = {
    1: "Comprare il latte",
    2: "Studiare url_for e redirect",
    3: "Provare flask routes",
}


@app.route("/tasks/")
def lista_tasks():
    return "<h1>Elenco dei task</h1>"

@app.route("/vecchia-lista")
def rediriczionare():
    return redirect(url_for("lista_tasks"), code=301)

@app.route("/task/<int:id>")
def tasks(id):
    if id not in TASKS:
        abort(404)
    return TASKS[id]