import hashlib
import json
import os
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLOSE_BLOCK_PATH = os.path.join(BASE_DIR, "../../closeBlock.json")
OPEN_BLOCK_PATH = os.path.join(BASE_DIR, "../../openBlock.json")
USERS_PATH = os.path.join(BASE_DIR, "../../users.json")

class Order:
    def __init__(self, typeOrder, seller, buyer, image_path, link):
        self.typeOrder = typeOrder
        self.seller = seller
        self.image_path = image_path
        self.link = link
        self.buyer = buyer  
        
    def getHashLink(self):
        link_bytes = self.link.encode('utf-8')
        
        Hash = hashlib.sha256(link_bytes).hexdigest()
        
        return Hash
    
    def getHashImage(self):
        with open(self.image_path, "rb") as f:
            data =  f.read()
            
        Hash = hashlib.sha256(data).hexdigest()
        
        return Hash
    
    def CreateMap(self):
        
        with open(CLOSE_BLOCK_PATH , "r", encoding='utf-8') as f:
            data = json.load(f)
            
        if len(data) == 0:
            
            newBlock = {
                "id": 0,
                "buyer": self.buyer,
                "seller": self.seller,
                "hashLink": self.getHashLink(),
                "hashImage": self.getHashLink(),
                "typeOrder": self.typeOrder
            }
            return newBlock
            
        else:
            newBlock = {
                "id": int(data[-1]["id"]) + 1,
                "buyer": self.buyer,
                "seller": self.seller,
                "timeStamp": self.timeStamp,
                "hashLink": self.getHashLink(),
                "hashImage": self.getHashLink(),
                "typeOrder": self.typeOrder
            }
            return newBlock
            
    @staticmethod
    def createHashBlock(map):
        str = json.dumps(map, sort_keys=True, ensure_ascii=False)
    
        bytesStr = str.encode('utf-8')
        
        Hash = hashlib.sha256(bytesStr).hexdigest()
        
        return Hash 
    
        
        
    @staticmethod
    def OpenBlock(hash):
        with open(OPEN_BLOCK_PATH, "r", encoding='utf-8') as f:
            data = json.load(f)
            
        if len(data) == 0:
            HashBlock = {
                "id": 0,
                "hash": hash
            }
            return HashBlock
        else:
            HashBlock = {
                "id": int(data[-1]["id"]) + 1,
                "hash": hash
            }
            return HashBlock
        
    

def saveJson(path, new_data):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                if not isinstance(data, list):
                    data = []
            except json.JSONDecodeError:
                data = []
    else:
        data = []
    data.append(new_data)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
            
            
class Seller:
    def __init__(self, idSeller,secret_key, public_key):
        self.idSeller = idSeller
        self.secret_key = secret_key    
        self.public_key = public_key
    
    def createOrder(self,typeOrder,link,buyer):
        newOrder = Order(self.id, typeOrder=typeOrder, link=link, buyer=buyer)
        
        dataOrder = newOrder.CreateMap()
        
        return dataOrder\
    
    def CreateNewSeller(self):
        data = {
            "id": self.idSeller,
            "secret_key": self.secret_key,
            "public_key": self.public_key,
            "status": "seller"
        }
        saveJson(USERS_PATH, data)
        return data 



class Buyer:
    def __init__(self, idBuyer,secret_key,public_key):
        self.idBuyer = idBuyer
        self.secret_key = secret_key 
        self.public_key = public_key
        
    def ApproveOrder(dataOrder, Hash, newOrder):
        dataOrder["typeOrder"] = "approved"
        newOrder.saveJson(OPEN_BLOCK_PATH, dataOrder)
        newOrder.saveJson(CLOSE_BLOCK_PATH, Hash)

    def CreateNewBuyer(self):
        data = {
            "id": self.idBuyer,
            "secret_key": self.secret_key,
            "public_key": self.public_key,
            "status": "Buyer"
        }
        saveJson(USERS_PATH, data)
        return data 
            
            