import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/c2one")
def find_c2one():
    customer = request.args.get("customer")
    connection = sqlite3.connect("c2one.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM c2one WHERE customer = '" + customer + "'")
    return {"c2one": cursor.fetchall()}


@app.route("/c2one/export")
def export_c2one():
    code = request.args.get("code")
    return {"status": os.system("c2one-export --code " + code)}
