from modeles.personnage import Personnage

#un suspect est un personnage avec un alibi, un secret et un role (voleur, témoin ou innocent)
class Suspect(Personnage) :

    def __init__(self, nom, description, age, profession, alibi,
                 alibi_est_vrai, secret, role, presentation, nervosite) :
        super().__init__(nom, description, age, profession)
        #tous les attributs sont privés, on passe par les getters et les setters
        self.__alibi = alibi
        self.__alibi_est_vrai = alibi_est_vrai
        self.__secret = secret
        self.setRole(role)
        self.__presentation = presentation
        self.setNervosite(nervosite)
        #les questions qu'on peut lui poser et ses réactions aux indices (code de l'indice -> réplique)
        self.__questions = []
        self.__reactions = {}
        #les indices qu'on lui a déjà montrés, comme ça on ne peut pas lui montrer deux fois le même
        self.__indices_confrontes = set()
        #les indices qui le concernent, on les remplit quand il réagit à un indice
        self.__indices_lies = []

    def getAlibi(self) :
        return self.__alibi

    def setAlibi(self, alibi) :
        #tous les attributs sont privés, on passe par les getters et les setters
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

    #on vérifie que le role est bien un des trois possibles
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

    #la nervosité va de 0 à 5, sinon erreur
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

    #phrase qu'il dit quand on lui parle pour la première fois
    def se_presenter(self) :
        return self.getNom() + " : " + self.__presentation

    #vrai seulement si c'est un des deux voleurs
    def est_coupable(self) :
        return self.__role == "voleur"

    #ajoute une question à sa liste
    def ajouter_question(self, question) :
        self.__questions.append(question)

    #quand on lui montre l'indice qui a ce code, il répond cette réplique
    def ajouter_reaction(self, code, replique) :
        self.__reactions[code] = replique

    
    #on garde que les questions pas encore posées, et dont l'indice requis a déjà été trouvé (ou qui n'en demandent pas)
    def questions_disponibles(self, codes_connus) :
        disponibles = []
        for question in self.__questions :
            requis = question.indice_requis
            if not question.deja_posee:   
             if requis is None or requis in codes_connus :
                disponibles.append(question)
        return disponibles
    #on marque la question comme posée et on renvoie sa réponse
    def repondre(self, question) :
        question.deja_posee=True
        return question.reponse

    #quand on lui montre un indice :
    #- déjà montré -> il le dit
    #- il a une réaction pour cet indice -> sa nervosité monte de 1 (5 maximum) et on lie l'indice à lui
    #- sinon -> il ne sait pas de quoi on parle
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

    #on ajoute l'indice à sa liste seulement s'il n'y est pas déjà
    def lier_indice(self, indice) :
        if indice not in self.__indices_lies :
            self.__indices_lies.append(indice)

    #résumé du suspect pour l'afficher, sans le rôle ni le secret pour ne pas donner la réponse au joueur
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
