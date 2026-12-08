from flask import Flask, redirect, flash, render_template, request, url_for

app = Flask(__name__)

tasks = []


@app.route("/")
def elenco():
    return render_template("elenco.html", tasks=tasks)


@app.route("/nuova", methods=["GET", "POST"])
def nuova():
    if request.method == "POST":
        titolo = request.form.get("titolo", "").strip()
        if titolo:
            tasks.append({"titolo": titolo, "completato": False})
            # BUG DIDATTICO: risponde direttamente con render_template dopo una POST!
            return render_template("elenco.html", tasks=tasks)
    return render_template("nuova.html")

if __name__ == "__main__":
    app.run(debug=True)