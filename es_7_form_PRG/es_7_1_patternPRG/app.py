from flask import Flask, redirect, flash, render_template, request, url_for

app = Flask(__name__)

app.secret_key = "chiave-sviluppo-locale"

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
            flash("Task aggiunto!", "success")
            return redirect(url_for("elenco"))
        flash("Inserisci un titolo valido.", "error")
        return redirect(url_for("nuova"))
    return render_template("nuova.html")

if __name__ == "__main__":
    app.run(debug=True)