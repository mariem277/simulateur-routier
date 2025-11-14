import json
from .route import Route
from .vehicule import Vehicule

class ReseauRoutier:
    def __init__(self):
        self.routes = {}  # id -> Route

    def load_from_config(self, path):
        with open(path, 'r') as f:
            cfg = json.load(f)
        for r in cfg.get('routes', []):
            route = Route(r['id'], r.get('name', r['id']), r['length_m'], r['speed_limit_kmh'])
            self.routes[route.id] = route
        for conn in cfg.get('connections', []):
            src = conn['from']; dst = conn['to']
            if src in self.routes:
                self.routes[src].outgoing.append(dst)
        for v in cfg.get('initial_vehicles', []):
            route = self.routes[v['route_id']]
            veh = Vehicule(v['id'], route, position_m=v.get('position_m', 0.0),
                           speed_m_s=v.get('speed_m_s', 0.0),
                           desired_speed_kmh=v.get('desired_speed_kmh', route.speed_limit_km_h))
            route.ajouter_vehicule(veh)

    def transfer_vehicle(self, veh, next_route_id):
        next_route = self.routes[next_route_id]
        veh.changer_de_route(next_route, entry_position=0.0)
        next_route.ajouter_vehicule(veh)
