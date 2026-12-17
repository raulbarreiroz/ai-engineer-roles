def evaluate(response, corpus):
    """Verify exact evidence spans and source IDs; not semantic entailment."""
    if not isinstance(response, dict) or response.get("status") not in {"answer", "abstain"}:
        return False
    claims = response.get("claims")
    if not isinstance(claims, list):
        return False
    if response["status"] == "abstain":
        return not claims
    if not claims:
        return False
    for claim in claims:
        if not isinstance(claim, dict):
            return False
        source, quote = claim.get("source"), claim.get("quote")
        if not isinstance(source, str) or not isinstance(quote, str) or not quote.strip():
            return False
        if source not in corpus or quote not in corpus[source]:
            return False
    return True
