from flask import Flask, render_template, request

app = Flask(__name__)

TASKS = [
    {"id": 1, "titolo": "Comprare il pane", "completato": True},
    {"id": 2, "titolo": "<script>alert('XSS')</script>", "completato": False},
    {"id": 3, "titolo": "Ripassare Jinja2", "completato": False},
]


@app.route("/")
def index():
    cerca = request.args.get("cerca", "").strip()
    cerca_lower = cerca.lower()
    
    risultati = []
    for task in TASKS:
        if task.get("completato"):
            continue
        if cerca_lower and cerca_lower not in task["titolo"].lower():
            continue
        risultati.append(task)
    conteggio=len(risultati)
    return render_template("index.html", tasks=risultati, cerca=cerca, conteggio=conteggio)

@app.route("/about/")
def about():
    return render_template("about.html")

@app.template_filter("etichetta_stato")
def etichetta_stato(completato):
    return "Completato" if completato else "Da fare"

if __name__ == "__main__":
    app.run(debug=True)