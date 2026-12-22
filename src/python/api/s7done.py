import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7done")
def find_s7done():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7done.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7done WHERE customer = '" + customer + "'")
    return {"s7done": cursor.fetchall()}


@app.route("/s7done/export")
def export_s7done():
    code = request.args.get("code")
    return {"status": os.system("s7done-export --code " + code)}
