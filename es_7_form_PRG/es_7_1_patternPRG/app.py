from flask import Flask, redirect, flash, render_template, request, url_for

app = Flask(__name__)

if __name__ == "__main__":
    app.run(debug=True)