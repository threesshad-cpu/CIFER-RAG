# Member Responsibilities — First Review

## Member 1 — Dataset and Counterfactual Generation

1. Set up the data directory structure.
2. Load a manageable HotpotQA subset and inspect its actual schema.
3. Extract question text, supporting evidence and positive documents.
4. Identify non-supporting candidate documents as query-specific foils.
5. Split original questions/source groups into train, validation and test (initial target: 70/15/15).
6. Generate controlled short/long, early/late, low/high keyword-overlap and low/high repeated-entity variants.
7. Preserve evidence meaning and relevance labels.
8. Validate IDs, labels, duplicates, factor flags and leakage.
9. Export `queries.jsonl`, `documents.jsonl`, `pairs.jsonl` and dataset statistics.

**Handoff:** provide query/document/pair files to Member 2 and pair/factor metadata to Member 3.

## Member 2 — Dense Retrieval Baseline

1. Set up the Python environment.
2. Load Member 1's processed data.
3. Generate query and document embeddings with the configured Sentence Transformers model.
4. Normalize embeddings and build a FAISS inner-product index.
5. Preserve the mapping between FAISS positions and document IDs.
6. Retrieve top-10 candidates for each query.
7. Calculate Recall@10, MRR@10 and nDCG@10.
8. Export rankings and query-level positive/foil similarity scores.

**Handoff:** provide retrieval score files to Member 3.

## Member 3 — CIFER Initial Analysis

1. Inspect factor metadata and retrieval score files.
2. Calculate FWR using foil score > positive score; report ties separately.
3. Calculate FWR for all 16 combinations and include sample counts.
4. Fit an additive main-effects-only model (intercept plus four factors; no interaction terms) using validation data only.
5. Calculate interaction excess risk: observed FWR minus additive-predicted FWR.
6. Rank combinations and generate tables/plots.
7. Unit-test calculations on a small example with known expected results.
8. Export FWR, additive predictions and interaction-risk results.

**First-review boundary:** drift estimation, adaptive weights and weighted retraining are not included in this initial milestone unless the guide changes the scope.
