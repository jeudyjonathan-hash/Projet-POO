import pygame

class Lieu:

    def __init__(self,nom,description,images, largeur, hauteur):
        self.nom=nom
        self.description=description 
        self.indices=[]
        self.suspects=[]
        
        #charge le décor de la salle 
        self.image= pygame.image.load()

        #permet d'adapter le decor avec les dimensions souhaitees 
        self.image=pygame.transform.scale(self.image,(largeur,hauteur))

        