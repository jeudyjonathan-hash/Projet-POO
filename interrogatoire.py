
from indice import Indice

class Interrogatoire:

    def __init__(self, detective, suspect, indices):
        self.__detective = detective
        self.__suspect = suspect
        self.__indices = indices

        # Codes des questions déjà confrontées
        self.__questions_confrontees = set()

    # --------------------------------------------------
    # Gestion des indices
    # --------------------------------------------------

    def codes_connus(self):
        """Retourne les codes des indices dans le carnet du détective."""
        return [
            indice.getCode()
            for indice in self.__detective.indices
        ]

    def trouver_indice(self, code):
        """Recherche un indice par son code dans tous les indices."""
        for indice in self.__indices:
            if indice.getCode() == code:
                return indice

        return None

    def ajouter_au_carnet(self, indice):
        """Ajoute un indice au carnet s'il n'y est pas déjà."""
        for indice_connu in self.__detective.indices:
            if indice_connu.getCode() == indice.getCode():
                return False

        indice.collecter()
        self.__detective.indices.append(indice)
        return True

    # --------------------------------------------------
    # Gestion des questions
    # --------------------------------------------------

    def questions_disponibles(self):
        """Retourne les questions accessibles du suspect."""
        codes = self.codes_connus()

        return self.__suspect.questions_disponibles(codes)

    def poser_question(self, question):
        """
        Pose une question au suspect.
        Retourne sa réponse et ajoute l'indice révélé,
        s'il existe.
        """

        if question not in self.questions_disponibles():
            raise ValueError("Cette question n'est pas disponible.")

        code_indice = question.indice_revele
        indice= None
        if code_indice is not None:
            indice = self.trouver_indice(code_indice)

            if indice is None:
                raise ValueError(
                    f"Indice {code_indice} introuvable."
                )
        # maintenant que tout est verifie, poser l question
        reponse=self.__suspect.repondre(question)
        if indice is not None:
            self.ajouter_au_carnet(indice)

        return reponse

    # --------------------------------------------------
    # Détection des contradictions
    # --------------------------------------------------

    def confrontations_disponibles(self):
        """
        Retourne les questions déjà posées dont les réponses
        sont contredites par un indice du carnet.
        """

        codes = self.codes_connus()
        confrontations = []

        for question in self.__suspect.getQuestions():

            code_contradiction = question.contredite_par

            if (
                question.deja_posee
                and code_contradiction is not None
                and code_contradiction in codes
                and question.code not in self.__questions_confrontees
            ):
                confrontations.append(question)

        return confrontations

    # --------------------------------------------------
    # Confrontation du suspect
    # --------------------------------------------------

    def confronter(self, question):
        """
        Confronte le suspect avec un indice qui contredit
        une réponse précédente.

        Crée un nouvel indice représentant la contradiction
        et l'ajoute au carnet du détective.
        """

        if question not in self.confrontations_disponibles():
            raise ValueError(
                "Cette question ne peut pas être confrontée."
            )

        code_original = question.contredite_par
        indice_original = self.trouver_indice(code_original)

        if indice_original is None:
            raise ValueError(
                f"Indice {code_original} introuvable."
            )

        # Presenter l'indice au suspect et recuperer sa reaction 
        reaction = self.__suspect.reagir(indice_original)      

        # Générer un code unique pour le nouvel indice
        code_nouveau = f"C_{question.code}"
        codes_existants = [
            indice.getCode() for indice in self.__indices
        ]
        codes_existants += self.codes_connus()

        suffixe = 1
        code_base = code_nouveau

        while code_nouveau in codes_existants:
            code_nouveau = f"{code_base}_{suffixe}"
            suffixe += 1

        # Créer l'indice représentant la contradiction
        indice_contradiction = Indice(
            code_nouveau,
            f"Contradiction : {question.code}",
            (
                f"La réponse du suspect à la question "
                f"{question.code} est contredite par l'indice "
                f"{code_original}."
            ),
            "élevée",
            "Interrogatoire",
            [self.__suspect],
            None,
            False
        )

        # Associer le nouvel indice au suspect
        indice_contradiction.associer_suspect(self.__suspect)

        # Ajouter le nouvel indice a tous les indices de detective
        self.__indices.append(indice_contradiction)
        # Ajouter le nouvel indice au carnet
        self.ajouter_au_carnet(indice_contradiction)

        # Mémoriser que cette question a été confrontée
        self.__questions_confrontees.add(question.code)

        return reaction,indice_contradiction
