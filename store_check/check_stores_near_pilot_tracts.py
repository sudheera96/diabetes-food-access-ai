"""v1.3: list active SNAP stores within 1 mile of each AI-pilot tract center.
Large store = SNAP store type Super Store, Supermarket or Large Grocery Store.
Run from the repository root. Needs the files listed in data/raw/README.md."""
import zipfile
import numpy as np, pandas as pd, geopandas as gpd

LARGE = ['Super Store', 'Supermarket', 'Large Grocery Store']
z = zipfile.ZipFile('data/raw/snap-retailer-locator-data2005-2025.zip')
s = pd.read_csv(z.open(z.namelist()[0]), encoding='utf-8-sig', dtype=str, low_memory=False)
s.columns = [c.strip() for c in s.columns]
s = s[s.State.isin(['CA', 'MI']) & (s['End Date'].fillna('').str.strip() == '')]
lat, lon = np.radians(s.Latitude.astype(float)), np.radians(s.Longitude.astype(float))

t = pd.read_csv('data/clean/ai_pilot_tracts.csv', dtype={'GEOID': str})
t['GEOID'] = t.GEOID.str.zfill(11)
g = pd.concat([gpd.read_file(f'data/raw/cb_2020_{st}_tract_500k.zip') for st in ['06', '26']])
centers = g.set_index('GEOID').to_crs(5070).geometry.centroid.to_crs(4326)

rows = []
for _, r in t.iterrows():
    c = centers[r.GEOID]
    a, o = np.radians(c.y), np.radians(c.x)
    d = 3958.8 * 2 * np.arcsin(np.sqrt(np.sin((lat - a) / 2) ** 2 + np.cos(a) * np.cos(lat) * np.sin((lon - o) / 2) ** 2))
    near = s.assign(miles=d.round(2))[d <= 1].sort_values('miles')
    big = near[near['Store Type'].isin(LARGE)]
    rows.append(dict(GEOID=r.GEOID, metro=r.metro, group=r.grp, snap_stores_within_1mi=len(near),
                     large_stores_within_1mi=len(big),
                     large_stores='; '.join(f"{n.strip()} ({m} mi)" for n, m in zip(big['Store Name'], big.miles))))
out = pd.DataFrame(rows)
out.to_csv('store_check/large_stores_near_pilot_tracts.csv', index=False)
h = out[out.group == 'Hidden']
print(f"Hidden pilot tracts with a large store within 1 mile: {(h.large_stores_within_1mi > 0).sum()} of {len(h)}")
