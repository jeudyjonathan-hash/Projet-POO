class Indice :

    def __init__(self, code, nom, description, importance, lieu,
                 suspects_vises, indice_requis, est_fausse_piste) :
        self.__code = code
        self.__nom = nom
        self.__description = description
        self.setImportance(importance)
        self.__lieu = lieu
        self.__est_collecte = False
        self.__suspects_vises = suspects_vises
        self.__indice_requis = indice_requis
        self.__est_fausse_piste = est_fausse_piste
        self.__suspects = []

    def getCode(self) :
        return self.__code

    def setCode(self, code) :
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

    def collecter(self) :
        self.__est_collecte = True

    def associer_suspect(self, suspect) :
        if suspect not in self.__suspects :
            self.__suspects.append(suspect)
        suspect.lier_indice(self)

    def est_accessible(self, codes_connus) :
        if self.__indice_requis is None :
            return True
        return self.__indice_requis in codes_connus

    def etoiles(self) :
        niveaux = ["faible", "moyenne", "élevée", "capitale"]
        nombre = niveaux.index(self.__importance) + 1
        texte = ""
        for i in range(nombre) :
            texte = texte + "★"
        return texte

    def fiche(self) :
        texte = "Indice : " + self.__nom + "\n"
        texte = texte + "Lieu : " + self.__lieu + "\n"
        texte = texte + "Importance : " + self.etoiles() + "\n"
        texte = texte + "Description : " + self.__description
        return texte
