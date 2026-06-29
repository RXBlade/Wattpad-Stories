# Implementation Plan

Status: Draft

## Milestone 1: Local Text Ingestion

- Create ingestion CLI
- Read supported story files from `story_inbox/`
- Extract title and body
- Write raw manifests to `temp/manifests/raw/`

## Milestone 2: Manifest Schema

- Define Pydantic schema for story manifests
- Validate required fields and allowed source types

## Milestone 3: Normalization

- Clean text
- Derive hook, normalized title, optional CTA
- Estimate narration duration
- Write normalized manifests

## Milestone 4: Split Logic

- Split by sentence boundaries
- Balance by estimated speech duration
- Output structured parts for later TTS/render stages