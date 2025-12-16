import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

import streamlit as st
from parser.lineage_builder import build_lineage
from graph.builder import build_nx_graph
from graph.traversal import get_upstream_nodes, get_downstream_nodes
from semantic.embedder import ColumnEmbedder
from semantic.matcher import compute_semantic_matches
from ai.explainer import explain_impact
from models.lineage import ImpactAnalysisContext

import os
st.write("Project root:", PROJECT_ROOT)

st.sidebar.header("SQL Input")

uploaded_file = st.sidebar.file_uploader(
    "Upload a SQL file",
    type=["sql"]
)

if not uploaded_file:
    st.info("Upload a SQL file to begin.")
    st.stop()

sql_text = uploaded_file.read().decode("utf-8")
file_path = uploaded_file.name

lineage = build_lineage(sql_text, file_path)

column_names = list(lineage.columns.keys())
embedder = ColumnEmbedder()
lineage.semantic_matches = compute_semantic_matches(column_names, embedder)

G = build_nx_graph(lineage)

left, right = st.columns([1.2, 1])

with left:
    st.subheader("Lineage Explorer")

    focus_node = st.selectbox(
        "Select a column",
        options=sorted(lineage.columns.keys())
    )

upstream = sorted(get_upstream_nodes(G, focus_node))
downstream = sorted(get_downstream_nodes(G, focus_node))

st.markdown("**Upstream dependencies**")
st.write(upstream or "None")

st.markdown("**Downstream impact**")
st.write(downstream or "None")

with right:
    st.subheader("AI Impact Analysis")

    if st.button("Run AI Impact Analysis"):
        ctx = ImpactAnalysisContext(
            focus_node=focus_node,
            upstream=upstream,
            downstream=downstream,
            semantic_matches=[
                m for m in lineage.semantic_matches
                if m.source_column == focus_node
            ],
            sql_snippet=None
        )

        result = explain_impact(ctx)

        st.markdown("### Summary")
        st.write(result.summary)

        if result.warnings:
            st.warning(" • ".join(result.warnings))

st.markdown("### Semantic Matches")

matches = [
    m for m in lineage.semantic_matches
    if m.source_column == focus_node
]

if matches:
    for m in matches:
        st.write(f"{m.matched_column} (score: {m.similarity_score})")
else:
    st.write("No high-confidence semantic matches found.")
