def generate_ai_summary(analytical_insights: list):
    """
    Generate a natural-language summary from analytical insights.
    This version is offline-safe and LLM-ready.
    """

    summary = []
    summary.append("Clinical Insight Summary:")
    summary.append("")

    for insight in analytical_insights:
        summary.append(f"- {insight}")

    summary.append("")
    summary.append(
        "These insights are generated based on statistical analysis "
        "of anonymized healthcare data and are intended for analytical "
        "support only."
    )

    return "\n".join(summary)
