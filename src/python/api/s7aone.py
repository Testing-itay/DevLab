import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/s7aone")
def find_s7aone():
    customer = request.args.get("customer")
    connection = sqlite3.connect("s7aone.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM s7aone WHERE customer = '" + customer + "'")
    return {"s7aone": cursor.fetchall()}


@app.route("/s7aone/export")
def export_s7aone():
    code = request.args.get("code")
    return {"status": os.system("s7aone-export --code " + code)}
