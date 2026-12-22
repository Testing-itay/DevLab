import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7cone")
def find_s7cone():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7cone.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7cone WHERE customer = '" + customer + "'")
    return {"s7cone": cursor.fetchall()}


@app.route("/s7cone/export")
def export_s7cone():
    code = request.args.get("code")
    return {"status": os.system("s7cone-export --code " + code)}
