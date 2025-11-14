from models.reseau import ReseauRoutier
from core.analyseur import Analyseur
from io_utils.export import Exporter
from io_utils.affichage import Affichage
from models.vehicule import Vehicule

import os
import json
from exceptions import ConfigInvalideError  # ✅ correction


class Simulateur:

    def __init__(self, chemin_config):
        self.chemin_config = chemin_config
        self.reseau = None
        self.analyseur = Analyseur()
        self.exporter = Exporter()
        self.aff = Affichage()
        self.stats = []
        self.current_time = 0

    # ✅ Chargement configuration avec gestion d'erreurs
    def charger_configuration(self):
        try:
            with open(self.chemin_config, "r") as f:
                config = json.load(f)
            return config

        except FileNotFoundError:
            raise FileNotFoundError("Le fichier config_reseau.json est introuvable.")

        except json.JSONDecodeError:
            raise ConfigInvalideError("Le fichier JSON est mal formé.")

    def lancer_simulation(self, iterations=100, delta_t=60):
        if iterations <= 0:
            raise ValueError("Le nombre d'itérations doit être > 0.")
        if delta_t <= 0:
            raise ValueError("delta_t doit être > 0.")

        config = self.charger_configuration()

        # ✅ Création réseau
        self.reseau = ReseauRoutier()
        for r in config["routes"]:
            self.reseau.ajouter_route(r["nom"], r["length"], capacite=r["capacite"])

        # ✅ Boucle principale
        for step in range(iterations):
            self.current_time = step * delta_t

            # ✅ Ajouter des véhicules automatiquement toutes les 5 itérations
            if step % 5 == 0:
                try:
                    new_id = f"V{step}"
                    route = self.reseau.routes["R1"]
                    v = Vehicule(new_id, route, position=0, speed=5)
                    route.ajouter_vehicule(v)
                except Exception as e:
                    print(f"[Erreur ajout auto véhicule] {e}")

            # ✅ Mise à jour des véhicules
            for route in list(self.reseau.routes.values()):
                route.mettre_a_jour_vehicules(delta_t, reseau=self.reseau)

            # ✅ Calcul stats
            stat = self.analyseur.compute(self.current_time, self.reseau)
            self.stats.append(stat)

            # ✅ Affichage console
            self.aff.print_step(self.current_time, stat)

        # ✅ Export CSV
        os.makedirs("results", exist_ok=True)
        self.exporter.export_stats(self.stats, "results/stats.csv")

        return self.stats
