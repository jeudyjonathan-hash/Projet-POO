#on initialis les atributs de nos personnages 
class Personnage:
    def __init__(self,nom,description,age,profession):
        self.nom=nom
        self.description=description
        self.age=age
        self.profession=profession

def se_presenter(self): 
    return "je m'appelle{self.nom} et je suis {self.profession}"
