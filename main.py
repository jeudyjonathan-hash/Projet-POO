import pygame

pygame.init()

#variables 
largeur = 1024
hauteur = 704  
#couleur = (110, 40, 40) # couleur je sais pas quoi mettre
police = pygame.font.SysFont(None , 40) #police
etat = "menu" #pour l'intro du jeu
compteur_intro = 0 #pour l'animation de l'intro
horloge = pygame.time.Clock() #pour l'animation de l'intro
# taille de l'écran
ecran = pygame.display.set_mode((largeur, hauteur))  


# l'iamge de font du jeu
image_fond = pygame.image.load("images/menu.png").convert()
image_fond = pygame.transform.scale(image_fond, (largeur, hauteur)) # image prend la taille de l'écran

#l'image de l'intro du jeu
image_intro = pygame.image.load("images/image_intro.png").convert()
image_intro = pygame.transform.scale(image_intro, (largeur, hauteur))


# les textes de l'intro
duree_intro = 30  # durée de l'intro en secondes
police_intro = pygame.font.SysFont(None, 36)   # police des textes de l'intro
police_petite = pygame.font.SysFont(None, 24)  # police de l'indication en bas

# chaque élément de la liste est un écran, et chaque écran est une liste de lignes
textes_intro = [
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
duree_ecran = (duree_intro * 60) // len(textes_intro)

# voile sombre pour mieux lire les textes sur l'image
voile = pygame.Surface((largeur, hauteur))
voile.fill((0, 0, 0))
voile.set_alpha(150)  # plus le nombre est grand, plus c'est sombre


# les buttons du menu
largeur_button = 250
hauteur_button = 60
x=(largeur - largeur_button) // 2
y=330

button1 = pygame.Rect(x, y, largeur_button, hauteur_button)
button2 = pygame.Rect(x, y + hauteur_button + 20, largeur_button, hauteur_button)


running = True

while running:


    #position du souris
    position_du_souris = pygame.mouse.get_pos() 
    if button1.collidepoint(position_du_souris):
        couleur = (150, 50, 50) # couleur du button quand la souris est dessus
    else:
        couleur = (110, 40, 40) # couleur du button quand la souris est pas dessus
    if button2.collidepoint(position_du_souris):
        couleur2 = (150, 50, 50) # couleur du button quand la souris est dessus
    else:
        couleur2 = (110, 40, 40) # couleur du button quand la souris est pas dessus

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # les clics sur les buttons marchent seulement dans le menu
            if etat == "menu":
                if button1.collidepoint(event.pos):
                    etat = "intro"
                    compteur_intro = 0  # l'intro recommence au début
                elif button2.collidepoint(event.pos):
                    print("Quitter")
                    running = False
        elif event.type == pygame.KEYDOWN:
            # les touches marchent seulement pendant l'intro
            if etat == "intro":
                if event.key == pygame.K_ESCAPE:
                    etat = "jeu"  # Échap : passer l'intro
                    compteur_intro = 0
                elif event.key == pygame.K_RETURN:
                    # Entrée : passer à l'écran de texte suivant
                    numero_actuel = compteur_intro // duree_ecran
                    if numero_actuel >= len(textes_intro) - 1:
                        etat = "jeu"  # on était sur le dernier écran
                        compteur_intro = 0
                    else:
                        compteur_intro = (numero_actuel + 1) * duree_ecran

    ecran.blit(image_fond, (0, 0)) #affiche

    if etat == "menu":
        # dessiner les buttons
        pygame.draw.rect(ecran, couleur, button1, border_radius = 8)  
        pygame.draw.rect(ecran, couleur2, button2, border_radius = 8)

        # les textes des buttons
        #button1
        surface_jouer = police.render("Jouer", True, (255, 255, 255))
        rect_jouer = surface_jouer.get_rect(center=button1.center)
        ecran.blit(surface_jouer, rect_jouer)

        #button2 
        surface_quitter = police.render("Quitter", True, (255, 255, 255))
        rect_quitter = surface_quitter.get_rect(center=button2.center)
        ecran.blit(surface_quitter, rect_quitter)

    elif etat == "intro":
        # afficher l'image de l'intro avec le voile sombre par-dessus
        ecran.blit(image_intro, (0, 0))
        ecran.blit(voile, (0, 0))

        compteur_intro += 1  # le compteur compte les images (60 par seconde)

        # quel écran de texte afficher ? (min évite l'IndexError à la toute fin)
        numero = min(compteur_intro // duree_ecran, len(textes_intro) - 1)
        lignes = textes_intro[numero]

        # position dans l'écran actuel, pour le fondu des textes
        position = compteur_intro % duree_ecran
        if position < 30:
            alpha = position * 255 // 30  # le texte apparait
        elif position > duree_ecran - 30:
            alpha = (duree_ecran - position) * 255 // 30  # le texte disparait
        else:
            alpha = 255  # le texte est bien visible

        # afficher les lignes de l'écran, centrées
        espacement = 50
        y_depart = hauteur // 2 - (len(lignes) * espacement) // 2
        for i, ligne in enumerate(lignes):
            surface_ligne = police_intro.render(ligne, True, (255, 255, 255))
            surface_ligne.set_alpha(alpha)
            rect_ligne = surface_ligne.get_rect(center=(largeur // 2, y_depart + i * espacement))
            ecran.blit(surface_ligne, rect_ligne)

        # l'indication en bas de l'écran
        surface_aide = police_petite.render("Entrée : continuer   Échap : passer l'intro", True, (180, 180, 180))
        ecran.blit(surface_aide, surface_aide.get_rect(center=(largeur // 2, hauteur - 40)))

        # après 30 secondes (60 FPS * 30 secondes = 1800 images), passer à l'état du jeu
        if compteur_intro > duree_intro * 60: 
            etat = "jeu"  # passer à l'état du jeu 
            compteur_intro = 0  # réinitialiser le compteur

    elif etat == "jeu":
        # écran provisoire en attendant le vrai jeu
        ecran.fill((255, 10, 0))  
    
    horloge.tick(60)  # limiter à 60 FPS
    pygame.display.flip() #rafraichis l'ecran
         

pygame.quit()
