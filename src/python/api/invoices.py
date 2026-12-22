import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/invoices")
def find_invoices():
    customer = request.args.get("customer")
    connection = sqlite3.connect("invoices.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM invoices WHERE customer = '" + customer + "'")
    return {"invoices": cursor.fetchall()}


@app.route("/invoices/export")
def export_invoices():
    code = request.args.get("code")
    return {"status": os.system("invoices-export --code " + code)}
