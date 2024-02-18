import pandas as pd
import numpy as np
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import Point
from shapely.geometry.polygon import Polygon


AED_loc = pd.read_parquet("C:/Users/leonw/OneDrive - KU Leuven/Datathon/Data2024/aed_locations.parquet.gzip", engine="pyarrow")

AMB_loc = pd.read_parquet("C:/Users/leonw/OneDrive - KU Leuven/Datathon/Data2024/ambulance_locations.parquet.gzip", engine="pyarrow")
AMB_loc.head()

AMB_loc["Coordinates"] = list(zip(AMB_loc.longitude, AMB_loc.latitude))
AMB_loc["Coordinates"] = AMB_loc["Coordinates"].apply(Point)
gdf = gpd.GeoDataFrame(AMB_loc[["medical_resource", "latitude", "longitude", "Coordinates"]], geometry="Coordinates")

belgium_map = gpd.read_file("C:/Users/leonw/OneDrive - KU Leuven/Datathon/shapefile/NUTS_RG_01M_2021_4326.json")
belgium_map = belgium_map[belgium_map['CNTR_CODE']=="BE"]
belgium_map.plot()
world = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
world = world.set_index("iso_a3")



fig, gax = plt.subplots(figsize=(10,10))

# By only plotting rows in which the continent is 'South America' we only plot SA.
belgium_map.plot(ax=gax, edgecolor='black',color='white')

gdf.plot(ax=gax, color='green', alpha = 0.5)

gax.set_xlabel('longitude')
gax.set_ylabel('latitude')

gax.spines['top'].set_visible(False)
gax.spines['right'].set_visible(False)

plt.show()


# on a local level

leuven_map = belgium_map[belgium_map['NUTS_ID']=='BE24']
leuven_map['geometry'].contains(gdf)
leuven_map.plot
gdf.loc[1]
gdf_leuven = pd.DataFrame()
len(gdf)
for i in range(1,len(gdf)):
    point = Point(gdf.loc[i,'longitude'], gdf.loc[i,'latitude'])
    if point.within(leuven_map['geometry']) == True:
        gdf_leuven.append(gdf.loc[i])


gdf['Coordinates'].within(leuven_map['geometry'])
type(gdf['Coordinates'])
gdf_leuven = gdf['Coordinates'].within(leuven_map['geometry'])

fig, gax = plt.subplots(figsize=(10,10))

# By only plotting rows in which the continent is 'South America' we only plot SA.
leuven_map.plot(ax=gax, edgecolor='black',color='white')

gdf.plot(ax=gax, color='green', alpha = 0.5)

gax.set_xlabel('longitude')
gax.set_ylabel('latitude')

gax.spines['top'].set_visible(False)
gax.spines['right'].set_visible(False)

plt.show()



url_interventions1 = "https://github.com/GregCollab/Datathon_2024/blob/main/Data/interventions1.parquet"
interventions1 = pd.read_parquet("C:/Users/leonw/OneDrive - KU Leuven/Datathon/Data2024/interventions1.parquet", engine="pyarrow")
interventions1["Coordinates"] = list(zip(interventions1["Longitude intervention"], interventions1["Latitude intervention"]))
interventions1["Coordinates"] = interventions1["Coordinates"].apply(Point)
gdf_interventions1 = gpd.GeoDataFrame(interventions1[['Mission ID',"Service Name", "Latitude intervention", "Longitude intervention", "Coordinates"]], geometry="Coordinates")

min_lat, max_lat = (49.5,51.5)
min_long, max_long = (2.3,6.5)

gdf_interventions_fixed = gdf_interventions1[gdf_interventions1['Latitude intervention']>min_lat]
gdf_interventions_fixed =  gdf_interventions_fixed[gdf_interventions_fixed['Latitude intervention']<max_lat]
gdf_interventions_fixed = gdf_interventions_fixed[gdf_interventions_fixed['Longitude intervention']>min_long]
gdf_interventions_fixed =  gdf_interventions_fixed[gdf_interventions_fixed['Longitude intervention']<max_long]


max(gdf_interventions_fixed['Latitude intervention'])
min(gdf_interventions_fixed['Longitude intervention'])

fig, gax = plt.subplots(figsize=(10,10))

belgium_map.plot(ax=gax, edgecolor='black',color='white')
gdf_interventions_fixed.plot(ax=gax, color='red', alpha = 0.2)

gax.set_xlabel('longitude')
gax.set_ylabel('latitude')

gax.spines['top'].set_visible(False)
gax.spines['right'].set_visible(False)

plt.show()


interventions2 = pd.read_parquet("C:/Users/leonw/OneDrive - KU Leuven/Datathon/Data2024/interventions2.parquet", engine="pyarrow")
interventions2["Coordinates"] = list(zip(interventions2["Longitude intervention"], interventions2["Latitude intervention"]))
interventions2["Coordinates"] = interventions2["Coordinates"].apply(Point)
gdf_interventions2 = gpd.GeoDataFrame(interventions2[['Mission ID',"Service Name", "Latitude intervention", "Longitude intervention", "Coordinates"]], geometry="Coordinates")


gdf_interventions_fixed2 = gdf_interventions2[gdf_interventions2['Latitude intervention']>min_lat]
gdf_interventions_fixed2 =  gdf_interventions_fixed2[gdf_interventions_fixed2['Latitude intervention']<max_lat]
gdf_interventions_fixed2 = gdf_interventions_fixed2[gdf_interventions_fixed2['Longitude intervention']>min_long]
gdf_interventions_fixed2 =  gdf_interventions_fixed2[gdf_interventions_fixed2['Longitude intervention']<max_long]

fig, gax = plt.subplots(figsize=(10,10))

belgium_map.plot(ax=gax, edgecolor='black',color='white')
gdf_interventions_fixed2.plot(ax=gax, color='red', alpha = 0.2)

gax.set_xlabel('longitude')
gax.set_ylabel('latitude')

gax.spines['top'].set_visible(False)
gax.spines['right'].set_visible(False)

plt.show()


interventions3 = pd.read_parquet("C:/Users/leonw/OneDrive - KU Leuven/Datathon/Data2024/interventions3.parquet", engine="pyarrow")
interventions3["Coordinates"] = list(zip(interventions3["Longitude intervention"], interventions3["Latitude intervention"]))
interventions3["Coordinates"] = interventions3["Coordinates"].apply(Point)
gdf_interventions3 = gpd.GeoDataFrame(interventions3[['Mission ID',"Service Name", "Latitude intervention", "Longitude intervention", "Coordinates"]], geometry="Coordinates")


gdf_interventions_fixed3 = gdf_interventions3[gdf_interventions3['Latitude intervention']>min_lat]
gdf_interventions_fixed3 =  gdf_interventions_fixed3[gdf_interventions_fixed3['Latitude intervention']<max_lat]
gdf_interventions_fixed3 = gdf_interventions_fixed3[gdf_interventions_fixed3['Longitude intervention']>min_long]
gdf_interventions_fixed3 =  gdf_interventions_fixed3[gdf_interventions_fixed3['Longitude intervention']<max_long]

fig, gax = plt.subplots(figsize=(10,10))

belgium_map.plot(ax=gax, edgecolor='black',color='white')
gdf_interventions_fixed3.plot(ax=gax, color='red', alpha = 0.2)

gax.set_xlabel('longitude')
gax.set_ylabel('latitude')

gax.spines['top'].set_visible(False)
gax.spines['right'].set_visible(False)

plt.show()


interventions_bxl= pd.read_parquet("C:/Users/leonw/OneDrive - KU Leuven/Datathon/Data2024/interventions_bxl.parquet.gzip", engine="pyarrow")
interventions_bxl['longitude_intervention'] = interventions_bxl['longitude_intervention'].astype("string")
type(interventions_bxl['longitude_intervention'])
interventions_bxl['longitude_intervention'] = interventions_bxl['longitude_intervention'].translate({ord(i): None for i in '.'})
interventions_bxl['longitude_intervention'] = interventions_bxl['longitude_intervention'].str[0]+'.'+interventions_bxl['longitude_intervention'].str[1:]



interventions_bxl["Coordinates"] = list(zip(interventions_bxl["longitude_intervention"], interventions_bxl["latitude_intervention"]))
interventions_bxl["Coordinates"] = interventions_bxl["Coordinates"].apply(Point)
gdf_interventions_bxl = gpd.GeoDataFrame(interventions_bxl[['mission_id',"service_name", "latitude_intervention", "longitude_intervention", "Coordinates"]], geometry="Coordinates")


gdf_interventions_fixed_bxl = gdf_interventions_bxl[gdf_interventions_bxl['latitude_intervention']>min_lat]
gdf_interventions_fixed_bxl =  gdf_interventions_fixed_bxl[gdf_interventions_fixed_bxl['latitude_intervention']<max_lat]
gdf_interventions_fixed_bxl = gdf_interventions_fixed_bxl[gdf_interventions_fixed_bxl['longitude_intervention']>min_long]
gdf_interventions_fixed_bxl =  gdf_interventions_fixed_bxl[gdf_interventions_fixed_bxl['longitude_intervention']<max_long]

fig, gax = plt.subplots(figsize=(10,10))

belgium_map.plot(ax=gax, edgecolor='black',color='white')
gdf_interventions_fixed_bxl.plot(ax=gax, color='red', alpha = 0.2)

gax.set_xlabel('longitude')
gax.set_ylabel('latitude')

gax.spines['top'].set_visible(False)
gax.spines['right'].set_visible(False)

plt.show()