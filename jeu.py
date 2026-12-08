import pygame

#importe la classe lieu 
from lieu import Lieu 

#importe la classe détective 
from detective import Detective

class Jeu:

    def __init__(self, nom):

        self.nom = nom
        self.enquete = None  # sera rempli quand la classe Enquete sera prête

        pygame.init()
        self.largeur = 1024
        self.hauteur = 704
        self.ecran = pygame.display.set_mode((self.largeur, self.hauteur))
        pygame.display.set_caption(self.nom)  # le nom du jeu dans la barre de la fenêtre

        # les images (après la fenêtre, à cause de .convert())
        self.image_fond = pygame.image.load("images/menu.png").convert()
        self.image_fond = pygame.transform.scale(self.image_fond, (self.largeur, self.hauteur))
        self.image_intro = self.image_fond
        self.image_intro = pygame.transform.scale(self.image_intro, (self.largeur, self.hauteur))

        # les polices
        self.police = pygame.font.SysFont(None, 40)
        self.police_intro = pygame.font.SysFont(None, 36)
        self.police_petite = pygame.font.SysFont(None, 24)

        # l'état du jeu
        self.etat = "menu"
        #-----------JONATHAN-----------
        #Le carnet est ferme au demarrage 
        self.carnet_ouvert=False
        #-----------JONATHAN-----------
        self.compteur_intro = 0
        self.horloge = pygame.time.Clock()
        self.en_cours = True

        # les textes de l'intro : chaque élément est un écran, chaque écran est une liste de lignes
        self.duree_intro = 30  # durée de l'intro en secondes
        self.textes_intro = [
            ["Paris, musée du Louvre.",
             "Ce soir, une soirée privée réunit quatre invités."],
            ["Un marchand d'art, un journaliste,",
             "un technicien du musée et un historien.",
             "Tous sont venus admirer les oeuvres après la fermeture."],
            ["Il est 21 h. Les conversations vont bon train...",
             "et la Joconde sourit derrière sa vitre."],
            ["Soudain, un claquement sec.",
             "Le courant s'éteint dans tout le musée."],
            ["Dans l'obscurité, des pas, des murmures,",
             "la lueur de quelques téléphones.",
             "Pendant quinze minutes, personne ne voit rien."],
            ["À 21 h 15, la lumière revient.",
             "Au mur, il ne reste qu'un cadre vide.",
             "La Joconde a disparu."],
            ["Les portes sont verrouillées.",
             "Personne n'est sorti.",
             "Le voleur est encore dans le musée."],
            ["On vous appelle, détective.",
             "Quatre personnes étaient là. Deux sont coupables.",
             "Explorez, interrogez, vérifiez les alibis."],
            ["Objectif : interroger les quatre suspects."],
        ]

        # durée d'un écran de texte en images (60 images = 1 seconde)
        self.duree_ecran = (self.duree_intro * 60) // len(self.textes_intro)

        # voile sombre pour mieux lire les textes sur l'image
        self.voile = pygame.Surface((self.largeur, self.hauteur))
        self.voile.fill((0, 0, 0))
        self.voile.set_alpha(150)

        # les buttons du menu (largeur_button, hauteur_button, x et y servent
        # seulement à les fabriquer, donc pas de self.)
        largeur_button = 250
        hauteur_button = 60
        x = (self.largeur - largeur_button) // 2
        y = 330
        self.button1 = pygame.Rect(x, y, largeur_button, hauteur_button)
        self.button2 = pygame.Rect(x, y + hauteur_button + 20, largeur_button, hauteur_button)


        #-----------------JONATHAN----------------------
        #création des quatres salles 
        self.Lieu={
            "joconde":Lieu(
                "Salle de la Joconde",
                "Le cadre vide nous montre que la tableau a été volé",
                "images/salles/joconde.png",
                self.largeur,
                self.hauteur
            ),

            "galerie":Lieu(
                "Gallerie d'art",
                "Une galerie avec plusieurs peintures ",
                "images/salles/galerie.png",
                self.largeur,
                self.hauteur
            ),

            "statues":Lieu(
                "Salles des statues",
                "on y trouve dans ce lieu bien des sculptures",
                "images/salles/statues.png",
                self.largeur,
                self.hauteur
            ),

            "local":Lieu(
                "Local technique",
                "on y retrouve tout le materiel electrique",
                "images/salles/local.png",
                self.largeur,
                self.hauteur
            )
            
        }

        #on va ajouter une zone de passage
        #la zone du bas utilise par toutes les salles 
       
        self.passage_bas = pygame.Rect(
            self.largeur//2-60,
            self.hauteur-100,
            120,
            100
        )
        
        #zone de droite utilise par la galerie 
        self.passage_droite=pygame.Rect(
            self.largeur-100,
            self.hauteur//2-60,
            100,
            120

        )

        #zone de gauche utilise par la galerie 
        self.passage_gauche=pygame.Rect(
            0,
            self.hauteur//2-60,
            100,
            120
        )


        

        #selectionne une sale parmi celles du dictionnaires self.Lieu 
        self.lieu_actuel= self.Lieu["joconde"]

        #crée le detective apres l'ouverture de la fenetre 
        self.detective=Detective(
            "Le Detective",
            450,
            400,
            "Un detective en quête de vérité",
            27
                    )

        #associe la salle au personnage 
        personnages={
            "Franck":("joconde","Franck","images/suspects/franck.png",(300,300)),
            "Jonathan":("galerie","Jonathan","images/suspects/jonathan.png",(300,300)),
            "Anas":("local","Anas","images/suspects/anas.png",(300,300)),
            "Souleyman":("statues","Souleyman","images/suspects/souleyman.png",(300,300)),
            "Ziko":("joconde","Ziko","images/suspects/ziko.png",(650,300))

        }

        #on garde les infos necessaires à l'affichage des suspects
        self.suspects_visuels={}
        for identifiant,informations in personnages.items():
            #on récupere les infos du personnage
            salle,nom,chemin,position=informations
            #on charge l'image et on conserve sa transparence
            image=pygame.image.load(chemin).convert_alpha()
            #on adapte la taille par rapport au detective 
            image=pygame.transform.smoothscale(image,(60,125))
            #on place le suspect loin des portes et du centre 
            self.suspects_visuels[identifiant]={
                "salle":salle,
                "nom":nom,
                "image":image,
                "position":position
            }



#-------------------------JONATHAN-----------------------------


    def gerer_evenements(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.en_cours = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # les clics sur les buttons marchent seulement dans le menu
                if self.etat == "menu":
                    if self.button1.collidepoint(event.pos):
                        self.etat = "intro"
                        self.compteur_intro = 0  # l'intro recommence au début
                    elif self.button2.collidepoint(event.pos):
                        self.en_cours = False
            elif event.type == pygame.KEYDOWN:
                # les touches marchent seulement pendant l'intro
                if self.etat == "intro":
                    if event.key == pygame.K_ESCAPE:
                        self.etat = "jeu"  # Échap : passer l'intro
                        self.compteur_intro = 0
                    elif event.key == pygame.K_RETURN:
                        # Entrée : passer à l'écran de texte suivant
                        numero_actuel = self.compteur_intro // self.duree_ecran
                        if numero_actuel >= len(self.textes_intro) - 1:
                            self.etat = "jeu"  # on était sur le dernier écran
                            self.compteur_intro = 0
                        else:
                            self.compteur_intro = (numero_actuel + 1) * self.duree_ecran
                
                elif self.etat =="jeu":
                    #la touche c ouvre et ferme le panneau 
                    if event.key == pygame.K_c:
                        self.carnet_ouvert=not self.carnet_ouvert
                    #on change de salle que quand le carnet est ferme
                    elif event.key== pygame.K_a and not self.carnet_ouvert:
                        self.changer_de_salle()

                    


                     




    def mettre_a_jour(self):
        # pendant l'intro, le compteur compte les images (60 par seconde)
        if self.etat == "intro":
            self.compteur_intro += 1
            # après 30 secondes, passer à l'état du jeu
            if self.compteur_intro > self.duree_intro * 60:
                self.etat = "jeu"
                self.compteur_intro = 0

        #---------------JONATHAN--------------------------
        #pPour déplacer le personnage que si le carnet est ferme 
        elif self.etat=="jeu" and not self.carnet_ouvert:
        
            #recupere les touches sur lesquels on appuie 
            touches=pygame.key.get_pressed()

            #aucune détection au début
            dx=0
            dy=0

            #deplacement vers la gauche et la droite
            if touches[pygame.K_LEFT]:
                dx -= 1
            if touches[pygame.K_RIGHT]:
                dx += 1
        
            #deplacement vers la haut et le bas
            if touches[pygame.K_UP]:
                dy -= 1
            if touches[pygame.K_DOWN]:
                dy += 1
        
            #met à jour la position du detective
            self.detective.deplacer(dx,dy)

            #on recupere les dimansions de l'image de notre detective 
            largeur_detective=self.detective.image.get_width()
            hauteur_detective=self.detective.image.get_height()

            #on empeche le detective de depasser le bord gauche 
            if self.detective.x<0:
                self.detective.x=0

            #on empeche le detective de depasser le bord droit 
            if self.detective.x> self.largeur- largeur_detective:
                self.detective.x= self.largeur - largeur_detective

             #on empeche le detective de depasser le haut
            if self.detective.y<0:
                self.detective.y=0

            #on empeche le detective de depasser le bas
            if self.detective.y> self.hauteur- hauteur_detective:
                self.detective.y= self.hauteur - hauteur_detective


    def changer_de_salle(self):
        #on met un rectangle à la position du detective 
        rect_detective=self.detective.image.get_rect(
            topleft=(self.detective.x, self.detective.y))


        #aucune destination est prise tant qu'on ne touche pas une porte 
        destination = None 
        

        #depuis la Joconde, la porte du bas mène à la galerie 
        if self.lieu_actuel is self.Lieu["joconde"]:
            if rect_detective.colliderect(self.passage_bas):
                destination= "galerie"


        #la galerie possède 3 sorties
        elif self.lieu_actuel is self.Lieu["galerie"]:
            #en bas, retour à la joconde 
            if rect_detective.colliderect(self.passage_bas):
                destination= "joconde"

            #Porte de droite: salle des statues 
            elif rect_detective.colliderect(self.passage_droite):
                destination="statues"
                
            #porte de gauche: salle technique 
            elif rect_detective.colliderect(self.passage_gauche):
                destination="local"

        #depuis statues, prendre la porte du bas ramene à la galerie 
        elif self.lieu_actuel is self.Lieu["statues"]:
            if rect_detective.colliderect(self.passage_bas):
                destination="galerie"

        #depuis le local, la porte du bas ramene à la galerie
        elif self.lieu_actuel is self.Lieu["local"]:
            if rect_detective.colliderect(self.passage_bas):
                destination="galerie"

        #on change de salle seulement si on trouve une destination
        if destination is not None:
            self.lieu_actuel=self.Lieu[destination]



            #on centre le detective horizontalement dans la salle 
            self.detective.x=(
                self.largeur - self.detective.image.get_width()
             )//2

            #on met ses pied au dessus de la zone de passsage
            self.detective.y=(
                self.hauteur - self.detective.image.get_height()
            )//2




        #-----------------JONATHAN--------------------------


    def dessiner(self):
        self.ecran.blit(self.image_fond, (0, 0))  # le fond

        # on dessine l'écran qui correspond à l'état du jeu
        if self.etat == "menu":
            self.dessiner_menu()
        elif self.etat == "intro":
            self.dessiner_intro()
        elif self.etat == "jeu":
            self.dessiner_jeu()

    def dessiner_menu(self):
        # position de la souris et couleurs des buttons (normale ou survol)
        position_du_souris = pygame.mouse.get_pos()
        if self.button1.collidepoint(position_du_souris):
            couleur = (150, 50, 50)
        else:
            couleur = (110, 40, 40)
        if self.button2.collidepoint(position_du_souris):
            couleur2 = (150, 50, 50)
        else:
            couleur2 = (110, 40, 40)

        # dessiner les buttons
        pygame.draw.rect(self.ecran, couleur, self.button1, border_radius=8)
        pygame.draw.rect(self.ecran, couleur2, self.button2, border_radius=8)

        # les textes des buttons
        surface_jouer = self.police.render("Jouer", True, (255, 255, 255))
        rect_jouer = surface_jouer.get_rect(center=self.button1.center)
        self.ecran.blit(surface_jouer, rect_jouer)

        surface_quitter = self.police.render("Quitter", True, (255, 255, 255))
        rect_quitter = surface_quitter.get_rect(center=self.button2.center)
        self.ecran.blit(surface_quitter, rect_quitter)

    def dessiner_intro(self):
        # l'image de l'intro avec le voile sombre par-dessus
        self.ecran.blit(self.image_intro, (0, 0))
        self.ecran.blit(self.voile, (0, 0))

        # quel écran de texte afficher ? (min évite l'IndexError à la toute fin)
        numero = min(self.compteur_intro // self.duree_ecran, len(self.textes_intro) - 1)
        lignes = self.textes_intro[numero]

        # position dans l'écran actuel, pour le fondu des textes
        position = self.compteur_intro % self.duree_ecran
        if position < 30:
            alpha = position * 255 // 30  # le texte apparait
        elif position > self.duree_ecran - 30:
            alpha = (self.duree_ecran - position) * 255 // 30  # le texte disparait
        else:
            alpha = 255  # le texte est bien visible

        # afficher les lignes de l'écran, centrées
        espacement = 50
        y_depart = self.hauteur // 2 - (len(lignes) * espacement) // 2
        for i, ligne in enumerate(lignes):
            surface_ligne = self.police_intro.render(ligne, True, (255, 255, 255))
            surface_ligne.set_alpha(alpha)
            rect_ligne = surface_ligne.get_rect(center=(self.largeur // 2, y_depart + i * espacement))
            self.ecran.blit(surface_ligne, rect_ligne)

        # l'indication en bas de l'écran
        surface_aide = self.police_petite.render("Entrée : continuer   Échap : passer l'intro", True, (180, 180, 180))
        self.ecran.blit(surface_aide, surface_aide.get_rect(center=(self.largeur // 2, self.hauteur - 40)))

    #------------------------JONATHAN----------------------
    def dessiner_jeu(self):
        # affiche le décor de la salle actuelle
        self.ecran.blit(self.lieu_actuel.image,(0,0))
        #parcourt tous les personnages 
        for suspect in self.suspects_visuels.values():

            if self.lieu_actuel is self.Lieu[suspect["salle"]]:
                #récupere les coodonnee pour le suspect 
                x,y = suspect["position"]

                #on le dessine dans le decor 
                self.ecran.blit(suspect["image"],(x,y))

                #on centre le nom au dessus du personnage
                texte=self.police_petite.render(
                    suspect["nom"],True,(255,255,255)
                )
                rect_nom= texte.get_rect(
                    midbottom=(x+suspect["image"].get_width()//2,y-5)
                )
                #on affiche le nom au dessus de l'image
                self.ecran.blit(texte,rect_nom)

        #les salles ont une sortie en bas 
        #le rectangle jaune sert à reperer la zone 
        pygame.draw.rect(
            self.ecran,
            (255,220,0),
            self.passage_bas,
            3
        )



        #les portes à droites et à gauche n'existent que dans la galerie 
        if self.lieu_actuel is self.Lieu["galerie"]:

            #affiche la porte gauche qui mene au local 
            pygame.draw.rect(
                self.ecran,
                (255,220,0),
                self.passage_droite,
                3
            )

            #porte de gauche qui mene au local 
            pygame.draw.rect(
                self.ecran,
                (255,220,0),
                self.passage_gauche,
                3
            )

        #affiche le detective devant le decor 
        self.detective.afficher(self.ecran)
    
        #Dessine le panneau par dessus le décor et le detective 
        if self.carnet_ouvert:
            #cree un panneau clair avec une bordure sombre 
            panneau= pygame.Rect(150,100,724,500)
            pygame.draw.rect(self.ecran,(245,235,210),panneau)
            pygame.draw.rect(self.ecran,(60,45,30),panneau,3)

            #affiche un message quand le carnet est cide
            if not self.detective.carnet_indices:
                texte=self.police_petite.render(
                    "Aucun indice découvert",True,(40,30,20)
                ) 
                self.ecran.blit(texte,(180,190))

            else:
                #affiche les indices 
                y=190
                for indice in self.detective.carnet_indices[:8]:
                    #présente le nom de l'indice 
                    ligne= f"{indice.getNom()}"
                    texte=self.police_petite.render(
                        ligne,True,(40,30,20)
                    )
                    self.ecran.blit(texte,(180,y))

                    #on descend pour afficher l'indice suivant 
                    y+=40
 

    #---------------------JONATHAN----------------------------

    def lancer(self):
        while self.en_cours:
            self.gerer_evenements()
            self.mettre_a_jour()
            self.dessiner()
            pygame.display.flip()
            self.horloge.tick(60)  # limite à 60 images par seconde

        pygame.quit()