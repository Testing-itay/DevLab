import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/refunds")
def find_refunds():
    customer = request.args.get("customer")
    connection = sqlite3.connect("refunds.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM refunds WHERE customer = '" + customer + "'")
    return {"refunds": cursor.fetchall()}


@app.route("/refunds/export")
def export_refunds():
    code = request.args.get("code")
    return {"status": os.system("refunds-export --code " + code)}
