

from question import Question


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
    # Yanis  - PHOTOGRAPHE
    # =========================

    questions_franck = [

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

    suspects["photographe"]["personnage"].setQuestions(questions_franck)

    suspects["guide"]["personnage"].setQuestions(questions_ziko)

    suspects["agent"]["personnage"].setQuestions(questions_souleyman)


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

    reactions_franck = {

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

    suspects["photographe"]["personnage"].setReactions(reactions_franck)

    suspects["guide"]["personnage"].setReactions(reactions_ziko)

    suspects["agent"]["personnage"].setReactions(reactions_souleyman)

from interrogatoire import Interrogatoire


def creer_interrogatoires(suspects, detective, indices):

    interrogatoires = {}

    for cle, infos in suspects.items():

        suspect = infos["personnage"]

        interrogatoires[cle] = Interrogatoire(
            detective,
            suspect,
            indices
        )

    return interrogatoires
def lancer_interrogatoire(interrogatoire, nom_suspect):

    print("\n" + "=" * 45)
    print(f"INTERROGATOIRE : {nom_suspect}")
    print("=" * 45)

    while True:

        # Afficher les questions disponibles
        questions = interrogatoire.questions_disponibles()

        if not questions:
            print("\nAucune question disponible.")
            break

        print("\nQuestions disponibles :")

        for i, question in enumerate(questions, 1):
            print(f"{i}. [{question.code}] {question.texte}")

        print("0. Terminer l'interrogatoire")

        choix = input("\nVotre choix : ")

        if choix == "0":
            break

        if not choix.isdigit() or not (1 <= int(choix) <= len(questions)):
            print("Choix invalide.")
            continue

        question = questions[int(choix) - 1]

        # Poser la question
        print(f"\nDétective : {question.texte}")

        reponse = interrogatoire.poser_question(question)

        print(f"{nom_suspect} : {reponse}")

        # Vérifier les confrontations disponibles
        confrontations = interrogatoire.confrontations_disponibles()

        if confrontations:

            print("\nUne contradiction peut être révélée !")

            for i, q in enumerate(confrontations, 1):
                print(f"{i}. Confronter la réponse à {q.code}")

            print("0. Ne pas confronter")

            choix_conf = input("\nVotre choix : ")

            if choix_conf.isdigit() and 1 <= int(choix_conf) <= len(confrontations):

                question_conf = confrontations[int(choix_conf) - 1]

                reaction, nouvel_indice = interrogatoire.confronter(question_conf)

                print(f"\nDétective : Votre réponse est contredite par les preuves.")
                print(f"{nom_suspect} : {reaction}")

                print("\nUn nouvel indice a été découvert !")
                print(f"Code : {nouvel_indice.getCode()}")

    print("\nFin de l'interrogatoire.")

from suspect import Suspect

def creer_suspects():

        # création des cinq suspects
        # chaque suspect possède une position et une salle

        suspects = {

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
                ),
                "salle": "galerie"
            },

            "photographe": {
                "personnage": Suspect(
                    "Franck",
                    "Il garde son appareil photo autour du cou, même en dehors du travail.",
                    34,
                    "Photographe",
                    "Je photographiais la salle des statues pour le catalogue du musée.",
                    True,
                    "Ses croix sur le plan marquent les angles morts des caméras, où il prenait des photos interdites.",
                    "témoin",
                    "Photographe du musée. Je suis là pour le catalogue, pas pour l'enquête.",
                    2,


                ),
                "salle": "joconde"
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

                ),
                "salle": "joconde"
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
                ),

                "salle": "statues"
            }

        }

        return suspects
