from indice_jeu import Indice


def creer_indices() :
    indices = []

    indices.append(Indice(
        "I01", "Cadre décroché proprement",
        "Le tableau a été décroché avec soin : les crochets sont intacts et aucune vitre n'est brisée. Le voleur connaissait le système d'accroche.",
        "moyenne", "Salle de la Joconde",
        ["Jeudy Jonathan"], None, False))

    indices.append(Indice(
        "I02", "Journal des caméras coupées",
        "Le journal du système, rangé dans le local technique, montre que les caméras du musée se sont éteintes à 21h38, sept minutes avant l'alarme.",
        "élevée", "Local technique",
        ["Anas Ennassiri"], "I01", False))

    indices.append(Indice(
        "I03", "Chariot de ménage abandonné",
        "Un chariot d'entretien a été laissé dans la galerie, près de la salle du vol. Une étiquette porte le nom de Souleyman Mahamat Adoum.",
        "faible", "Galerie",
        ["Souleyman Mahamat Adoum"], None, True))

    indices.append(Indice(
        "I04", "Plan annoté du musée",
        "Un plan du musée oublié sur un banc, couvert de croix et de notes au crayon. Plusieurs croix sont placées sur les emplacements des caméras.",
        "faible", "Salle de la Joconde",
        ["Yanis Terkmani"], None, True))

    indices.append(Indice(
        "I05", "Traces de roulettes",
        "Deux traces parallèles de roulettes sur le parquet partent du cadre vide et filent vers la galerie.",
        "moyenne", "Salle de la Joconde",
        ["Anas Ennassiri"], "I01", False))

    indices.append(Indice(
        "I06", "Gants blancs de restauration",
        "Une paire de gants blancs jetée derrière un établi de restauration, avec des traces de poussière dorée, comme celle d'un cadre ancien.",
        "élevée", "Salle des statues",
        ["Jeudy Jonathan"], "I01", False))

    indices.append(Indice(
        "I07", "Badge d'Anas au sous-sol",
        "Le registre des badges, dans le local technique, indique que celui d'Anas Ennassiri a ouvert la porte du sous-sol à 21h49, quatre minutes après l'alarme.",
        "capitale", "Local technique",
        ["Anas Ennassiri"], "I02", False))

    indices.append(Indice(
        "I08", "Mégot près de la porte de service",
        "Un mégot encore tiède est écrasé près de la porte de service de la galerie. Quelqu'un a fumé ici très récemment.",
        "faible", "Galerie",
        ["Souleyman Mahamat Adoum"], "I03", False))

    indices.append(Indice(
        "I09", "Registre de restauration",
        "Le registre de restauration signale qu'une caisse « Restauration - fragile » a disparu ce soir. Elle devait rester près de l'établi.",
        "élevée", "Salle des statues",
        ["Jeudy Jonathan"], "I06", False))

    indices.append(Indice(
        "I10", "Faux bon de transfert",
        "Un bon de transfert signé à 21h50 est resté sur le bureau d'accueil de la galerie. La signature ressemble à celle de Jeudy Jonathan, mais le bon n'a aucun numéro de commande.",
        "capitale", "Galerie",
        ["Jeudy Jonathan"], "I09", False))

    indices.append(Indice(
        "I11", "Rayure sur la porte du sous-sol",
        "Une longue rayure fraîche sur la porte du sous-sol, à la hauteur d'une caisse qu'on aurait poussée de force.",
        "élevée", "Local technique",
        ["Anas Ennassiri"], "I07", False))

    indices.append(Indice(
        "I12", "Caisse « Restauration - fragile »",
        "Au fond du local technique, dans la réserve R-12, une caisse est dissimulée sous une bâche. À l'intérieur, la Joconde, intacte.",
        "capitale", "Local technique",
        ["Anas Ennassiri", "Jeudy Jonathan"], "I11", False))

    return indices
