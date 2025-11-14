from exceptions import VitesseInvalideError, PositionInvalideError

class Vehicule:
    def __init__(self, id, route, position=0.0, speed=0.0):
        if speed < 0:
            raise VitesseInvalideError(f"Vitesse négative : {speed}")
        self.id = id
        self.route = route
        self.position = position
        self.speed = speed

    def avancer(self, dt):
        try:
            if self.speed < 0:
                raise VitesseInvalideError("La vitesse ne peut pas être négative.")

            self.position += self.speed * dt

            # empêcher de dépasser la route
            if self.position > self.route.length:
                self.position = self.route.length

        except Exception as e:
            print(f"[Erreur Vehicule.avancer] {e}")
