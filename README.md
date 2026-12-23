# CIFER-RAG

**CIFER-RAG: Improving RAG Retrieval Through Drift-Aware Counterfactual Training**

Proposed method: **CIFER — Counterfactual Interaction-Factor Estimation and Reweighting**

> Status: Initial project scaffold. The implementation and experiments are not yet complete. Begin technical development after project-guide approval.

## Project overview

Retrieval-Augmented Generation (RAG) systems retrieve evidence from a document collection before generating an answer. CIFER-RAG studies whether combinations of document characteristics can cause a dense retriever to rank a non-supporting (foil) document above a supporting document.

The initial experiment examines four binary factors:

1. Document length: short / long
2. Evidence position: early / late
3. Keyword overlap: low / high
4. Repeated entities: low / high

These factors define 16 combinations. The project measures Foil Win Rate (FWR) and estimates interaction excess risk relative to an additive main-effects baseline. Later stages are planned to study changes in interaction risk across synthetic-corpus rounds and use drift-aware example reweighting.

## Planned pipeline

1. Prepare query, positive-evidence and foil-document pairs.
2. Split original questions/source groups before generating counterfactual variants.
3. Generate controlled variants while preserving evidence meaning and relevance labels.
4. Build a dense retrieval baseline using Sentence Transformers and FAISS.
5. Evaluate retrieval with Recall@10, MRR@10 and nDCG@10.
6. Calculate FWR for each factor combination.
7. Estimate additive effects and interaction excess risk.
8. In later stages, evaluate synthetic-corpus rounds, interaction drift and adaptive weighted retraining.

## Repository structure

- `data/`: raw, processed, split and counterfactual data placeholders
- `src/dataset/`: dataset loading, splitting and factor generation
- `src/retrieval/`: embeddings, FAISS indexing and baseline evaluation
- `src/cifer/`: FWR, additive model and interaction-risk analysis
- `results/`: experiment metrics and plots
- `tests/`: unit tests
- `docs/`: project plan and member responsibilities

## Team responsibilities

- **Member 1 — Dataset and counterfactual generation:** prepare HotpotQA query/evidence/foil pairs, split data and generate the 16 combinations.
- **Member 2 — Dense retrieval:** create embeddings, build the FAISS index, retrieve top-k documents and calculate baseline metrics.
- **Member 3 — CIFER analysis:** calculate FWR, fit the additive main-effects model on validation data, and calculate interaction excess risk.

See [docs/member_responsibilities.md](docs/member_responsibilities.md) for handoffs and detailed tasks.

## Setup

Use Python 3.10 or later. Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Data and reproducibility

Do not commit large datasets, model checkpoints, embeddings or FAISS index binaries. Keep source question IDs and split assignments so variants from the same source cannot leak across train, validation and test sets. Record configuration, random seeds, dataset version and sample counts for every experiment.

HotpotQA and any external evaluation datasets must be obtained and used according to their respective terms.

## Review scope

The first-review target is dataset preparation, the 16 controlled factor combinations, a baseline dense retriever, retrieval metrics, FWR and initial interaction-risk analysis. Synthetic-corpus rounds, drift-aware weighting and weighted retraining are later-stage plans and should be confirmed with the project guide.

## Research integrity

CIFER is a proposed method. This repository does not claim that the individual ideas of counterfactual training, retrieval-bias analysis or adaptive weighting are independently new. Any novelty claim must be supported by a careful literature review and empirical comparison.

## Current status

- [ ] Guide approval
- [ ] Dataset preparation
- [ ] Counterfactual generation
- [ ] Dense retrieval baseline
- [ ] FWR and interaction-risk analysis
- [ ] Drift-aware training experiments
- [ ] Final evaluation and demo
