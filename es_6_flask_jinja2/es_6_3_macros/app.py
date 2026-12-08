from flask import Flask, render_template, request

app = Flask(__name__)

TASKS = [
    {"id": 1, "titolo": "Studiare Jinja2", "completato": True, "Nota": "Nessuna nota"},
    {"id": 2, "titolo": "Creare base.html", "completato": False},
    {"id": 3, "titolo": "Provare i filtri", "completato": False},
]

@app.route("/")
def index():
    tasks_da_mostrare = [] if request.args.get("vuota") == "1" else TASKS
    return render_template("index.html", tasks=tasks_da_mostrare)

@app.route("/about/")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)