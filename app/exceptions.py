class RegleNonRespectee(Exception):
    """Une règle métier empêche l'inscription."""
    pass


class Conflit(Exception):
    """Un conflit empêche l'inscription."""
    pass