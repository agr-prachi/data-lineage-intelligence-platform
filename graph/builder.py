import networkx as nx
from models.lineage_model import LineageGraph, NodeType


def build_nx_graph(lineage: LineageGraph) -> nx.DiGraph:
    """
    Converts LineageGraph into a NetworkX DiGraph.
    """
    G = nx.DiGraph()

    # Add table nodes
    for table_name, table in lineage.tables.items():
        G.add_node(
            table_name,
            node_type=NodeType.TABLE,
            file_path=table.file_path
        )

    # Add column nodes
    for col_name, column in lineage.columns.items():
        G.add_node(
            col_name,
            node_type=NodeType.COLUMN,
            expression=column.expression
        )

        # Optional: connect column → table (ownership edge)
        G.add_edge(col_name, column.table_name, edge_type="belongs_to")

    # Add lineage edges
    for edge in lineage.edges:
        G.add_edge(
            edge.source,
            edge.target,
            edge_type=edge.edge_type,
            confidence=edge.confidence
        )

    return G
