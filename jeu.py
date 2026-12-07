import pygame

#importe la classe lieu 
from lieu import Lieu 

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
        self.image_intro = pygame.image.load("images/image_intro.png").convert()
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
                "Une galerie avec plusieurs peintures "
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

    def mettre_a_jour(self):
        # pendant l'intro, le compteur compte les images (60 par seconde)
        if self.etat == "intro":
            self.compteur_intro += 1
            # après 30 secondes, passer à l'état du jeu
            if self.compteur_intro > self.duree_intro * 60:
                self.etat = "jeu"
                self.compteur_intro = 0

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

    def dessiner_jeu(self):
        # écran provisoire en attendant le vrai jeu
        self.ecran.fill((255, 10, 0))

    def lancer(self):
        while self.en_cours:
            self.gerer_evenements()
            self.mettre_a_jour()
            self.dessiner()
            pygame.display.flip()
            self.horloge.tick(60)  # limite à 60 images par seconde

        pygame.quit()