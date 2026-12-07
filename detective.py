import pygame
from personnage import Personnage

class Detective(Personnage):

    def __init__(self,nom,x,y,description,age):
    #initialise les informations du personnages 

        super().__init__(nom, description,age,'Détective')

        #position du personnage dans le fenetre 
        self.x=x
        self.y=y

        #vitesse du personnage 
        self.vitesse= 5

        #les indice recupere pendan la partie 
        self.carnet_indices=[]

        #charge l'image de notre perosnnage 
        self.image= pygame.image.load("images/detective.png").convert_alpha()

        #on reduit l'image du detective
        self.image=pygame.transform.smoothscale(self.image,(60,125))


    def deplacer (self, dx, dy):

        self.x += dx * self.vitesse 
        self.y += dy * self.vitesse
   
   #presentation du detective
    def se_presenter(self):
        return f"je suis {self.nom} et c'est moi qui vais m'occuper de cette enquête."

    #affiche le personnage
    def afficher(self, ecran):
        #dessine l'image aux coordonnées du detective
        ecran.blit(self.image,(self.x, self.y))


    

    
    