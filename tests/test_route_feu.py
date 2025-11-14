from models.route import Route
from models.feu_rouge import FeuRouge
from models.vehicule import Vehicule

def test_arret_au_feu_rouge():
    route = Route(longueur=200)
    feu = FeuRouge(cycle=5)
    route.ajouter_feu_rouge(feu, position=50)

    v = Vehicule("V1", route, position=40, speed_m_s=15, desired_speed_kmh=50)
    route.vehicules.append(v)

    # feu rouge → le véhicule doit s'arrêter
    feu._etat = "rouge"  # forcé
    route.update(dt=1)

    assert v.position < 50  # la position ne dépasse pas le feu
    assert v.speed == 0      # véhicule arrêté
