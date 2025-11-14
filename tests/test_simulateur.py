from models.reseau import ReseauRoutier
from core.simulateur import Simulateur
from models.route import Route
from models.vehicule import Vehicule

def test_vehicle_moves():
    r = ReseauRoutier()
    r.routes['R'] = Route('R','r',100,50)
    v = Vehicule('V1', r.routes['R'], position_m=0.0, speed_m_s=0.0, desired_speed_kmh=36)
    r.routes['R'].ajouter_vehicule(v)
    r.routes['R'].mettre_a_jour_vehicules(dt=1.0, reseau=r)
    assert v.position > 0.0

def test_initialisation_simulateur():
    simu = Simulateur(fichier_config="data/config_reseau.json")
    assert len(simu.reseau.routes) > 0

def test_execution_simulation():
    simu = Simulateur(fichier_config="data/config_reseau.json")
    simu.lancer_simulation(n_tours=5, delta_t=60)
    assert len(simu.stats) == 5