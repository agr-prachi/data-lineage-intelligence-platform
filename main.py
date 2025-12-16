import os
from pathlib import Path
from models.lineage_model import ImpactAnalysisContext
from parser.lineage_builder import build_lineage
from graph.builder import build_nx_graph
from graph.traversal import get_upstream_nodes, get_downstream_nodes
from semantic.embedder import ColumnEmbedder
from semantic.matcher import compute_semantic_matches
from ai.explainer import explain_impact

# 1. Load SQL
sql_path = Path("samples/fct_orders.sql")
sql_text = sql_path.read_text()

print("OPENROUTER_API_KEY: ", os.getenv("OPENROUTER_API_KEY"))

# 2. Build lineage
lineage = build_lineage(sql_text, file_path=str(sql_path))

print("\n=== TABLES ===")
for t in lineage.tables:
    print(t)

print("\n=== COLUMNS ===")
for c in lineage.columns:
    print(c)

print("\n=== EDGES ===")
for e in lineage.edges:
    print(f"{e.source} -> {e.target} ({e.edge_type})")


# 3. Semantic matching
def attach_semantic_matches(lineage):
    column_names = list(lineage.columns.keys())

    embedder = ColumnEmbedder()
    matches = compute_semantic_matches(column_names, embedder)

    lineage.semantic_matches = matches


attach_semantic_matches(lineage)
print("\n=== SEMANTIC MATCHES ===")
for m in lineage.semantic_matches:
    print(
        f"{m.source_column} ~ {m.matched_column} "
        f"(score={m.similarity_score})"
    )

# 4. Build graph
G = build_nx_graph(lineage)

print("\n=== GRAPH NODES ===")
print(list(G.nodes(data=True)))

print("\n=== GRAPH EDGES ===")
print(list(G.edges(data=True)))

# 4. Upstream / downstream sanity check
focus_node = "fct_orders.order_revenue"

# print("\nDEBUG: All graph nodes")
# for node in G.nodes:
#     print(node)

upstream = get_upstream_nodes(G, focus_node)
downstream = get_downstream_nodes(G, focus_node)

print("\n=== SANITY CHECK ===")
print(f"Focus node: {focus_node}")
print("Upstream nodes:")
for u in upstream:
    print("  ", u)

print("Downstream nodes:")
for d in downstream:
    print("  ", d)


def build_context(lineage, G, focus_node):
    upstream = list(get_upstream_nodes(G, focus_node))
    downstream = list(get_downstream_nodes(G, focus_node))
    semantic = [m for m in lineage.semantic_matches if m.source_column == focus_node]
    return ImpactAnalysisContext(
        focus_node=focus_node,
        upstream=upstream,
        downstream=downstream,
        semantic_matches=semantic,
        sql_snippet=None
    )


ctx = build_context(lineage, G, "fct_orders.order_revenue")
result = explain_impact(ctx)

print("\n=== AI IMPACT ===")
print(result.summary)
