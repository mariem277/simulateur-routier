def test_avancer_modifie_position(vehicule_exemple):
    position_initiale = vehicule_exemple.position
    vehicule_exemple.avancer(dt=1)
    assert vehicule_exemple.position > position_initiale

def test_ne_depasse_pas_longueur(route_simple, vehicule_exemple):
    vehicule_exemple.position = 995
    vehicule_exemple.avancer(dt=1)
    assert vehicule_exemple.position <= route_simple.length

def test_changer_de_route_remet_a_zero(route_simple, vehicule_exemple):
    from models.route import Route
    nouvelle_route = Route("R2", name="Route2", length_m=500, speed_limit_kmh=40)
    vehicule_exemple.changer_de_route(nouvelle_route)
    assert vehicule_exemple.route.id == "R2"
    assert vehicule_exemple.position == 0.0
