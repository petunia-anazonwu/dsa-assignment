import matplotlib.pyplot as plt
import networkx as nx

def create_base_graph():
    """Graph 1: 7 nodes (A-G) and 11 weighted edges as required by Q2 brief."""
    G = nx.Graph()
    edges = [
        ('A', 'B', 7), ('A', 'D', 5), ('B', 'C', 8), ('B', 'D', 9), ('B', 'E', 7),
        ('C', 'E', 5), ('D', 'E', 15), ('D', 'F', 6), ('E', 'F', 8), ('E', 'G', 9),
        ('F', 'G', 11)
    ]
    G.add_weighted_edges_from(edges)
    return G

def create_test_graph_1():
    """Graph 2: First required testing network map."""
    G = nx.Graph()
    edges = [
        ('1', '2', 4), ('1', '3', 2), ('2', '3', 1), ('2', '4', 5),
        ('3', '4', 8), ('3', '5', 10), ('4', '5', 2), ('1', '5', 3)
    ]
    G.add_weighted_edges_from(edges)
    return G

def create_test_graph_2():
    """Graph 3: Second required testing network map."""
    G = nx.Graph()
    edges = [
        ('U', 'V', 2), ('U', 'W', 4), ('V', 'W', 1), ('V', 'X', 7),
        ('W', 'X', 3), ('W', 'Y', 5), ('X', 'Y', 1), ('X', 'Z', 4),
        ('Y', 'Z', 6)
    ]
    G.add_weighted_edges_from(edges)
    return G

def draw_graph(G, title, highlight_edges=None):
    """Draws visual network representations. Highlights chosen pathways in bold red."""
    plt.figure(figsize=(7, 5))
    pos = nx.spring_layout(G, seed=42)
    
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=600)
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    
    if highlight_edges:
        mst_set = set()
        for u, v in highlight_edges:
            mst_set.add((u, v))
            mst_set.add((v, u))
            
        normal_edges = [e for e in G.edges() if e not in mst_set]
        mst_edges_to_draw = [e for e in G.edges() if e in mst_set]
        
        nx.draw_networkx_edges(G, pos, edgelist=normal_edges, width=1, edge_color='gray', style='dashed')
        nx.draw_networkx_edges(G, pos, edgelist=mst_edges_to_draw, width=3, edge_color='red')
    else:
        nx.draw_networkx_edges(G, pos, width=1.5, edge_color='black')
        
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)
    
    plt.title(title, fontsize=14, pad=15)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def kruskals_mst_visual(G, graph_label):
    """Runs sorted path checks step-by-step and opens plot diagram view windows."""
    # FIXED LINE BELOW: added [2] to properly access the weight dictionary
    sorted_edges = sorted(G.edges(data=True), key=lambda t: t[2]['weight'])
    mst = nx.Graph()
    mst.add_nodes_from(G.nodes())
    
    print(f"\nProcessing Algorithm Steps for: {graph_label}")
    draw_graph(G, f"Initial Graph Input: {graph_label}")
    
    step = 1
    total_weight = 0
    
    for u, v, data in sorted_edges:
        weight = data['weight']
        if not nx.has_path(mst, u, v):
            mst.add_edge(u, v, weight=weight)
            total_weight += weight
            print(f"Added Edge Path ({u}, {v}) [Cost: {weight}]")
            draw_graph(G, f"{graph_label}\nIteration {step}: Added Edge ({u}, {v})", list(mst.edges()))
            step += 1
            
    print(f"Tree Evaluation Finished. Minimal Path Sum Cost: {total_weight}")
    draw_graph(G, f"Final Completed Spanning Tree Map\n(Total Optimal Tree Cost: {total_weight})", list(mst.edges()))

if __name__ == "__main__":
    g_base = create_base_graph()
    kruskals_mst_visual(g_base, "Assignment Main Base Graph")
