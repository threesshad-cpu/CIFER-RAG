# CIFER-RAG Project Plan

## Goal

Study dense-retrieval failures caused by combinations of document characteristics, measure interaction excess risk, and later investigate drift-aware training reweighting.

## First review — target deliverables

1. HotpotQA subset and query/positive/foil pair preparation.
2. Train/validation/test split by original question or source group before variants are generated.
3. Four controlled binary factors and their 16 combinations.
4. Dense retrieval baseline with embeddings and FAISS.
5. Recall@10, MRR@10 and nDCG@10.
6. Foil Win Rate (FWR), additive main-effects estimates and interaction excess risk.
7. Reproducible tables and plots.

## Later-stage proposed work

- Evaluate controlled synthetic-corpus proportions/rounds.
- Measure interaction-risk change between successive rounds.
- Derive clipped and normalized example weights from risk and drift.
- Compare standard contrastive training with weighted CIFER training.
- Evaluate on held-out and external datasets.

These later-stage items are proposed milestones, not confirmed review requirements. Confirm them with the project guide.

## Core definitions

- **Positive:** a document that supports the answer to the query.
- **Foil:** a candidate document that does not support the answer to that query; it need not be factually false.
- **FWR:** fraction of evaluated pairs in which the foil receives a higher similarity score than the positive.
- **Interaction excess risk:** observed combination-level FWR minus the additive main-effects model's predicted FWR.
- **Drift:** change in interaction risk between consecutive experiment rounds.

## Experimental safeguards

- Split by source/question before generating variants.
- Preserve the evidence and relevance label during counterfactual transformations.
- Report sample counts for all 16 combinations.
- Report ties separately in FWR.
- Fit the additive model using validation data only; do not use final test data to estimate training weights.
- Record random seeds, configurations and dataset versions.
