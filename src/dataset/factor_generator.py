"""Generate semantics-preserving variants for the four binary factors."""

FACTOR_NAMES = (
    "document_length",
    "evidence_position",
    "keyword_overlap",
    "repeated_entities",
)


def generate_counterfactual_variants(*args, **kwargs):
    raise NotImplementedError("TODO: implement and validate controlled transformations.")
