from modeles.personnage import Personnage

class Suspect(Personnage) :

    def __init__(self, nom, description, age, profession, alibi,
                 alibi_est_vrai, secret, role, presentation, nervosite) :
        super().__init__(nom, description, age, profession)
        self.__alibi = alibi
        self.__alibi_est_vrai = alibi_est_vrai
        self.__secret = secret
        self.setRole(role)
        self.__presentation = presentation
        self.setNervosite(nervosite)
        self.__questions = []
        self.__reactions = {}
        self.__indices_confrontes = set()
        self.__indices_lies = []

    def getAlibi(self) :
        return self.__alibi

    def setAlibi(self, alibi) :
        self.__alibi = alibi

    def getAlibiEstVrai(self) :
        return self.__alibi_est_vrai

    def setAlibiEstVrai(self, alibi_est_vrai) :
        self.__alibi_est_vrai = alibi_est_vrai

    def getSecret(self) :
        return self.__secret

    def setSecret(self, secret) :
        self.__secret = secret

    def getRole(self) :
        return self.__role

    def setRole(self, role) :
        if role not in ["voleur", "témoin", "innocent"] :
            raise ValueError("Rôle invalide : " + str(role))
        self.__role = role

    def getPresentation(self) :
        return self.__presentation

    def setPresentation(self, presentation) :
        self.__presentation = presentation

    def getNervosite(self) :
        return self.__nervosite

    def setNervosite(self, nervosite) :
        if nervosite < 0 or nervosite > 5 :
            raise ValueError("La nervosité doit être entre 0 et 5")
        self.__nervosite = nervosite

    def getQuestions(self) :
        return self.__questions

    def setQuestions(self, questions) :
        self.__questions = questions

    def getReactions(self) :
        return self.__reactions

    def setReactions(self, reactions) :
        self.__reactions = reactions

    def getIndicesConfrontes(self) :
        return self.__indices_confrontes

    def setIndicesConfrontes(self, indices_confrontes) :
        self.__indices_confrontes = indices_confrontes

    def getIndicesLies(self) :
        return self.__indices_lies

    def setIndicesLies(self, indices_lies) :
        self.__indices_lies = indices_lies

    def se_presenter(self) :
        return self.getNom() + " : " + self.__presentation

    def est_coupable(self) :
        return self.__role == "voleur"

    def ajouter_question(self, question) :
        self.__questions.append(question)

    def ajouter_reaction(self, code, replique) :
        self.__reactions[code] = replique

    
    def questions_disponibles(self, codes_connus) :
        disponibles = []
        for question in self.__questions :
            requis = question.indice_requis
            if not question.deja_posee:   
             if requis is None or requis in codes_connus :
                disponibles.append(question)
        return disponibles
    def repondre(self, question) :
        question.deja_posee=True
        return question.reponse

    def reagir(self, indice) :
        code = indice.getCode()
        if code in self.__indices_confrontes :
            return "Vous m'avez déjà montré cela."
        self.__indices_confrontes.add(code)
        if code in self.__reactions :
            if self.__nervosite < 5 :
                self.__nervosite = self.__nervosite + 1
            indice.associer_suspect(self)
            return self.__reactions[code]
        return "Cela ne me dit rien."

    def lier_indice(self, indice) :
        if indice not in self.__indices_lies :
            self.__indices_lies.append(indice)

    def fiche(self) :
        texte = "Nom : " + self.getNom() + "\n"
        texte = texte + "Âge : " + str(self.getAge()) + " ans\n"
        texte = texte + "Profession : " + self.getProfession() + "\n"
        texte = texte + "Description : " + self.getDescription() + "\n"
        texte = texte + "Alibi : " + self.__alibi + "\n"
        texte = texte + "Nervosité : " + str(self.__nervosite) + "/5\n"
        texte = texte + "Indices liés :"
        if len(self.__indices_lies) == 0 :
            texte = texte + " aucun"
        for indice in self.__indices_lies :
            texte = texte + "\n- " + indice.getNom()
        return texte
