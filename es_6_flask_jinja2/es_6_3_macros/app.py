from flask import Flask, render_template, request

app = Flask(__name__)

TASKS = [
    {"id": 1, "titolo": "Studiare Jinja2", "completato": True, "Nota": "Verificare default e filtro personalizzato"},
    {"id": 2, "titolo": "Creare base.html", "completato": False},
    {"id": 3, "titolo": "Provare i filtri", "completato": False, "Nota": "Ripassare super(), filtri e macro"},
]

@app.template_filter("etichetta_stato")
def etichetta_stato(completato):
    return "Completato" if completato else "Da fare"

@app.route("/")
def index():
    tasks_da_mostrare = [] if request.args.get("vuota") == "1" else TASKS
    return render_template("index.html", tasks=tasks_da_mostrare)

@app.route("/about/")
def about():
    return render_template("about.html")
    

if __name__ == "__main__":
    app.run(debug=True)