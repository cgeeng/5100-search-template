import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

#########################
# 
# Add proper pydoc documentation including your name
# Failing to do so will result in lost credit
#
#########################

flights = pd.read_csv('as.csv')
airports = pd.read_csv('airport_codes.csv')
uniques = pd.concat([flights['ORIGIN'], flights['DEST']]).unique()
airports_to_map = airports[airports['iata_code'].isin(uniques)]

G = nx.Graph()
pos = {}
for _, airport in airports_to_map.iterrows():
    code = airport['iata_code']
    G.add_node(code)
    pos[code] = (airport['longitude_deg'], airport['latitude_deg'])

fig = plt.figure(figsize=(15, 10))
ax = plt.axes(projection=ccrs.PlateCarree())
# also try
# ax = plt.axes(projection=ccrs.LambertConformal(central_longitude=-100, central_latitude=40))

ax.add_feature(cfeature.LAND, facecolor='lightgray')
ax.add_feature(cfeature.COASTLINE)
ax.add_feature(cfeature.BORDERS, linestyle='-', alpha=0.5)
# ax.add_feature(cfeature.STATES, linestyle=':', alpha=0.5)
ax.set_extent([-180, -50, 15, 75], crs=ccrs.PlateCarree())

for code, (lon, lat) in pos.items():
    ax.plot(lon, lat, 'ro', markersize=6, transform=ccrs.PlateCarree())
    ax.text(lon, lat, code, fontsize=8, transform=ccrs.PlateCarree())

plt.title('Alaska Airlines Airports')
plt.tight_layout()
plt.show()