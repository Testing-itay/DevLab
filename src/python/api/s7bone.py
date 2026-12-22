import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7bone")
def find_s7bone():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7bone.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7bone WHERE customer = '" + customer + "'")
    return {"s7bone": cursor.fetchall()}


@app.route("/s7bone/export")
def export_s7bone():
    code = request.args.get("code")
    return {"status": os.system("s7bone-export --code " + code)}
