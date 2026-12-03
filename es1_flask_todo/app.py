from flask import Flask, request, redirect, url_for

app = Flask(__name__)

TASKS = [
    {"id": 1, "title": "Studiare routing in Flask", "done": True},
    {"id": 2, "title": "Provare curl -i", "done": False},
    {"id": 3, "title": "Aggiungere route principali", "done": False},
]


@app.route("/")
def index():
    return "<h1>Todo List</h1><p><a href='/tasks'>Vai ai task</a></p>"


@app.route("/tasks", methods=["GET", "POST"])
def tasks():
    if request.method == "POST":
        title = request.form.get("title", "Nuovo task")
        new_id = max((t["id"] for t in TASKS), default=0) + 1
        TASKS.append({"id": new_id, "title": title, "done": False})
        return redirect(url_for("tasks"))
    items = "".join(f"<li>#{t['id']} - {t['title']}</li>" for t in TASKS)
    return f"<h1>Tutti i task</h1><ul>{items}</ul>"


@app.route("/task/<int:id>")
@app.route("/tasks/<int:id>")
def task(id):
    return f"<h1>Task #{id}</h1><p>Tipo di id: {type(id).__name__}</p>"
