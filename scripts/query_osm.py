import osmnx as ox
import geopandas as gpd

def query_from_polygon(query_polygon, crs, tags, geom_types=None):
    query_extent_wgs84 = gpd.GeoSeries([query_polygon], crs=crs).to_crs(4326).iloc[0]
    obj_gdf = ox.features_from_polygon(query_extent_wgs84, tags=tags)

    if geom_types is not None:
        obj_gdf = obj_gdf[obj_gdf.geometry.geom_type.isin(geom_types)]
    obj_gdf = obj_gdf.to_crs(crs)
    obj_gdf = gpd.clip(
        obj_gdf,
        gpd.GeoDataFrame(geometry=[query_polygon], crs=crs)
    )

    return obj_gdf
