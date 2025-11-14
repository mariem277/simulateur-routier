def test_ajout_routes_reseau(reseau_simple):
    assert "R1" in reseau_simple.routes
    assert len(reseau_simple.routes) == 1

def test_mise_a_jour_reseau(reseau_simple):
    r = reseau_simple.routes["R1"]
    position_initiale = r.vehicles[0].position
    for route in reseau_simple.routes.values():
        route.mettre_a_jour_vehicules(dt=1, reseau=reseau_simple)
    assert r.vehicles[0].position > position_initiale
