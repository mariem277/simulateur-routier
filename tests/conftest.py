import pytest
from models.route import Route
from models.vehicule import Vehicule
from models.reseau import ReseauRoutier

@pytest.fixture
def route_simple():
    return Route("R1", name="Route Test", length_m=1000, speed_limit_kmh=50)

@pytest.fixture
def vehicule_exemple(route_simple):
    v = Vehicule("V1", route=route_simple, position_m=0, speed_m_s=5)
    route_simple.ajouter_vehicule(v)  
    return v

@pytest.fixture
def reseau_simple(route_simple, vehicule_exemple):
    reseau = ReseauRoutier()
    reseau.routes["R1"] = route_simple
    return reseau
