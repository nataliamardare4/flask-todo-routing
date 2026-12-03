from flask import Flask, url_for, abort, request

app = Flask(__name__)

TASKS = {
    1: "Fare la spesa",
    2: "Leggere la documentazione Flask",
    3: "Esercitarsi con curl",
}


@app.route("/")
def index():
    # Problema 1: URL scritti a mano (hard-coded) nei link
    return (
        "<h1>Todo List</h1>"
        f'<a href="{url_for("tasks_pagina")}">Vedi tutti i task</a> | '
        f'<a href="{url_for("dettaglio_task", id=1)}"> Apri task #1</a>'
    )


# Problema 2: due route separate con logica quasi identica invece di defaults
@app.route("/tasks", defaults={"pagina":1})
@app.route("/tasks/pagina/<int:pagina>")
def tasks_pagina(pagina):
    return f"<h1>Elenco task — Pagina {pagina}</h1>"


# Problema 3: manca il converter int (quindi id arriva come 
# str e il confronto fallisce!)
# Problema 4: se il task non esiste, restituisce una stringa 200 invece di abort(404)
@app.route("/task/<int:id>")
def dettaglio_task(id):
    if id in TASKS:
        return f"<h1>Task #{id}</h1><p>{TASKS[id]}</p>"
    abort(404)

@app.route("/task/nuovo", methods=["GET", "POST"])
def nuovo_task():
    return f"<h1>Form nuovo task</h1><p>Methodo: {request.method}</p>"