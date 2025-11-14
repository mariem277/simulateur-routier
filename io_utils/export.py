# io/export.py
import pandas as pd
import os

class Exporter:
    def export_stats(self, stats_list, path):
        rows = []
        for s in stats_list:
            t = s['time_s']
            for rid, r in s['routes'].items():
                rows.append({'time_s': t, 'route': rid, 'n_veh': r['n_veh'],
                             'avg_speed_m_s': r['avg_speed_m_s'],
                             'density_veh_km': r['density_veh_km'],
                             'congestion': r['congestion']})
        df = pd.DataFrame(rows)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        df.to_csv(path, index=False)
