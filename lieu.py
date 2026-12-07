import pygame

class Lieu:

    def __init__(self,nom,description,chemin_image, largeur, hauteur):
        self.nom=nom
        self.description=description 
        self.indices=[]
        self.suspects=[]
        
        #charge le décor de la salle 
        self.image= pygame.image.load(chemin_image).convert()

        #permet d'adapter le decor avec les dimensions souhaitees 
        self.image=pygame.transform.scale(self.image,(largeur,hauteur))

        def dessiner_jeu(self):
            #affiche le décor de la salle actuelle
            self.ecran.blit(self.lieu_actuel.image,(0,0))

            #affiche le detective dans le decor 
            self.detective.afficher(self.ecran)