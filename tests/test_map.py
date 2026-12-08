from modules.map_engine import create_india_map

def test_india_map_creation():
    india_map = create_india_map()

    assert india_map is not None

def test_india_map_type():
    india_map = create_india_map()

    import folium
    assert isinstance(india_map, folium.Map)