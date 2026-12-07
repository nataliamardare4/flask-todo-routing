from flask import Flask, render_template

app = Flask(__name__)

TASKS = [
    {"id": 1, "titolo": "Studiare Jinja2", "completato": True},
    {"id": 2, "titolo": "Creare base.html", "completato": False},
    {"id": 3, "titolo": "Provare i filtri", "completato": False},
]

@app.route("/")
def index():
    return render_template("index.html", task=TASKS)

@app.route("/about/")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)

