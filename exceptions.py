class VitesseInvalideError(ValueError):
    """Vitesse négative ou invalide."""
    pass

class PositionInvalideError(ValueError):
    """Position hors limites."""
    pass

class RoutePleineError(Exception):
    """Route saturée, impossible d'ajouter un véhicule."""
    pass

class VehiculeDejaPresentError(Exception):
    """Le véhicule est déjà sur la route."""
    pass

class ConfigInvalideError(Exception):
    """Erreur dans le fichier JSON ou données manquantes."""
    pass

class CalculStatistiqueError(ZeroDivisionError):
    """Erreur statistique : division par zéro ou route vide."""
    pass
