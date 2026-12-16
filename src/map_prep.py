
import osmnx as ox

# approximate center in downtown minneaoplis
center = (44.9778, -93.2650)

graph = ox.graph_from_point(
    center,
    dist=1500,
    network_type="drive",
)

# basic info
print("Downtown Minneapolis road network")
print("Number of nodes:", len(graph.nodes))
print("Number of edges:", len(graph.edges))


ox.save_graphml(graph, filepath="downtown.graphml")



# UMN East Bank campus area
campus_center = (44.9764, -93.2354)

campus_graph = ox.graph_from_point(
    campus_center,
    dist=1500,
    network_type="drive",
)

print("UMN campus road network")
print("Number of nodes:", len(campus_graph.nodes))
print("Number of edges:", len(campus_graph.edges))


ox.save_graphml(campus_graph, filepath="campus.graphml")



# image of downtown road network
ox.plot_graph(
    graph,
    node_size=0,
    edge_linewidth=0.7,
    show=False,
    close=True,
    save=True,
    filepath="downtown_map.png"
)


