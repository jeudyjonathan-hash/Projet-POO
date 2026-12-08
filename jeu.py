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
#------------------------YANI----------------------------------
     #creation des questions

questions_franck = [
    Question(
        "QF1",
        "Où étiez-vous pendant la coupure de courant ?",
        "Au buffet. Je vous l'ai déjà dit, j'y suis resté pendant toute la panne. J'avais la lumière de mon téléphone, donc je n'avais aucune raison de partir.",
        None,
        None,
        "I2"
    ),

    Question(
        "QF2",
        "Le serveur peut-il confirmer votre présence au buffet ?",
        "Bien sûr. Il m'a vu au début de la panne et il m'a revu quand la lumière est revenue. Il n'y a rien de suspect là-dedans.",
        "C_QF1",
        None,
        None
    ),

    Question(
        "QF3",
        "Le serveur affirme pourtant que vous avez été absent entre 21h04 et 21h11. Que faisiez-vous pendant ces sept minutes ?",
        "Je... je ne comprends pas. Il a dû se tromper de personne. Il y avait beaucoup d'invités ce soir-là.",
        "C_QF1",
        None,
        None
    ),

    Question(
        "QF4",
        "Nous avons retrouvé un morceau de tissu bleu accroché au cadre vide. Votre veste présente une déchirure correspondante. Comment l'expliquez-vous ?",
        "C'est absurde. Cette veste a pu s'accrocher n'importe où pendant la soirée. Vous ne pouvez pas m'accuser sur la base d'un morceau de tissu.",
        "I1",
        None,
        "I1"
    ),

    Question(
        "QF5",
        "Vous maintenez donc que cette déchirure n'a aucun rapport avec le vol ?",
        "Absolument. Je ne vois pas pourquoi je devrais me justifier davantage. Je suis un marchand d'art respectable.",
        "C_QF4",
        None,
        None
    ),

    Question(
        "QF6",
        "Pouvez-vous expliquer précisément vos déplacements pendant toute la durée de la panne ?",
        "Je vous ai déjà donné ma version. J'étais au buffet. Je ne vais pas inventer des détails simplement pour satisfaire vos soupçons.",
        "C_QF1",
        None,
        None
    )
]
    questions_jonathan = [
    Question(
        "QJ1",
        "Où étiez-vous au moment de la coupure de courant ?",
        "Dans le hall d'entrée. J'interviewais une organisatrice de la soirée. Nous avons continué à discuter malgré la panne, et j'ai enregistré notre conversation.",
        None,
        "I5",
        None
    ),

    Question(
        "QJ2",
        "Votre enregistrement couvre-t-il toute la durée de la panne ?",
        "Oui, du début à la fin. Je n'ai pas arrêté l'enregistrement. Vous pouvez vérifier vous-même si vous le souhaitez.",
        "I5",
        None,
        None
    ),

    Question(
        "QJ3",
        "Avez-vous remarqué quelque chose d'inhabituel sur cet enregistrement ?",
        "Maintenant que vous le demandez, oui. On entend un bruit assez distinctif vers le milieu de l'enregistrement. Cela ressemble au bruit d'un chariot.",
        "I5",
        "I6",
        None
    ),

    Question(
        "QJ4",
        "Pouvez-vous préciser d'où venait ce bruit ?",
        "Il semblait venir du couloir de service. Je n'ai pas pu voir ce qui se passait, mais le bruit est assez net sur l'enregistrement.",
        "I6",
        None,
        None
    ),

    Question(
        "QJ5",
        "Avez-vous entendu des voix ou reconnu quelqu'un à proximité du chariot ?",
        "Non, pas clairement. L'enregistrement contient surtout le bruit du déplacement. Je ne voudrais pas vous donner une information dont je ne suis pas certain.",
        "I6",
        None,
        None
    ),

    Question(
        "QJ6",
        "L'organisatrice est-elle restée avec vous pendant toute la panne ?",
        "Oui. Nous avons continué notre entretien dans le noir. Elle pourra confirmer que je ne l'ai pas quittée.",
        "I5",
        None,
        None
    )
]
    questions_anas = [
    Question(
        "QA1",
        "Où étiez-vous pendant la coupure de courant ?",
        "Dans le local technique. Je suis descendu dès que le courant a été coupé pour chercher l'origine de la panne et rétablir l'électricité.",
        None,
        None,
        "I3"
    ),

    Question(
        "QA2",
        "Le registre technique indique que la panne avait été identifiée dès 21h03. Pourquoi l'électricité n'a-t-elle été rétablie qu'à 21h15 ?",
        "Identifier une panne ne signifie pas qu'on peut la réparer immédiatement. Il fallait vérifier plusieurs éléments avant de remettre le système en marche.",
        "C_QA1",
        None,
        None
    ),

    Question(
        "QA3",
        "Nous avons retrouvé sur votre téléphone un message qui dit : « Dès que tout est éteint, tu as sept minutes. Le chariot sera dans le couloir. » Que pouvez-vous nous dire à ce sujet ?",
        "Je ne vois pas de quoi vous parlez. Je n'ai organisé aucun déplacement de chariot et je n'ai participé à aucune opération de ce genre.",
        "I4",
        None,
        "I4"
    ),

    Question(
        "QA4",
        "Pouvez-vous expliquer pourquoi vous avez reçu ce message avant la soirée ?",
        "Je reçois beaucoup de messages dans le cadre de mon travail. Sans davantage de contexte, je ne peux pas vous dire à quoi celui-ci faisait référence.",
        "C_QA3",
        None,
        None
    ),

    Question(
        "QA5",
        "Saviez-vous qu'un chariot avait été déplacé dans le couloir de service pendant la panne ?",
        "Non. J'étais occupé par le problème électrique. Je n'avais aucune raison de m'intéresser à ce qui se passait dans les autres couloirs.",
        "I6",
        None,
        "I6"
    ),

    Question(
        "QA6",
        "Comment expliquez-vous la coïncidence entre ce message et le bruit du chariot enregistré pendant la panne ?",
        "Je ne peux pas répondre à une simple coïncidence. Vous tirez des conclusions sans connaître tous les éléments.",
        "C_QA5",
        None,
        None
    )
]
    questions_souleyman = [
    Question(
        "QS1",
        "Où étiez-vous pendant la coupure de courant ?",
        "Dans le petit salon avec la responsable de la soirée. Nous parlions de ma conférence sur Léonard de Vinci lorsque les lumières se sont éteintes.",
        None,
        None,
        None
    ),

    Question(
        "QS2",
        "Avez-vous remarqué quelque chose d'inhabituel pendant la panne ?",
        "Oui. Depuis le salon, j'ai aperçu une lumière de téléphone dans le couloir de service. J'ai également entendu un bruit de déplacement, comme si plusieurs personnes poussaient quelque chose.",
        None,
        "I7",
        None
    ),

    Question(
        "QS3",
        "Pouvez-vous décrire plus précisément ce que vous avez entendu ?",
        "J'ai entendu deux personnes déplacer quelque chose sur des roues. Je ne peux pas vous dire exactement ce qu'elles transportaient.",
        "I7",
        None,
        None
    ),

    Question(
        "QS4",
        "Avez-vous pu voir le visage des personnes présentes dans le couloir ?",
        "Non. L'éclairage était insuffisant et je n'ai aperçu qu'une lumière de téléphone. Je ne pourrais reconnaître personne.",
        "I7",
        None,
        None
    ),

    Question(
        "QS5",
        "Pourquoi n'avez-vous pas signalé cette activité immédiatement ?",
        "Sur le moment, je n'avais aucune raison de penser qu'un vol était en cours. J'ai simplement entendu du mouvement dans un couloir de service.",
        "I7",
        None,
        None
    ),

    Question(
        "QS6",
        "Êtes-vous certain que les personnes que vous avez entendues étaient deux ?",
        "Je suis assez certain d'avoir entendu deux personnes. Mais je préfère rester prudent : je n'ai pas vu leurs visages et je ne peux pas vous donner leurs identités.",
        "I7",
        None,
        None
    )
]
    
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
                    #change de salle quand on appuie sur la touche a 
                    if event.key == pygame.K_a:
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
        #pour avoir uniquement les deplacements pendant la partie 
        elif self.etat=="jeu":
        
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
    

    #---------------------JONATHAN----------------------------

    def lancer(self):
        while self.en_cours:
            self.gerer_evenements()
            self.mettre_a_jour()
            self.dessiner()
            pygame.display.flip()
            self.horloge.tick(60)  # limite à 60 images par seconde

        pygame.quit()
