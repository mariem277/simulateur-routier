from exceptions import CalculStatistiqueError

class Analyseur:

    def calcul_moyenne_vitesse(self, route):
        try:
            if len(route.vehicles) == 0:
                raise CalculStatistiqueError("Impossible de calculer la vitesse moyenne : route vide.")

            return sum(v.speed for v in route.vehicles) / len(route.vehicles)

        except Exception as e:
            print(f"[Erreur Analyseur.calcul_moyenne_vitesse] {e}")
            return 0
