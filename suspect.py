from modeles.personnage import Personnage
class Suspect(Personnage):
    def __init(self, nom, description, age, profession,alibi
               , alibi_est_vrai, secret, role, presentation
               , nervosite) :
        super().__init__(nom, description, age, profession)
        self.__alibi = alibi
        self.__alibi_est_vrai = alibi_est_vrai
        self.__secret = secret
        self.__role = role
        self.__presentation = presentation  #une petite presentation sur le suspect
        self.setNervosite(nervosite)        # l'element cle 
        self.__questions = []   
        self.reactions = {}     #code d'indice -> replique
        self.__indices_confrontes = set()  #code deja montres
        self.__indices_lies = []    #objets indice

    def getAlibi(self) :
        return self.__alibi
    def setAlibi(self, alibi) :
        self.__alibi = alibi

    def getAlibiEstVrai(self):
        return self.__alibi_est_vrai
    def setAlibiEstVrai(self, alibi_est_vrai):
        self.__alibi_est_vrai = alibi_est_vrai

    def getSecret(self):
        return self.__secret
    def setSecret(self, secret):
        self.__secret = secret

    def getRole(self) :
        return self.__role
    def setRole(self, role):
        self.__role = role

    
    def setNervosite(self, nervosite):
        if nervosite < 0 or nervosite > 5 :
            raise ValueError("La nervosite doit etre entre 0 et 5")
        self.__nervosite = nervosite

    def getQuestions(self, questions) :
        return self.__questions

    def getReactions(self):
        return self.__reactions
    def setReactions(self, reactions):
        self.__reactions = reactions

    def getIndicesConfrontes(self):
        return self.__indices_confrontes
    def setIndicesConfrontes(self, indices_confrontes):
        self.__indices_confrontes = indices_confrontes

    def getIndicesLies(self):
        return self.__indices_lies 
    def setIndicesLies(self, indices_lies):
        self.__indices_lies= indices_lies

    
    

