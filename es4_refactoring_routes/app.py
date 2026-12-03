from flask import Flask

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
        '<a href="/tasks">Vedi tutti i task</a> | '
        '<a href="/task/1">Apri task #1</a>'
    )


# Problema 2: due route separate con logica quasi identica invece di defaults
@app.route("/tasks")
def tasks_prima_pagina():
    return "<h1>Elenco task — Pagina 1</h1>"


@app.route("/tasks/pagina/<int:pagina>")
def tasks_pagina(pagina):
    return f"<h1>Elenco task — Pagina {pagina}</h1>"


# Problema 3: manca il converter int (quindi id arriva come str e il confronto fallisce!)
# Problema 4: se il task non esiste, restituisce una stringa 200 invece di abort(404)
@app.route("/task/<id>")
def dettaglio_task(id):
    if id in TASKS:
        return f"<h1>Task #{id}</h1><p>{TASKS[id]}</p>"
    return "Task non trovato!"
