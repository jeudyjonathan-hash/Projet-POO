

import os
import math
import pygame

#importe la classe lieu 
from lieu import Lieu 

#importe la classe détective 
from detective import Detective

#importe la classe suspect
from suspect import Suspect

#les indices (fichier donnees_indices.py)
from donnees_indices import creer_indices
#importe class question
from question import Question


class Jeu:

    def chemin(self, *parties):
        # chemin complet d'un fichier du projet, ex : self.chemin("images", "menu.png")
        return os.path.join(self.dossier, *parties)

    def __init__(self, nom):

        self.nom = nom

        # dossier du projet (là où se trouve jeu.py), pour des chemins d'images complets
        self.dossier = os.path.dirname(os.path.abspath(__file__))
        self.enquete = None  # sera rempli quand la classe Enquete sera prête

        pygame.init()
        self.largeur = 1024
        self.hauteur = 704
        self.ecran = pygame.display.set_mode((self.largeur, self.hauteur))
        pygame.display.set_caption(self.nom)  # le nom du jeu dans la barre de la fenêtre

        # les images (après la fenêtre, à cause de .convert())
        self.image_fond = pygame.image.load(self.chemin("images", "menu.png")).convert()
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
             "Il est 21 h. Le musée est fermé au public."],
            ["Cinq personnes travaillent encore dans le musée :",
             "un chef de la sécurité de nuit, un restaurateur,",
             "un photographe, un guide et un agent d'entretien."],
            ["À 21 h 38, les caméras de surveillance s'éteignent.",
             "Personne ne s'en rend compte."],
            ["À 21 h 45, l'alarme retentit.",
             "Au mur, il ne reste qu'un cadre vide.",
             "La Joconde a disparu."],
            ["Les sorties sont verrouillées.",
             "Personne n'est sorti.",
             "Les voleurs sont encore dans le musée."],
            ["On vous appelle, détective.",
             "Cinq personnes étaient là. Deux sont coupables.",
             "Explorez, interrogez, vérifiez les alibis."],
            ["Objectif : interroger les cinq suspects."],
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
                self.chemin("images", "salles", "joconde.png"),
                self.largeur,
                self.hauteur
            ),

            "galerie":Lieu(
                "Gallerie d'art",
                "Une galerie avec plusieurs peintures ",
                self.chemin("images", "salles", "galerie.png"),
                self.largeur,
                self.hauteur
            ),

            "statues":Lieu(
                "Salles des statues",
                "on y trouve dans ce lieu bien des sculptures",
                self.chemin("images", "salles", "statues.png"),
                self.largeur,
                self.hauteur
            ),

            "local":Lieu(
                "Local technique",
                "on y retrouve tout le materiel electrique",
                self.chemin("images", "salles", "local.png"),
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

        #-------------------------SUSPECTS-----------------------------

        #création des cinq suspects
        #chaque suspect possède une position et une salle

        self.suspects = {

            "securite": {
                "personnage": Suspect(
                    "Anas Ennassiri",
                    "Grand et calme, il garde toujours son talkie-walkie à la ceinture.",
                    45,
                    "Chef de la sécurité de nuit",
                    "J'étais devant mes écrans de surveillance toute la soirée.",
                    False,
                    "Il a coupé les caméras à 21h38 et poussé la caisse vers le sous-sol.",
                    "voleur",
                    "Chef de la sécurité de nuit. Ce musée est sous ma responsabilité, rien ne m'échappe.",
                    1,
                    self.chemin("images", "suspects", "anas_150.png"),
                    450,
                    300
                ),
                "salle": "local"
            },

            "restaurateur": {
                "personnage": Suspect(
                    "Jeudy Jonathan",
                    "Il a les mains abîmées par les solvants et un regard très concentré.",
                    38,
                    "Restaurateur",
                    "Je travaillais seul sur la restauration d'une statue, dans la salle des statues.",
                    False,
                    "Il a décroché le tableau, l'a caché dans une caisse et a signé un faux bon de transfert.",
                    "voleur",
                    "Restaurateur des collections. Je soigne les œuvres, je ne les vole pas.",
                    1,
                    self.chemin("images", "suspects", "jeudy_150.png"),
                    200,
                    300
                ),
                "salle": "statues"
            },

            "photographe": {
                "personnage": Suspect(
                    "Yanis Terkmani",
                    "Il garde son appareil photo autour du cou, même en dehors du travail.",
                    34,
                    "Photographe",
                    "Je photographiais la salle des statues pour le catalogue du musée.",
                    True,
                    "Ses croix sur le plan marquent les angles morts des caméras, où il prenait des photos interdites.",
                    "témoin",
                    "Photographe du musée. Je suis là pour le catalogue, pas pour l'enquête.",
                    2,
                    self.chemin("images", "suspects", "yanis_150.png"),
                    650,
                    300
                ),
                "salle": "statues"
            },

            "guide": {
                "personnage": Suspect(
                    "Ziko Mosawi",
                    "Souriant et organisé, il connaît chaque salle par cœur.",
                    29,
                    "Guide-conférencier",
                    "J'ai raccompagné mon groupe de visiteurs jusqu'à l'accueil avant l'alarme.",
                    True,
                    "Il a entendu des roulettes dans la galerie juste avant l'alarme.",
                    "témoin",
                    "Guide-conférencier. Je suis resté avec mon groupe jusqu'à l'alarme.",
                    0,
                    self.chemin("images", "suspects", "ziko_150.png"),
                    250,
                    300
                ),
                "salle": "galerie"
            },

            "agent": {
                "personnage": Suspect(
                    "Souleyman Mahamat Adoum",
                    "Il évite les regards et tripote nerveusement son badge.",
                    52,
                    "Agent d'entretien",
                    "J'étais dans mon local de rangement, à ranger mon matériel et mes produits.",
                    False,
                    "Il fumait en cachette près de la porte de service de la galerie.",
                    "innocent",
                    "Agent d'entretien. Je fais mon travail et je ne me mêle de rien.",
                    3,
                    self.chemin("images", "suspects", "souleyman_150.png"),
                    650,
                    300
                ),
                "salle": "galerie"
            }

        }

        #-------------------------INDICES-----------------------------

        #les 12 indices du jeu et la liste des indices déjà trouvés (code -> indice)
        self.indices = creer_indices()
        self.carnet = {}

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

        #message affiché quand on fouille
        self.message_jeu = ""
        self.compteur_message = 0

        #l'indice affiché en grand quand on vient de le trouver
        self.indice_affiche = None
        self.icones = {}
        
#------------------------Questions------------------------------
    #cree les questions de chaque suspect
    
 def creer_questions(suspects):

    # =========================
    # ANAS ENNASSIRI - SECURITE
    # =========================

    questions_anas = [

        Question(
            "QA1",
            "Où étiez-vous pendant la soirée ?",
            "Devant les écrans de surveillance. Je surveillais le musée comme chaque nuit.",
            None,
            None,
            "I07"
        ),

        Question(
            "QA2",
            "Les caméras se sont pourtant éteintes à 21h38. Que s'est-il passé ?",
            "Il y a probablement eu une panne du système. Ce genre de problème peut arriver.",
            "I02",
            None,
            "I02"
        ),

        Question(
            "QA3",
            "Avez-vous remarqué des traces de déplacement entre la salle de la Joconde et la galerie ?",
            "Non. Je n'ai rien remarqué d'inhabituel pendant mon service.",
            "I05",
            None,
            "I05"
        ),

        Question(
            "QA4",
            "Votre badge a ouvert la porte du sous-sol à 21h49. Pourquoi y êtes-vous allé ?",
            "Je devais vérifier quelque chose dans le local. Cela fait partie de mes responsabilités.",
            "I07",
            None,
            "I07"
        ),

        Question(
            "QA5",
            "Comment expliquez-vous la rayure fraîche sur la porte du sous-sol ?",
            "Je ne sais pas. Cette porte est ancienne et elle est utilisée régulièrement.",
            "I11",
            None,
            "I11"
        ),

        Question(
            "QA6",
            "La Joconde a été retrouvée dans la caisse de restauration cachée au sous-sol. Comment expliquez-vous cela ?",
            "Je ne sais pas comment elle a pu se retrouver là. Je n'ai fait que mon travail.",
            "I12",
            None,
            "I12"
        )
    ]

    # =========================
    # JEUDY JONATHAN - RESTAURATEUR
    # =========================

    questions_jeudy = [

        Question(
            "QJ1",
            "Où étiez-vous pendant la soirée ?",
            "Dans la salle des statues. Je travaillais seul sur la restauration d'une statue.",
            None,
            None,
            None
        ),

        Question(
            "QJ2",
            "Vous êtes restaurateur. Connaissez-vous le système d'accrochage des tableaux du musée ?",
            "Bien sûr. C'est indispensable dans mon métier. Je connais les systèmes utilisés pour protéger les œuvres.",
            None,
            None,
            None
        ),

        Question(
            "QJ3",
            "Nous avons retrouvé des gants de restauration derrière votre établi. Pourquoi étaient-ils là ?",
            "Ce sont des gants ordinaires. J'en utilise régulièrement pendant mon travail.",
            "I06",
            None,
            "I06"
        ),

        Question(
            "QJ4",
            "Le registre indique qu'une caisse de restauration a disparu. Pouvez-vous l'expliquer ?",
            "Je ne sais pas. Plusieurs personnes peuvent utiliser le matériel de restauration.",
            "I09",
            None,
            "I09"
        ),

        Question(
            "QJ5",
            "Un bon de transfert portant une signature qui ressemble à la vôtre a été retrouvé. L'avez-vous signé ?",
            "Non. Je n'ai signé aucun transfert concernant cette caisse.",
            "I10",
            None,
            "I10"
        ),

        Question(
            "QJ6",
            "La Joconde a été retrouvée dans la caisse de restauration. Comment expliquez-vous cela ?",
            "Je ne sais pas comment elle a pu se retrouver là. Je n'ai rien à voir avec cette affaire.",
            "I12",
            None,
            "I12"
        )
    ]

    # =========================
    # YANIS TERKMANI - PHOTOGRAPHE
    # =========================

    questions_yanis = [

        Question(
            "QY1",
            "Que faisiez-vous au musée ce soir-là ?",
            "Je photographiais la salle des statues pour le catalogue du musée.",
            None,
            None,
            None
        ),

        Question(
            "QY2",
            "Pourquoi avez-vous choisi la salle des statues pour vos photographies ?",
            "C'était la salle qui m'avait été confiée pour le catalogue.",
            None,
            None,
            None
        ),

        Question(
            "QY3",
            "Ce plan annoté retrouvé dans le musée vous appartient-il ?",
            "Oui, il semble que ce soit mon plan. Je reconnais mes annotations.",
            "I04",
            None,
            None
        ),

        Question(
            "QY4",
            "Pourquoi les emplacements des caméras sont-ils marqués sur votre plan ?",
            "Je les avais repérés sur le plan pendant mon travail. Je peux comprendre que cela paraisse suspect, mais je ne suis pas responsable de leur arrêt.",
            "I04",
            None,
            None
        ),

        Question(
            "QY5",
            "Saviez-vous que les caméras avaient été coupées avant l'alarme ?",
            "Non. Je n'avais aucune raison de savoir que le système de surveillance avait été désactivé.",
            "I02",
            None,
            None
        )
    ]

    # =========================
    # ZIKO MOSAWI - GUIDE
    # =========================

    questions_ziko = [

        Question(
            "QZ1",
            "Où étiez-vous au moment de l'alarme ?",
            "Je raccompagnais mon groupe de visiteurs vers l'accueil.",
            None,
            None,
            None
        ),

        Question(
            "QZ2",
            "Avez-vous remarqué quelque chose d'inhabituel avant l'alarme ?",
            "Oui. J'ai entendu un bruit de roulettes dans la galerie, peu avant l'alarme.",
            None,
            None,
            None
        ),

        Question(
            "QZ3",
            "Pouvez-vous préciser d'où venait ce bruit ?",
            "Il semblait venir de la galerie, mais je ne peux pas être certain de son origine exacte.",
            "I05",
            None,
            None
        ),

        Question(
            "QZ4",
            "Avez-vous vu qui déplaçait l'objet ?",
            "Non. Je n'ai pas vu la personne. J'ai seulement entendu le bruit.",
            "I05",
            None,
            None
        ),

        Question(
            "QZ5",
            "Votre groupe était-il toujours avec vous lorsque l'alarme s'est déclenchée ?",
            "Je l'avais raccompagné à l'accueil avant l'alarme.",
            None,
            None,
            None
        )
    ]

    # =========================
    # SOULEYMAN - AGENT D'ENTRETIEN
    # =========================

    questions_souleyman = [

        Question(
            "QS1",
            "Où étiez-vous pendant la soirée ?",
            "Dans mon local de rangement. Je rangeais mon matériel et mes produits.",
            None,
            None,
            "I08"
        ),

        Question(
            "QS2",
            "Ce chariot d'entretien retrouvé dans la galerie vous appartient-il ?",
            "Oui, c'est mon chariot. Je l'utilise pour mon travail.",
            "I03",
            None,
            None
        ),

        Question(
            "QS3",
            "Pourquoi votre chariot était-il abandonné près de la salle du vol ?",
            "Je ne me souviens pas exactement où je l'avais laissé. J'ai dû le déplacer pendant mon travail.",
            "I03",
            None,
            None
        ),

        Question(
            "QS4",
            "À qui appartient le mégot retrouvé près de la porte de service ?",
            "Il est possible qu'il soit à moi. Il m'arrive de fumer discrètement pendant mes pauses.",
            "I08",
            None,
            "I08"
        ),

        Question(
            "QS5",
            "Vous aviez pourtant affirmé être resté dans votre local toute la soirée. Pourquoi avoir caché vos déplacements ?",
            "Je ne voulais pas avouer que je fumais pendant mon service. Mais je n'ai rien à voir avec le vol.",
            "I08",
            None,
            "I08"
        )
    ]

    # =========================
    # AFFECTATION AUX SUSPECTS
    # =========================

    suspects["securite"]["personnage"].setQuestions(questions_anas)

    suspects["restaurateur"]["personnage"].setQuestions(questions_jeudy)

    suspects["photographe"]["personnage"].setQuestions(questions_yanis)

    suspects["guide"]["personnage"].setQuestions(questions_ziko)

    suspects["agent"]["personnage"].setQuestions(questions_souleyman)
     
#-------------------------Reactions----------------------------
     #creer les reactions de chaque suspet
     
def creer_reactions(suspects):

    # =========================
    # ANAS ENNASSIRI
    # =========================

    reactions_anas = {

        "I02":
        "Le système de surveillance est ancien. Une panne peut arriver à tout moment. Cela ne prouve pas que j'ai touché aux caméras.",

        "I05":
        "Des traces de roulettes dans un musée ? C'est normal. Le personnel déplace du matériel tous les jours.",

        "I07":
        "Oui, mon badge a ouvert cette porte. Je suis responsable de la sécurité. Il est normal que j'accède au sous-sol.",

        "I11":
        "Je ne vois pas pourquoi vous me montrez cette rayure. Cette porte est utilisée régulièrement.",

        "I12":
        "C'est impossible... Je veux dire, je ne savais pas que cette caisse se trouvait là."
    }

    # =========================
    # JEUDY JONATHAN
    # =========================

    reactions_jeudy = {

        "I01":
        "Je connais effectivement ce système d'accrochage. C'est une connaissance normale pour un restaurateur.",

        "I06":
        "Ces gants sont utilisés quotidiennement dans mon travail. Vous ne pouvez pas en déduire que j'ai décroché le tableau.",

        "I09":
        "Une caisse manquante ne signifie pas qu'elle a été volée. Il arrive que du matériel soit déplacé sans que le registre soit immédiatement mis à jour.",

        "I10":
        "Cette signature ressemble peut-être à la mienne, mais je n'ai jamais signé ce document. Quelqu'un a pu l'imiter.",

        "I12":
        "Je... Je ne comprends pas. Cette caisse devait contenir du matériel de restauration, pas la Joconde."
    }

    # =========================
    # YANIS TERKMANI
    # =========================

    reactions_yanis = {

        "I04":
        "Oui, c'est mon plan. Les croix indiquent les emplacements des caméras. Je les avais notés pour mieux organiser mon travail photographique.",

        "I02":
        "Je ne savais pas que les caméras avaient été désactivées. Je n'ai aucun contrôle sur le système de surveillance."
    }

    # =========================
    # ZIKO MOSAWI
    # =========================

    reactions_ziko = {

        "I05":
        "Ces traces pourraient correspondre au bruit que j'ai entendu dans la galerie. Mais je ne peux pas affirmer que c'est le même chariot."
    }

    # =========================
    # SOULEYMAN MAHAMAT ADOUM
    # =========================

    reactions_souleyman = {

        "I03":
        "Oui, c'est bien mon chariot. J'ai dû le laisser dans la galerie pendant mon travail. Je ne vois pas ce qu'il y a de suspect.",

        "I08":
        "Je... Oui, il est possible que ce mégot soit à moi. Il m'arrive de fumer pendant mes pauses, mais cela n'a rien à voir avec le vol."
    }

    # =========================
    # AFFECTATION AUX SUSPECTS
    # =========================

    suspects["securite"]["personnage"].setReactions(reactions_anas)

    suspects["restaurateur"]["personnage"].setReactions(reactions_jeudy)

    suspects["photographe"]["personnage"].setReactions(reactions_yanis)

    suspects["guide"]["personnage"].setReactions(reactions_ziko)

    suspects["agent"]["personnage"].setReactions(reactions_souleyman)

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
                    #touche f : fouiller la salle
                    elif event.key == pygame.K_f:
                        self.fouiller()
                    #touche h : montrer les emplacements des indices (réglage)
                    elif event.key == pygame.K_h:
                        self.afficher_positions = not self.afficher_positions

                #quand un indice est affiché : Entrée, Espace ou Échap pour continuer
                elif self.etat == "indice":
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE or event.key == pygame.K_ESCAPE:
                        self.etat = "jeu"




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

            #le message de fouille disparait après quelques secondes
            if self.compteur_message > 0:
                self.compteur_message -= 1
            if self.attente_fouille > 0:
                self.attente_fouille -= 1
        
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
        elif self.etat == "indice":
            self.dessiner_jeu()
            self.dessiner_indice()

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

        #affiche les suspects qui se trouvent dans la salle actuelle
        #on cherche la clé de la salle actuelle dans le dictionnaire
        cle_salle_actuelle = None

        for cle, lieu in self.Lieu.items():
            if lieu is self.lieu_actuel:
                cle_salle_actuelle = cle
                break

        #on affiche uniquement les suspects de cette salle
        for donnees in self.suspects.values():
            if donnees["salle"] == cle_salle_actuelle:
                donnees["personnage"].afficher(self.ecran)

        #affiche le detective devant le decor 
        self.detective.afficher(self.ecran)

        #mode réglage : montre où sont les indices de la salle (touche H)
        if self.afficher_positions:
            nom_lieu = self.noms_lieux[cle_salle_actuelle]
            for indice in self.indices:
                if indice.getLieu() == nom_lieu:
                    position = self.positions_indices[indice.getCode()]
                    pygame.draw.circle(self.ecran, (0, 255, 0), position, self.rayon_trouver, 2)
                    texte = self.police_petite.render(indice.getCode(), True, (0, 255, 0))
                    self.ecran.blit(texte, (position[0] - 12, position[1] - 8))

        #indication des touches
        aide = "F : fouiller   A : changer de salle   Indices trouvés : " + str(len(self.carnet)) + "/" + str(len(self.indices))
        self.ecran.blit(self.police_petite.render(aide, True, (255, 255, 255)), (20, 16))

        #message de fouille
        if self.compteur_message > 0:
            fond = pygame.Surface((self.largeur - 80, 130))
            fond.fill((0, 0, 0))
            fond.set_alpha(210)
            self.ecran.blit(fond, (40, self.hauteur - 170))
            pygame.draw.rect(self.ecran, (255, 220, 0), (40, self.hauteur - 170, self.largeur - 80, 130), 2)
            lignes = self.decouper(self.message_jeu, self.police_petite, self.largeur - 110)
            for i in range(len(lignes)):
                surface = self.police_petite.render(lignes[i], True, (255, 255, 255))
                self.ecran.blit(surface, (55, self.hauteur - 155 + i * 26))
    
    #---------------------JONATHAN----------------------------

    #---------------------FOUILLE DES INDICES----------------------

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

        #on cherche la salle actuelle
        cle_salle = None
        for cle, lieu in self.Lieu.items():
            if lieu is self.lieu_actuel:
                cle_salle = cle
        nom_lieu = self.noms_lieux[cle_salle]

        #centre du détective
        centre_x = self.detective.x + self.detective.image.get_width() // 2
        centre_y = self.detective.y + self.detective.image.get_height() // 2

        #indice non trouvé le plus proche (seulement ceux débloqués par les indices déjà trouvés)
        plus_proche = None
        distance_min = 100000
        for indice in self.indices:
            if indice.getLieu() == nom_lieu and not indice.getEstCollecte():
                if indice.est_accessible(list(self.carnet.keys())):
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
            self.carnet[plus_proche.getCode()] = plus_proche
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
                image = pygame.image.load(self.chemin("images", "indices", code + "_128.png")).convert_alpha()
                self.icones[code] = image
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

        titre = self.police_petite.render("INDICE TROUVÉ", True, (255, 220, 0))
        self.ecran.blit(titre, (x + 25, y + 20))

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
            surface = self.police_intro.render(lignes[i], True, (255, 255, 255))
            self.ecran.blit(surface, (x + 25, y + 235 + i * 40))

        aide = self.police_petite.render("Entrée : continuer", True, (180, 180, 180))
        self.ecran.blit(aide, (x + largeur - aide.get_width() - 25, y + hauteur - 40))

    #---------------------FIN FOUILLE------------------------------

    def lancer(self):
        while self.en_cours:
            self.gerer_evenements()
            self.mettre_a_jour()
            self.dessiner()
            pygame.display.flip()
            self.horloge.tick(60)  # limite à 60 images par seconde

        pygame.quit()
