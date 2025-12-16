SYSTEM_PROMPT = """You are a data lineage assistant.
Use ONLY the provided context. Do not invent tables, columns, or impacts.
If context is insufficient, say so."""


def build_impact_prompt(ctx):
    return f"""
Focus node: {ctx.focus_node}

Upstream dependencies:
{', '.join(ctx.upstream) if ctx.upstream else 'None'}

Downstream dependencies:
{', '.join(ctx.downstream) if ctx.downstream else 'None'}

Semantic matches:
{'; '.join([f"{m.matched_column} ({m.similarity_score})" for m in ctx.semantic_matches]) or 'None'}

SQL snippet (if any):
{ctx.sql_snippet or 'Not provided'}

Tasks:
1) Briefly explain what the focus node represents.
2) Explain downstream impact if it changes.
3) List 1–2 cautions.
Respond concisely in bullets.
"""
