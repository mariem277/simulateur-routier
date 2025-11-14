# io/affichage.py
class Affichage:
    def print_step(self, t, stat):
        print(f"Time {t:.1f}s")
        for rid, r in stat['routes'].items():
            print(f"  {rid}: n={r['n_veh']}, avg={r['avg_speed_m_s']*3.6:.1f} km/h, dens={r['density_veh_km']:.1f} veh/km, cong={r['congestion']}")
