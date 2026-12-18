# Student Risk Scoring API

Flags students who may need academic review based on GPA, attendance rate, and missed assignments using a validated FastAPI service.

## Run locally
`uv sync && uv run fastapi dev`

## Run tests
`uv run pytest`

## Current limitation
Uses a deterministic heuristic placeholder rather than a trained machine learning model.

## Next milestone
Swap in a trained scikit-learn pipeline with precision/recall evaluation and deploy to Render Free.
