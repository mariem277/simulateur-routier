class FeuRouge:
    def __init__(self, cycle=5):
        """
        cycle : durée en secondes de chaque état
        """
        self.cycle = cycle
        self.timer = 0
        self._etat = "rouge"  # états possibles: rouge → vert → orange → rouge

    @property
    def etat(self):
        return self._etat

    def avancer_temps(self, dt):
        self.timer += dt

        if self.timer >= self.cycle:
            self.timer = 0  # reset
            # changer d’état
            if self._etat == "rouge":
                self._etat = "vert"
            elif self._etat == "vert":
                self._etat = "orange"
            else:
                self._etat = "rouge"
