from exceptions import RoutePleineError, VehiculeDejaPresentError
from .feu_rouge import FeuRouge

class Route:

    def __init__(self, nom, length, capacite=10):
        self.nom = nom
        self.length = length
        self.capacite = capacite
        self.vehicles = []
        self.feu_rouge = None
        self.position_feu = None

    def ajouter_feu_rouge(self, feu: FeuRouge, position=100):
        self.feu_rouge = feu
        self.position_feu = position   

    def update(self, dt=1.0):
        # mise à jour du feu
        if self.feu_rouge:
            self.feu_rouge.avancer_temps(dt)

        # mise à jour des véhicules
        for v in self.vehicules:
            # vérifier arrêt au feu rouge
            if (
                self.feu_rouge
                and self.feu_rouge.etat == "rouge"
                and v.position < self.position_feu
                and v.position + v.speed * dt >= self.position_feu
            ):
                v.speed = 0  # arrêt complet
            else:
                v.avancer(dt)     

    def ajouter_vehicule(self, vehicule):
        try:
            # véhicule déjà présent
            if vehicule in self.vehicles:
                raise VehiculeDejaPresentError(
                    f"Le véhicule {vehicule.id} est déjà sur la route {self.nom}"
                )

            # route pleine
            if len(self.vehicles) >= self.capacite:
                raise RoutePleineError(
                    f"La route {self.nom} est pleine ({self.capacite} véhicules max)."
                )

            self.vehicles.append(vehicule)

        except Exception as e:
            print(f"[Erreur Route.ajouter_vehicule] {e}")
