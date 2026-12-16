
from pathlib import Path
import osmnx as ox

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_map(map_name):
    """Load a saved road network from the data folder."""
    filepath = DATA_DIR / f"{map_name}.graphml"
    return ox.load_graphml(filepath)
