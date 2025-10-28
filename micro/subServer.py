from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import threading
import time
import requests
import random
from datetime import datetime
import string
from logic.hash import Order, Seller, Buyer
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLOSE_BLOCK_PATH = os.path.join(BASE_DIR, "../closeBlock.json")
OPEN_BLOCK_PATH = os.path.join(BASE_DIR, "../openBlock.json")
USER_PATH = os.path.join(BASE_DIR, "../user.json")

app = Flask(__name__)

CORS(app)


@app.route("/api/newOrder", methods=["POST"])
def newOrder():
    dataOrder = request.json
    newOrd = Order(dataOrder["typeOrder"], dataOrder["timeStamp"], dataOrder["seller"], dataOrder["buyer"], dataOrder["image_path"], dataOrder["link"])

    Map = newOrd.CreateMap()
    newOrd.saveJson(CLOSE_BLOCK_PATH , Map)
    HashPublic = newOrd.createHashBlock(Map)
    newHASH = newOrd.OpenBlock(HashPublic)
    newOrd.saveJson(OPEN_BLOCK_PATH , newHASH)
    return jsonify({"ststus":"ok"})
    
    



@app.route("/api/OrderList", methods=["GET"])
def ShowOrderList():
    with open(OPEN_BLOCK_PATH, "r", encoding='utf-8') as f:
        data = json.load(f)
        
    return jsonify(data)
    
    
@app.route("api/creteSeller", methods=["POST"])
def CreateSeller():
    data = request.json
    
    newSeller = Seller(data["idSeller"], data["secret_key"], data["public_key"])
    newSeller.CreateNewSeller()

@app.route("api/creteBuyer", methods=["POST"])
def CreateBuyer():
    data = request.json
    
    newBuyer = Buyer(data["idBuyer"], data["secret_key"], data["public_key"])
    newBuyer.CreateNewBuyer()


    
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)