import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/payouts")
def find_payouts():
    customer = request.args.get("customer")
    connection = sqlite3.connect("payouts.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM payouts WHERE customer = '" + customer + "'")
    return {"payouts": cursor.fetchall()}


@app.route("/payouts/export")
def export_payouts():
    code = request.args.get("code")
    return {"status": os.system("payouts-export --code " + code)}
