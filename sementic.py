import networkx as nx
import matplotlib.pyplot as plt

def build_semantic_network():
    # 1. Initialize a directed graph (relationships have direction, e.g., Lion -> IS-A -> Mammal)
    G = nx.DiGraph()

    # 2. Define our Nodes by category
    categories = ["Animal", "Mammal", "Bird", "Reptile", "Fish"]
    
    animals = [
        "Lion", "Elephant", "Whale", 
        "Eagle", "Canary", "Penguin", 
        "Snake", "Lizard", "Salmon"
    ]
    
    properties = [
        "Backbone", "Warm-blooded", "Cold-blooded", "Fur", 
        "Feathers", "Scales", "Gills", "Trunk", "Roars", 
        "Ocean", "Sharp Sight", "Cannot Fly"
    ]
    
    G.add_nodes_from(categories + animals + properties)

    # 3. Define Taxonomic Inheritance (IS-A) Edges
    isa_edges = [
        ("Mammal", "Animal"),
        ("Bird", "Animal"),
        ("Reptile", "Animal"),
        ("Fish", "Animal"),
        ("Lion", "Mammal"),
        ("Elephant", "Mammal"),
        ("Whale", "Mammal"),
        ("Eagle", "Bird"),
        ("Canary", "Bird"),
        ("Penguin", "Bird"),
        ("Snake", "Reptile"),
        ("Lizard", "Reptile"),
        ("Salmon", "Fish")
    ]

    # 4. Define Property Edges: (Source, Target, Relation Label)
    property_edges = [
        ("Animal", "Backbone", "has"),
        ("Mammal", "Warm-blooded", "is"),
        ("Mammal", "Fur", "has"),
        ("Bird", "Warm-blooded", "is"),
        ("Bird", "Feathers", "has"),
        ("Reptile", "Cold-blooded", "is"),
        ("Reptile", "Scales", "has"),
        ("Fish", "Cold-blooded", "is"),
        ("Fish", "Gills", "has"),
        ("Lion", "Roars", "behavior"),
        ("Elephant", "Trunk", "has"),
        ("Whale", "Ocean", "lives_in"),
        ("Eagle", "Sharp Sight", "has"),
        ("Penguin", "Cannot Fly", "trait")
    ]

    # Add edges to the graph with relationship attributes
    for u, v in isa_edges:
        G.add_edge(u, v, type="is_a")
        
    for u, v, rel in property_edges:
        G.add_edge(u, v, type=rel)

    # 5. Visual Styling Setup
    plt.figure(figsize=(15, 12))
    
    # Use a spring layout with an increased 'k' value to push nodes apart and keep text readable
    pos = nx.spring_layout(G, k=0.90, seed=42)

    # Color mapping for Nodes
    node_colors = []
    for node in G.nodes():
        if node in categories:
            node_colors.append("#2b5c8f")  # Dark Blue for core categories
        elif node in animals:
            node_colors.append("#6baed6")  # Light Blue for individual animals
        else:
            node_colors.append("#fdd0a2")  # Light Amber for terminal properties

    # Color and style mapping for Edges
    isa_style_edges = [(u, v) for u, v, d in G.edges(data=True) if d["type"] == "is_a"]
    prop_style_edges = [(u, v) for u, v, d in G.edges(data=True) if d["type"] != "is_a"]

    # 6. Drawing the Network components
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=1800, alpha=0.95)
    
    # Draw node text labels
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold", font_family="sans-serif")

    # Draw taxonomic edges (Solid Forest Green)
    nx.draw_networkx_edges(
        G, pos, edgelist=isa_style_edges, edge_color="#2ca02c", 
        style="solid", width=2.5, arrowsize=20, min_source_margin=15, min_target_margin=15
    )
    
    # Draw property edges (Dashed Slate Orange)
    nx.draw_networkx_edges(
        G, pos, edgelist=prop_style_edges, edge_color="#e6550d", 
        style="dashed", width=1.5, arrowsize=15, min_source_margin=15, min_target_margin=15
    )

    # Draw small inline relationship labels on the edges
    edge_labels = nx.get_edge_attributes(G, "type")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8, font_color="#444444")

    # 7. Final plot rendering adjustments
    plt.title("Semantic Knowledge Network: Animal Taxonomy & Traits", fontsize=16, fontweight="bold", pad=20)
    plt.axis("off")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    build_semantic_network()