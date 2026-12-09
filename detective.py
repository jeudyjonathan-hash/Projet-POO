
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

        #les indice recupere pendant la partie 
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


    #cherche un indice par son code unique 
    def possede_indice(self,code):
        for indice in self.carnet_indices:
            if indice.getCode()==code:
                return True 
        #aucun indice n'a de code 
        return False

    def ajouter_indice(self,indice):
        #empeche d'ajouter deux indices qui ont le meme code 
        if self.possede_indice(indice.getCode()):
            return False
        indice.collecter()
        self.carnet_indices.append(indice)
        return True
    def get_codes_indices(self):
        return[indice.getCode() for indice in self.carnet_indices]

    def codes_connus(self):
        codes=[]
        for indice in self.carnet_indices:
            codes.append(indice.getCode())
            return codes

    def consulter_carnet(self):
        #renvoie un tecte
        if not self.carnet_indices:
            return "Le carnet est vide."
        fiches=[]
        for indice in self.carnet_indices:
            fiches.append(indice.fiche())

    #on sépare les fiches par une ligne vide 
        return "/n/n".join(fiches)



    

    
    
