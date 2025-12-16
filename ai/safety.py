from models.lineage_model import AIImpactResult

def safe_fallback(ctx) -> AIImpactResult:
    return AIImpactResult(
        summary="AI explanation unavailable. Showing deterministic lineage only.",
        affected_entities=ctx.downstream,
        confidence=0.0,
        warnings=["LLM unavailable or insufficient context"]
    )
