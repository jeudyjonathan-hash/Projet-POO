from typing import Optional
class Question:
 def __init__(self,
             code: str,
             texte: str,
             reponse: str,
             indice_requis: Optional[str]=None,
             indice_revele : Optional[str]=None,
             contredite_par: Optional[str]=None,
             ) -> None:
                  self.__code = code
                  self.__texte = texte
                  self.__reponse = reponse
                  self.__indice_requis= indice_requis
                  self.__indice_revele= indice_revele
                  self.__contredite_par= contredite_par
                  self.__deja_posee = False #une question neuve n'a jamais ete posee
 @property
 def code(self)->str:
    """identifiant unique de la question (ex. 'Q1')"""
    return self.__code
 @property
 def texte(self)->str:
    """Énoncé de la question posée au suspect."""
    return self.__texte
 @property
 def reponse(self)->str:
    """Réponse donnée par le suspect."""
    return self.__reponse
 @property
 def indice_requis(self)->Optional[str]:
    """Code de l'indice à connaître pour pouvoir poser la question.

        ``None`` : la question est toujours disponible.
        """
    return self.__indice_requis
 @property
 def indice_revele(self)->Optional[str]:
    """code de l'indice revele quand la question est posee (ou ``None``)"""
    return self.__indice_revele
 @property
 def contredite_par(self)->Optional[str]:
    """"Code de l'indice qui contredit la réponse (ou ``None``)."""
    return self.__contredite_par
 @property
 def deja_posee(self)->bool:
    """``True`` si la question a déjà été posée."""
    return self.__deja_posee
 @deja_posee.setter
 def deja_posee(self, val: bool)->None:
    self.__deja_posee = bool(val)
 def __str__(self)->str:
    return f"[{self.__code}] {self.__texte}"
 def __repr__(self)->str:
    return (
        f"Question(code={self.__code!r}, texte={self.__texte!r},"
        f"reponse={self.__reponse!r},"
        f"indice_requis={self.__indice_requis!r},"
        f"indice_revele={self.__indice_revele!r},"
        f"contredite_par={self.__contredite_par!r},"
        f"deja_posee={self.__deja_posee!r})"
    )
if __name__ == "__main__":
 q= Question(
    code="Q1",
    texte="Ou etiez-vous hier soir ?",
    reponse="A la bibliotheque, jusqu' a 22 h.",
    indice_requis=None,
    indice_revele="I3",
    contredite_par="I5"
)
 print(q) #[Q1] Ou etiez-vous hier soir ?
 print(q.deja_posee) #False
 q.deja_posee = True
 print(q.deja_posee) #True
 print(repr(q))

