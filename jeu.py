#-----------ANAS-----------
import os
import math
#-----------FIN ANAS-----------
import pygame

#importe la classe lieu 
from lieu import Lieu 

#importe la classe détective 
from detective import Detective

#-----------ANAS-----------
#les indices du jeu (fichier donnees_indices.py)
from donnees_indices import creer_indices
#---------- Yanis : Début ----------
# Importation des fonctions d'initialisation des interrogatoires
from initialisation import (
    creer_suspects,
    creer_questions,
    creer_reactions,
    creer_interrogatoires
)
#---------- Yanis : Fin ----------
#-----------FIN ANAS-----------

#-----------ENQUETE-----------
#l'enquête : les coupables et la vérification de la victoire
from enquete import Enquete
#-----------FIN ENQUETE-----------

class Jeu:

    def __init__(self, nom):

        self.nom = nom

        #-----------ANAS-----------
        #dossier du projet : les images sont cherchées ici, peu importe d'où on lance le jeu
        self.dossier = os.path.dirname(os.path.abspath(__file__))
        #-----------FIN ANAS-----------
        self.enquete = None  # sera rempli quand la classe Enquete sera prête

        pygame.init()
        self.largeur = 1024
        self.hauteur = 704
        self.ecran = pygame.display.set_mode((self.largeur, self.hauteur))
        pygame.display.set_caption(self.nom)  # le nom du jeu dans la barre de la fenêtre

        # les images (après la fenêtre, à cause de .convert())
        self.image_fond = pygame.image.load(self.chemin("images", "menu.jpg")).convert()  #ANAS : chemin complet
        self.image_fond = pygame.transform.scale(self.image_fond, (self.largeur, self.hauteur))
        self.image_intro = self.image_fond
        self.image_intro = pygame.transform.scale(self.image_intro, (self.largeur, self.hauteur))

        # les polices
        self.police = pygame.font.SysFont(None, 40)
        self.police_intro = pygame.font.SysFont(None, 36)
        self.police_petite = pygame.font.SysFont(None, 24)
        self.police_titre = pygame.font.SysFont(None, 72)  # pour l'écran de fin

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
                self.chemin("images", "salles", "joconde.jpg"),  #ANAS : chemin complet
                self.largeur,
                self.hauteur
            ),
            "galerie":Lieu(
                "Gallerie d'art",
                "Une galerie avec plusieurs peintures ",
                self.chemin("images", "salles", "galerie.jpg"),  #ANAS : chemin complet
                self.largeur,
                self.hauteur
            ),
            "statues":Lieu(
                "Salles des statues",
                "on y trouve dans ce lieu bien des sculptures",
                self.chemin("images", "salles", "statues.jpg"),  #ANAS : chemin complet
                self.largeur,
                self.hauteur
            ),
            "local":Lieu(
                "Local technique",
                "on y retrouve tout le materiel electrique",
                self.chemin("images", "salles", "local.jpg"),  #ANAS : chemin complet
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
            "franck":("joconde","Franck","images/suspects/franck.jpg",(300,300)),
            "Jonathan":("galerie","Jonathan","images/suspects/jonathan.jpg",(300,300)),
            "Anas":("local","Anas","images/suspects/anas.jpg",(300,300)),
            "Souleyman":("statues","Souleyman","images/suspects/souleyman.jpg",(300,300)),
            "Ziko":("joconde","Ziko","images/suspects/ziko.jpg",(650,300))
        }

        #on garde les infos necessaires à l'affichage des suspects
        self.suspects_visuels={}
        for identifiant,informations in personnages.items():
            #on récupere les infos du personnage
            salle,nom,chemin,position=informations
            #on charge l'image et on conserve sa transparence
            image=pygame.image.load(self.chemin(*chemin.split("/"))).convert_alpha()  #ANAS : chemin complet
            #on adapte la taille par rapport au detective 
            image=pygame.transform.smoothscale(image,(60,125))
            #on place le suspect loin des portes et du centre 
            self.suspects_visuels[identifiant]={
                "salle":salle,
                "nom":nom,
                "image":image,
                "position":position
            }

        #-----------ENQUETE-----------
        #l'enquête : les suspects qu'on peut accuser et les deux vrais coupables
        #(pour changer les coupables, modifie seulement cette liste)
        self.enquete = Enquete(
            "Le vol de la Joconde",
            list(self.suspects_visuels.keys()),
            ["Anas", "Jonathan"]
        )
        self.accuses = []               # les suspects cochés par le joueur
        self.selection_accusation = 0   # la position du curseur dans la liste
        self.victoire = False
        #-----------FIN ENQUETE-----------

        #-----------ANAS----------- (indices)

        #les 12 indices du jeu (les indices trouvés vont dans self.detective.carnet_indices)
        self.indices = creer_indices()

        # ---------- Yanis : Début ----------

        # Création des suspects logiques utilisés pendant les interrogatoires
        self.suspects = creer_suspects()

        # Association des questions à chaque suspect
        creer_questions(self.suspects)

        # Initialisation des réactions des suspects
        creer_reactions(self.suspects)

        # Création des interrogatoires liés au détective et aux indices
        self.interrogatoires = creer_interrogatoires(
            self.suspects,
            self.detective,
            self.indices
        )

        # Correspondance entre les personnages affichés et les suspects logiques
        self.correspondance_suspects = {
            "franck": "photographe",
            "Jonathan": "restaurateur",
            "Anas": "securite",
            "Souleyman": "agent",
            "Ziko": "guide"
        }

        # Informations sur l'interrogatoire en cours
        self.suspect_actif = None
        self.interrogatoire_actif = None
        self.questions_affichees = []
        self.mode_interrogatoire = "questions"
        self.message_interrogatoire = ""

        # ---------- Yanis : Fin ----------
        #nom de chaque salle, tel qu'écrit dans les indices
        self.noms_lieux = {
            "joconde": "Salle de la Joconde",
            "galerie": "Galerie",
            "statues": "Salle des statues",
            "local": "Local technique"
        }

        #position cachée de chaque indice dans sa salle (x, y)
        #pour changer un emplacement, modifie seulement les nombres ici
        self.positions_indices = {
            "I01": (470, 130),
            "I04": (170, 540),
            "I05": (700, 440),
            "I03": (880, 210),
            "I08": (120, 570),
            "I10": (500, 170),
            "I06": (170, 480),
            "I09": (830, 150),
            "I02": (140, 170),
            "I07": (870, 520),
            "I11": (890, 300),
            "I12": (320, 530)
        }

        #difficulté : plus ces nombres sont petits, plus c'est difficile
        self.rayon_trouver = 40    # il faut être juste sur l'indice pour le trouver
        self.rayon_indice = 110    # en dessous, on sent qu'il y a quelque chose
        self.attente_fouille = 0   # pause entre deux fouilles (en images)
        self.afficher_positions = False  # touche H : montre les emplacements (pour les régler)

        #message de fouille et fiche de l'indice trouvé
        self.message_jeu = ""
        self.compteur_message = 0
        self.indice_affiche = None
        self.icones = {}
        #-----------FIN ANAS-----------

#-------------------------JONATHAN-----------------------------

    def gerer_evenements(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.en_cours = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Les clics sur les boutons marchent seulement dans le menu
                if self.etat == "menu":
                    if self.button1.collidepoint(event.pos):
                        #-----------ENQUETE-----------
                        self.nouvelle_partie()  # on repart de zéro à chaque partie
                        #-----------FIN ENQUETE-----------
                        self.etat = "intro"
                        self.compteur_intro = 0
                    elif self.button2.collidepoint(event.pos):
                        self.en_cours = False

            elif event.type == pygame.KEYDOWN:

                if self.etat == "intro":
                    if event.key == pygame.K_ESCAPE:
                        self.etat = "jeu"
                        self.compteur_intro = 0

                    elif event.key == pygame.K_RETURN:
                        numero_actuel = self.compteur_intro // self.duree_ecran

                        if numero_actuel >= len(self.textes_intro) - 1:
                            self.etat = "jeu"
                            self.compteur_intro = 0
                        else:
                            self.compteur_intro = (numero_actuel + 1) * self.duree_ecran

                elif self.etat == "jeu":

                    #---------- Yanis : Début ----------
                    # Gestion des touches pendant l'exploration

                    if event.key == pygame.K_c:
                        self.carnet_ouvert = not self.carnet_ouvert

                    elif event.key == pygame.K_a and not self.carnet_ouvert:
                        self.changer_de_salle()

                    elif event.key == pygame.K_f and not self.carnet_ouvert:
                        self.fouiller()

                    elif event.key == pygame.K_h:
                        self.afficher_positions = not self.afficher_positions

                    elif event.key == pygame.K_e and not self.carnet_ouvert:
                        self.ouvrir_interrogatoire()

                    #---------- Yanis : Fin ----------

                    #-----------ENQUETE-----------
                    #touche v : accuser les deux coupables (carnet fermé)
                    elif event.key == pygame.K_v and not self.carnet_ouvert:
                        self.accuses = []
                        self.selection_accusation = 0
                        self.etat = "accusation"
                    #-----------FIN ENQUETE-----------

                elif self.etat == "interrogatoire":

                    #---------- Yanis : Début ----------
                    # Gestion des touches pendant un interrogatoire

                    if event.key == pygame.K_ESCAPE:
                        self.etat = "jeu"
                        self.suspect_actif = None
                        self.interrogatoire_actif = None

                    elif event.key == pygame.K_RETURN:
                        if self.mode_interrogatoire in ("reponse", "reaction"):
                            self.mode_interrogatoire = "questions"
                            self.actualiser_questions()

                    elif event.key == pygame.K_v:
                        self.afficher_confrontations()

                    elif event.key in (
                        pygame.K_1, pygame.K_2, pygame.K_3,
                        pygame.K_4, pygame.K_5, pygame.K_6
                    ):
                        numero = event.key - pygame.K_1
                        self.choisir_question(numero)

                    #---------- Yanis : Fin ----------

                elif self.etat == "indice":

                    #-----------ANAS-----------
                    # Entrée, Espace ou Échap pour continuer
                    if event.key in (
                        pygame.K_RETURN,
                        pygame.K_SPACE,
                        pygame.K_ESCAPE
                    ):
                        self.etat = "jeu"
                    #-----------FIN ANAS-----------

                #-----------ENQUETE-----------
                elif self.etat == "accusation":
                    cles = self.enquete.suspects
                    if event.key == pygame.K_UP:
                        self.selection_accusation = (self.selection_accusation - 1) % len(cles)
                    elif event.key == pygame.K_DOWN:
                        self.selection_accusation = (self.selection_accusation + 1) % len(cles)
                    elif event.key == pygame.K_SPACE:
                        # cocher ou décocher (2 maximum)
                        choisi = cles[self.selection_accusation]
                        if choisi in self.accuses:
                            self.accuses.remove(choisi)
                        elif len(self.accuses) < 2:
                            self.accuses.append(choisi)
                    elif event.key == pygame.K_RETURN:
                        # on accuse seulement si exactement 2 suspects sont cochés
                        if len(self.accuses) == 2:
                            self.victoire = self.enquete.verifier_coupables(self.accuses)
                            self.etat = "fin"
                    elif event.key == pygame.K_ESCAPE:
                        self.etat = "jeu"

                elif self.etat == "fin":
                    # Entrée : retour au menu
                    if event.key == pygame.K_RETURN:
                        self.etat = "menu"
                #-----------FIN ENQUETE-----------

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

            #-----------ANAS-----------
            #le message de fouille disparait après quelques secondes
            if self.compteur_message > 0:
                self.compteur_message -= 1
            if self.attente_fouille > 0:
                self.attente_fouille -= 1
            #-----------FIN ANAS-----------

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
        # ---------- Yanis : Début ----------
        elif self.etat == "interrogatoire":
            self.dessiner_jeu()
            self.dessiner_interrogatoire()
        # ---------- Yanis : Fin ----------
        #-----------ANAS-----------
        elif self.etat == "indice":
            self.dessiner_jeu()
            self.dessiner_indice()
        #-----------FIN ANAS-----------
        #-----------ENQUETE-----------
        elif self.etat == "accusation":
            self.dessiner_jeu()
            self.dessiner_accusation()
        elif self.etat == "fin":
            self.dessiner_fin()
        #-----------FIN ENQUETE-----------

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

        #-----------ANAS-----------
        #mode réglage : montre où sont les indices de la salle (touche H)
        if self.afficher_positions:
            nom_lieu = self.noms_lieux[self.cle_salle_actuelle()]
            for indice in self.indices:
                if indice.getLieu() == nom_lieu:
                    position = self.positions_indices[indice.getCode()]
                    pygame.draw.circle(self.ecran, (0, 255, 0), position, self.rayon_trouver, 2)
                    texte = self.police_petite.render(indice.getCode(), True, (0, 255, 0))
                    self.ecran.blit(texte, (position[0] - 12, position[1] - 8))

        #indication des touches
        # ---------- Yanis : Début ----------
        # Affichage des commandes principales du jeu
        aide = (
                "F : fouiller   E : interroger   A : changer de salle   "
                "C : carnet   V : accuser   Indices : "
                + str(len(self.detective.carnet_indices))
                + "/" + str(len(self.indices))
        )
        # ---------- Yanis : Fin ----------
        self.ecran.blit(self.police_petite.render(aide, True, (255, 255, 255)), (20, 16))
        #message de fouille
        if self.compteur_message > 0:
            fond = pygame.Surface((self.largeur - 80, 90))
            fond.fill((0, 0, 0))
            fond.set_alpha(210)
            self.ecran.blit(fond, (40, self.hauteur - 130))
            pygame.draw.rect(self.ecran, (255, 220, 0), (40, self.hauteur - 130, self.largeur - 80, 90), 2)
            lignes = self.decouper(self.message_jeu, self.police_petite, self.largeur - 110)
            for i in range(len(lignes)):
                surface = self.police_petite.render(lignes[i], True, (255, 255, 255))
                self.ecran.blit(surface, (55, self.hauteur - 115 + i * 26))
        #-----------FIN ANAS-----------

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

    #-----------ANAS----------- : FOUILLE DES INDICES

    def chemin(self, *parties):
        return os.path.join(self.dossier, *parties)

    def cle_salle_actuelle(self):
        for cle, lieu in self.Lieu.items():
            if lieu is self.lieu_actuel:
                return cle
        return None

    def codes_connus(self):
        #les codes des indices que le détective a déjà trouvés
        codes = []
        for indice in self.detective.carnet_indices:
            codes.append(indice.getCode())
        return codes

    def decouper(self, texte, police, largeur):
        #coupe un texte en lignes qui tiennent dans la largeur donnée
        lignes = []
        for paragraphe in texte.split("\n"):
            mots = paragraphe.split(" ")
            ligne = ""
            for mot in mots:
                essai = ligne + mot + " "
                if police.size(essai)[0] > largeur and ligne != "":
                    lignes.append(ligne)
                    ligne = mot + " "
                else:
                    ligne = essai
            lignes.append(ligne)
        return lignes

    def afficher_message(self, texte):
        self.message_jeu = texte
        self.compteur_message = 240  # 4 secondes

    def fouiller(self):
        #une fouille prend du temps : on ne peut pas appuyer sur F sans arrêt
        if self.attente_fouille > 0:
            return
        self.attente_fouille = 90

        nom_lieu = self.noms_lieux[self.cle_salle_actuelle()]

        #centre du détective
        centre_x = self.detective.x + self.detective.image.get_width() // 2
        centre_y = self.detective.y + self.detective.image.get_height() // 2

        #indice non trouvé le plus proche (seulement ceux débloqués par les indices déjà trouvés)
        plus_proche = None
        distance_min = 100000
        for indice in self.indices:
            if indice.getLieu() == nom_lieu and not indice.getEstCollecte():
                if indice.est_accessible(self.codes_connus()):
                    px = self.positions_indices[indice.getCode()][0]
                    py = self.positions_indices[indice.getCode()][1]
                    distance = ((px - centre_x) ** 2 + (py - centre_y) ** 2) ** 0.5
                    if distance < distance_min:
                        distance_min = distance
                        plus_proche = indice

        if plus_proche is None:
            self.afficher_message("Vous fouillez la pièce : il n'y a rien de plus à trouver pour le moment.")
        elif distance_min <= self.rayon_trouver:
            plus_proche.collecter()
            self.detective.carnet_indices.append(plus_proche)
            self.indice_affiche = plus_proche
            self.etat = "indice"
        elif distance_min <= self.rayon_indice:
            self.afficher_message("Vous fouillez ici... Quelque chose attire votre attention, tout près. Cherchez mieux.")
        else:
            self.afficher_message("Vous fouillez ici... Rien de suspect.")

    def charger_icone(self, code):
        #charge l'image de l'indice (images/indices/I01_128.png) ; None si elle n'existe pas
        if code not in self.icones:
            try:
                self.icones[code] = pygame.image.load(self.chemin("images", "indices", code + "_128.png")).convert_alpha()
            except Exception:
                self.icones[code] = None
        return self.icones[code]

    def dessiner_etoiles(self, x, y, nombre):
        #petites étoiles jaunes : plus l'indice est important, plus il y en a
        for k in range(nombre):
            cx = x + k * 26 + 12
            cy = y + 12
            points = []
            for j in range(10):
                angle = -math.pi / 2 + j * math.pi / 5
                rayon = 12
                if j % 2 == 1:
                    rayon = 5
                points.append((cx + rayon * math.cos(angle), cy + rayon * math.sin(angle)))
            pygame.draw.polygon(self.ecran, (255, 220, 0), points)

    def dessiner_indice(self):
        indice = self.indice_affiche

        #voile sombre sur la salle
        voile = pygame.Surface((self.largeur, self.hauteur))
        voile.fill((0, 0, 0))
        voile.set_alpha(190)
        self.ecran.blit(voile, (0, 0))

        #le cadre de la fiche
        x = 160
        y = 110
        largeur = self.largeur - 320
        hauteur = 480
        fond = pygame.Surface((largeur, hauteur))
        fond.fill((25, 20, 15))
        self.ecran.blit(fond, (x, y))
        pygame.draw.rect(self.ecran, (255, 220, 0), (x, y, largeur, hauteur), 3)

        self.ecran.blit(self.police_petite.render("INDICE TROUVÉ", True, (255, 220, 0)), (x + 25, y + 20))

        #l'image de l'indice
        image = self.charger_icone(indice.getCode())
        if image is not None:
            self.ecran.blit(image, (x + 25, y + 60))

        #nom, lieu, importance
        self.ecran.blit(self.police.render(indice.getNom(), True, (255, 255, 255)), (x + 180, y + 70))
        self.ecran.blit(self.police_petite.render("Lieu : " + indice.getLieu(), True, (200, 200, 200)), (x + 180, y + 115))
        self.ecran.blit(self.police_petite.render("Importance : " + indice.getImportance(), True, (200, 200, 200)), (x + 180, y + 145))
        self.dessiner_etoiles(x + 180, y + 175, len(indice.etoiles()))

        #la description
        lignes = self.decouper(indice.getDescription(), self.police_intro, largeur - 50)
        for i in range(len(lignes)):
            self.ecran.blit(self.police_intro.render(lignes[i], True, (255, 255, 255)), (x + 25, y + 235 + i * 40))

        aide = self.police_petite.render("Entrée : continuer", True, (180, 180, 180))
        self.ecran.blit(aide, (x + largeur - aide.get_width() - 25, y + hauteur - 40))

    #-----------FIN ANAS-----------

    # ---------- Yanis : Début ----------

    def ouvrir_interrogatoire(self):
        # Recherche du personnage le plus proche du détective
        rect_detective = self.detective.image.get_rect(
            topleft=(self.detective.x, self.detective.y)
        )

        centre_detective = rect_detective.center
        personnage_proche = None
        distance_min = float("inf")

        for nom, informations in self.suspects_visuels.items():

            # On ignore les personnages qui ne sont pas dans la salle actuelle
            if informations["salle"] != self.cle_salle_actuelle():
                continue

            image = informations["image"]
            position = informations["position"]
            rect_personnage = image.get_rect(topleft=position)

            centre_personnage = rect_personnage.center

            distance = math.dist(centre_detective, centre_personnage)

            if distance < distance_min:
                distance_min = distance
                personnage_proche = nom

        # Le personnage doit être suffisamment proche
        if personnage_proche is None or distance_min > 130:
            self.afficher_message(
                "Approchez-vous d'un personnage pour l'interroger."
            )
            return

        # Récupération du suspect logique correspondant au personnage visible
        cle_suspect = self.correspondance_suspects[personnage_proche]

        self.suspect_actif = personnage_proche
        self.interrogatoire_actif = self.interrogatoires[cle_suspect]

        self.mode_interrogatoire = "questions"
        self.actualiser_questions()
        self.etat = "interrogatoire"

    def actualiser_questions(self):
        # Récupération des questions disponibles pour le suspect actuel
        self.questions_affichees = (
            self.interrogatoire_actif.questions_disponibles()
        )

    def afficher_confrontations(self):
        # Récupération des questions pouvant être confrontées avec les indices
        confrontations = (
            self.interrogatoire_actif.confrontations_disponibles()
        )

        if confrontations:
            self.questions_affichees = confrontations
            self.mode_interrogatoire = "confrontations"
            self.message_interrogatoire = (
                "Choisissez une question à confronter :"
            )
        else:
            self.message_interrogatoire = (
                "Aucune confrontation n'est disponible pour le moment."
            )
            self.mode_interrogatoire = "reaction"

    def choisir_question(self, numero):
        # Vérification du numéro choisi
        if numero >= len(self.questions_affichees):
            return

        question = self.questions_affichees[numero]

        if self.mode_interrogatoire == "questions":

            # Poser la question et récupérer la réponse du suspect
            reponse = self.interrogatoire_actif.poser_question(question)

            self.message_interrogatoire = reponse
            self.mode_interrogatoire = "reponse"

            # Mise à jour des questions après la réponse
            self.actualiser_questions()

        elif self.mode_interrogatoire == "confrontations":

            # Confronter le suspect avec l'indice correspondant
            reaction, indice = self.interrogatoire_actif.confronter(question)

            self.message_interrogatoire = (
                    reaction + "\n\n"
                    + "Nouvel indice découvert : "
                    + indice.getCode()
            )

            self.mode_interrogatoire = "reaction"
            self.actualiser_questions()

    def dessiner_interrogatoire(self):
        # Voile sombre derrière la fenêtre de dialogue
        voile = pygame.Surface((self.largeur, self.hauteur))
        voile.fill((0, 0, 0))
        voile.set_alpha(150)
        self.ecran.blit(voile, (0, 0))

        # Fenêtre principale du dialogue
        panneau = pygame.Rect(90, 300, self.largeur - 180, 340)

        pygame.draw.rect(self.ecran, (30, 25, 20), panneau)
        pygame.draw.rect(self.ecran, (255, 220, 0), panneau, 3)

        # Nom du personnage interrogé
        titre = self.police.render(
            "Interrogatoire : " + self.suspect_actif,
            True,
            (255, 220, 0)
        )
        self.ecran.blit(titre, (panneau.x + 25, panneau.y + 20))

        if self.mode_interrogatoire in ("reponse", "reaction"):

            # Affichage de la réponse ou de la réaction du suspect
            lignes = self.decouper(
                self.message_interrogatoire,
                self.police_petite,
                panneau.width - 50
            )

            for i, ligne in enumerate(lignes):
                texte = self.police_petite.render(
                    ligne, True, (255, 255, 255)
                )
                self.ecran.blit(
                    texte,
                    (panneau.x + 25, panneau.y + 90 + i * 27)
                )

            aide = "Entrée : continuer"

        else:

            # Affichage des questions disponibles
            texte = self.police_petite.render(
                self.message_interrogatoire
                if self.mode_interrogatoire == "confrontations"
                else "Choisissez une question :",
                True,
                (220, 220, 220)
            )
            self.ecran.blit(texte, (panneau.x + 25, panneau.y + 75))

            for i, question in enumerate(self.questions_affichees[:6]):
                ligne = f"{i + 1} - {question.texte}"

                texte = self.police_petite.render(
                    ligne, True, (255, 255, 255)
                )
                self.ecran.blit(
                    texte,
                    (panneau.x + 25, panneau.y + 115 + i * 30)
                )

            aide = "V : confrontations   Échap : quitter"

        texte_aide = self.police_petite.render(
            aide, True, (180, 180, 180)
        )

        self.ecran.blit(
            texte_aide,
            (
                panneau.right - texte_aide.get_width() - 25,
                panneau.bottom - 35
            )
        )

    # ---------- Yanis : Fin ----------

    #-----------ENQUETE-----------

    def nouvelle_partie(self):
        # remet tout à zéro avant une nouvelle partie
        self.indices = creer_indices()
        self.detective.carnet_indices = []
        self.detective.x = 450
        self.detective.y = 400
        self.lieu_actuel = self.Lieu["joconde"]
        self.carnet_ouvert = False
        self.message_jeu = ""
        self.compteur_message = 0
        self.attente_fouille = 0
        self.indice_affiche = None
        self.accuses = []
        self.selection_accusation = 0
        self.victoire = False

        # FUSION : recrée les interrogatoires avec les nouveaux indices.
        # Sans cela, ils conserveraient les indices de la partie précédente.
        self.suspects = creer_suspects()
        creer_questions(self.suspects)
        creer_reactions(self.suspects)
        self.interrogatoires = creer_interrogatoires(
            self.suspects,
            self.detective,
            self.indices
        )
        self.suspect_actif = None
        self.interrogatoire_actif = None
        self.questions_affichees = []
        self.mode_interrogatoire = "questions"
        self.message_interrogatoire = ""

    def dessiner_accusation(self):
        # voile sombre sur la salle
        self.ecran.blit(self.voile, (0, 0))

        # le cadre
        x = 160
        y = 110
        largeur = self.largeur - 320
        hauteur = 480
        fond = pygame.Surface((largeur, hauteur))
        fond.fill((25, 20, 15))
        self.ecran.blit(fond, (x, y))
        pygame.draw.rect(self.ecran, (255, 220, 0), (x, y, largeur, hauteur), 3)

        titre = self.police.render("Désignez les deux coupables", True, (255, 220, 0))
        self.ecran.blit(titre, (x + 25, y + 20))

        # la liste des suspects : [X] si coché, jaune si c'est la ligne du curseur
        for i in range(len(self.enquete.suspects)):
            cle = self.enquete.suspects[i]
            nom = self.suspects_visuels[cle]["nom"]
            if cle in self.accuses:
                case = "[X] "
            else:
                case = "[ ] "
            if i == self.selection_accusation:
                couleur = (255, 220, 0)
            else:
                couleur = (255, 255, 255)
            texte = self.police.render(case + nom, True, couleur)
            self.ecran.blit(texte, (x + 60, y + 90 + i * 55))

        compteur = self.police_petite.render(str(len(self.accuses)) + " / 2 choisis", True, (200, 200, 200))
        self.ecran.blit(compteur, (x + 25, y + hauteur - 70))
        aide = self.police_petite.render("Espace : cocher   Entrée : accuser   Échap : retour", True, (180, 180, 180))
        self.ecran.blit(aide, (x + 25, y + hauteur - 40))

    def dessiner_fin(self):
        # voile sombre sur le fond
        self.ecran.blit(self.voile, (0, 0))

        if self.victoire:
            titre = self.police_titre.render("AFFAIRE RÉSOLUE !", True, (80, 200, 100))
            message = "Vous avez démasqué les deux coupables."
        else:
            titre = self.police_titre.render("ÉCHEC DE L'ENQUÊTE", True, (220, 70, 70))
            message = "Vous avez accusé des innocents. Les coupables s'échappent."
        self.ecran.blit(titre, titre.get_rect(center=(self.largeur // 2, 200)))

        texte = self.police.render(message, True, (255, 255, 255))
        self.ecran.blit(texte, texte.get_rect(center=(self.largeur // 2, 300)))

        # les noms des suspects accusés
        noms = []
        for cle in self.accuses:
            noms.append(self.suspects_visuels[cle]["nom"])
        accuses = self.police_petite.render("Vous avez accusé : " + ", ".join(noms), True, (200, 200, 200))
        self.ecran.blit(accuses, accuses.get_rect(center=(self.largeur // 2, 360)))

        # en cas d'échec, on révèle les vrais coupables
        if not self.victoire:
            vrais = []
            for cle in self.enquete.coupables:
                vrais.append(self.suspects_visuels[cle]["nom"])
            reponse = self.police_petite.render("Les vrais coupables étaient : " + ", ".join(vrais), True, (255, 220, 0))
            self.ecran.blit(reponse, reponse.get_rect(center=(self.largeur // 2, 400)))

        aide = self.police_petite.render("Entrée : retour au menu", True, (180, 180, 180))
        self.ecran.blit(aide, aide.get_rect(center=(self.largeur // 2, self.hauteur - 40)))

    #-----------FIN ENQUETE-----------

    def lancer(self):
        while self.en_cours:
            self.gerer_evenements()
            self.mettre_a_jour()
            self.dessiner()
            pygame.display.flip()
            self.horloge.tick(60)  # limite à 60 images par seconde

        pygame.quit()
