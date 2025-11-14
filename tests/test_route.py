def test_ajout_vehicule(route_simple, vehicule_exemple):
    assert len(route_simple.vehicles) == 1  # déjà ajouté par fixture

def test_mise_a_jour_avance_vehicules(route_simple, reseau_simple):
    v = route_simple.vehicles[0]
    position_initiale = v.position
    route_simple.mettre_a_jour_vehicules(dt=1, reseau=reseau_simple)
    assert v.position > position_initiale
