class Enquete:

    def __init__(self, titre, suspects, coupables):
        self.titre = titre
        self.suspects = suspects      # les identifiants des suspects qu'on peut accuser
        self.coupables = coupables    # les identifiants des deux vrais coupables
        self.resolue = False
        
    def verifier_coupables(self, accuses):
        # vrai seulement si les suspects accusés sont exactement les coupables
        # (l'ordre n'a pas d'importance)
        if len(accuses) != len(self.coupables):
            return False
        

        reussi = set(accuses) == set(self.coupables)
        self.resolue = reussi
        return reussi
        if self.resolue:
            print("Enquête résolue Bravoo!")
