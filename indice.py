#un indice est quelque chose que le détective peut trouver dans une salle, avec une importance et parfois un autre indice à trouver avant
class Indice :

    def __init__(self, code, nom, description, importance, lieu,
                 suspects_vises, indice_requis, est_fausse_piste) :
        #tous les attributs sont privés, on passe par les getters et les setters
        self.__code = code
        self.__nom = nom
        self.__description = description
        self.setImportance(importance)
        self.__lieu = lieu
        #au début l'indice n'est pas encore trouvé
        self.__est_collecte = False
        #suspects_vises : les suspects que l'indice concerne ; indice_requis : le code de l'indice à trouver avant (None s'il n'y en a pas)
        self.__suspects_vises = suspects_vises
        self.__indice_requis = indice_requis
        self.__est_fausse_piste = est_fausse_piste
        #les suspects qui ont vraiment réagi à cet indice, on les ajoute pendant l'interrogatoire
        self.__suspects = []

    def getCode(self) :
        return self.__code

    def setCode(self, code) :
        #tous les attributs sont privés, on passe par les getters et les setters
        self.__code = code

    def getNom(self) :
        return self.__nom

    def setNom(self, nom) :
        self.__nom = nom

    def getDescription(self) :
        return self.__description

    def setDescription(self, description) :
        self.__description = description

    def getImportance(self) :
        return self.__importance

    #on vérifie que l'importance est une des quatre possibles
    def setImportance(self, importance) :
        if importance not in ["faible", "moyenne", "élevée", "capitale"] :
            raise ValueError("Importance invalide : " + str(importance))
        self.__importance = importance

    def getLieu(self) :
        return self.__lieu

    def setLieu(self, lieu) :
        self.__lieu = lieu

    def getEstCollecte(self) :
        return self.__est_collecte

    def setEstCollecte(self, est_collecte) :
        self.__est_collecte = est_collecte

    def getSuspectsVises(self) :
        return self.__suspects_vises

    def setSuspectsVises(self, suspects_vises) :
        #suspects_vises : les suspects que l'indice concerne ; indice_requis : le code de l'indice à trouver avant (None s'il n'y en a pas)
        self.__suspects_vises = suspects_vises

    def getIndiceRequis(self) :
        return self.__indice_requis

    def setIndiceRequis(self, indice_requis) :
        self.__indice_requis = indice_requis

    def getEstFaussePiste(self) :
        return self.__est_fausse_piste

    def setEstFaussePiste(self, est_fausse_piste) :
        self.__est_fausse_piste = est_fausse_piste

    def getSuspects(self) :
        return self.__suspects

    def setSuspects(self, suspects) :
        self.__suspects = suspects

    #appelé quand le détective trouve l'indice
    def collecter(self) :
        self.__est_collecte = True

    #lie l'indice et le suspect dans les deux sens (le suspect connait l'indice et l'indice connait le suspect)
    def associer_suspect(self, suspect) :
        if suspect not in self.__suspects :
            self.__suspects.append(suspect)
        suspect.lier_indice(self)

    #vrai si l'indice n'a pas besoin d'un autre indice, ou si cet autre indice est déjà dans le carnet
    def est_accessible(self, codes_connus) :
        if self.__indice_requis is None :
            return True
        return self.__indice_requis in codes_connus

    #1 étoile pour faible, jusqu'à 4 pour capitale
    def etoiles(self) :
        niveaux = ["faible", "moyenne", "élevée", "capitale"]
        nombre = niveaux.index(self.__importance) + 1
        texte = ""
        for i in range(nombre) :
            texte = texte + "★"
        return texte

    #le texte à afficher pour l'indice (sans dire si c'est une fausse piste)
    def fiche(self) :
        texte = "Indice : " + self.__nom + "\n"
        texte = texte + "Lieu : " + self.__lieu + "\n"
        texte = texte + "Importance : " + self.etoiles() + "\n"
        texte = texte + "Description : " + self.__description
        return texte
