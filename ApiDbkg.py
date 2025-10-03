import requests as reqs


class ApiDbKg:
    def __init__(self):
        self.api = "https://kg.dbapp.ru/api/"
        self.selecte = ['alliance','character']
        self.selected = 0
    
    def __getJSON__(self, id=None,key = None,value = None):
        return reqs.get(
            f'{self.api}{self.selecte[self.selected]}/{key+'?'+key+'=' if key else ''}{ value if key else id}'
        ).json()

    def search(self, type_search: int, value_search):
        self.selected = type_search
        return self.__getJSON__(key='search',value=value_search)['result']
    
    def getInfo(self,select_id):
        return self.__getJSON__(id=select_id)
    
    