# Architecture

## Layers

1. **Presentation:** Google Sites (future public portal); Streamlit (private/local analytical application).
2. **Domain:** performance/eventing, tactical/spatial intelligence, biomechanics.
3. **Processing:** Python analytical functions, optional computer vision and controlled model pipelines.
4. **Storage:** DuckDB for local analytics; PostgreSQL/other transactional services only when needed.
5. **Provenance:** permission contracts, processing runs and validation.

## Coordinate system

The demo court uses 94 feet along x and 50 feet along y, origin at the top-left of a full-court drawing. Left/right hoop positions are (5.25,25) and (88.75,25). Provider-specific transforms must be explicit. Court display uses a fixed realistic full-court view; source data must not be silently flipped.

## Current capability boundaries

- Shooting density is shot-event density, **not** tracking occupancy.
- Tracking examples are isolated synthetic snapshots, not live trajectories.
- Remote URLs (including YouTube) are preview only. Frame extraction and optional pose analysis require a local authorized video.
- Joint angles are uncalibrated 2D image-plane estimates; no diagnosis or 3D forces inferred.
- Interface, docs and project-facing language are English.

## Repository policy

One evolving codebase; short-lived feature branches, tests and incremental changes, no duplicate version folders.
