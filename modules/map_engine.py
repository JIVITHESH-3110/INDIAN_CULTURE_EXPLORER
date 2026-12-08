import json
import folium
from streamlit_folium import st_folium
from shapely.geometry import shape

def create_india_map(geojson_path="data/india_states.geojson"):
    #Load India's geographical data
    with open(geojson_path, "r", encoding="utf-8") as file:
        india_data = json.load(file)

    #Create the base map
    india_map = folium.Map(
        location=[22.5, 82.0],
        zoom_start=5,
        tiles="CarboDB positron",
        attr="©️ OpenStreetMap contributors ©️ CARTO",
        control_scale=True
    )

    #Find the state-name property
    properties = india_data["features"][0]["properties"]

    name_field = "ST_NM"
   
    #Add geographical boundaries
    state_colours = [
    "#FF8A8A", "#FFB366", "#FFE066", "#9BE7A5",
    "#72C7E8", "#A78BFA", "#F48FB1", "#80CBC4",
    "#FFD180", "#B39DDB", "#FFAB91", "#AED581",
    "#81D4FA", "#CE93D8", "#F5A6A6", "#A5D6A7",
    "#90CAF9", "#FFF59D", "#BCAAA4", "#80DEEA",
    "#F8BBD0", "#C5E1A5", "#D1C4E9", "#FFCCBC",
    "#B2DFDB", "#DCEDC8", "#BBDEFB", "#E1BEE7"
    ]

    ut_colours = [
    "#D32F2F", "#1976D2", "#388E3C", "#7B1FA2",
    "#F57C00", "#0097A7", "#C2185B", "#5D4037"
    ]
    ut_names = {
        "NCT of Delhi",
        "Jammu & Kashmir",
        "Andaman & Nicobar Island",
        "Chandigarh",
        "Ladakh",
        "Lakshadweep",
        "Puducherry",
        "Dadara & Nagar Havelli",
        "Daman & Diu"
    }

    state_colour_map = {}
    ut_colour_map = {}

    for feature in india_data["features"]:
        region_name = feature["properties"]["ST_NM"]

        if region_name in ut_names:
            if region_name not in ut_colour_map:
                ut_colour_map[region_name] = ut_colours[
                    len(ut_colour_map) % len(ut_colours)
                ]

            feature["properties"]["_style_colour"] = (
                ut_colour_map[region_name]
            )

        else:
            if region_name not in state_colour_map:
                state_colour_map[region_name] = state_colours[
                    len(state_colour_map) % len(state_colours)
                ]

            feature["properties"]["_style_colour"] = (
                state_colour_map[region_name]
            )
    
    geojson_layer = folium.GeoJson(
        india_data,
        name="India States",
        style_function=lambda feature: {
            "fillColor": feature["properties"]["_style_colour"],
            "color": "#37474F",
            "weight": 1.5,
            "fillOpacity": 0.5
        },

        highlight_function=lambda feature: {
            "weight": 3,
            "color": "#202020",
            "fillOpacity": 0.85
        }
    )
    

    #Add state names as tooltips when available
    if name_field:
        folium.GeoJsonTooltip(
            fields=[name_field],
            aliases=["State:"],
        ).add_to(geojson_layer)

    if name_field:
        folium.GeoJsonPopup(
            fields=[name_field],
            aliases=["Selected State:"],
        ).add_to(geojson_layer)

    geojson_layer.add_to(india_map)

    folium.LayerControl().add_to(india_map)
   
    legend_html = """
    <div style="
        position: fixed;
        bottom: 30px;
        left: 30px;
        width: 180px;
        background-color: white;
        border: 2px solid grey;
        z-index: 9999;
        font-size: 14px;
        padding: 12px;
        border-radius: 8px;
    ">
        <b>INDIA MAP LEGEND</b><br><br>
        <span style="color:#8dd3c7;">■</span> States<br>
        <span style="color:#ffffb3;">■</span> Union Territories<br>
        <span style="color:#bebada;">■</span> Selected Region
    </div>
    """

    india_map.get_root().html.add_child(
        folium.Element(legend_html)
    )
   
    return india_map
            
      