import requests as reqs
import json

class ApiDbKg:
    def __init__(self):
        self.headr = {}
        self.api = "https://kg.dbapp.ru/api/"
        self.type = ['/alliance/','/character/']
    
    def __getJSON__(self, key = None, type, id):
        res = reqs.GET()
    def search(self, type_search: int):
        
    
    def getInfo(self):
        pass
    
    