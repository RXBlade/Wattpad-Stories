# AGENTS.md

## Purpose

This repository builds a modular story-to-short-video generator for TikTok-style vertical videos.

The system takes user-provided story text, processes it into short-form narrative segments, generates narration and captions, renders a 9:16 video, and optionally prepares it for publishing.

This project must follow a local-first architecture:
- local text input first
- rendering pipeline second
- optional source adapters later
- optional publishing adapters last

Do not start by implementing live Wattpad scraping.

## Project goals

Primary goal:
- Build a stable and fast local pipeline that converts story text into polished vertical videos.

Secondary goals:
- Keep the architecture reusable for Wattpad, Reddit-style stories, creepypastas, SCP-style content, confession stories, and future text sources.
- Keep every stage independently testable.
- Keep the system easy to run on Linux with Docker or directly in Python.
- Make the workflow friendly to Cline and other coding agents.

## Non-goals for early milestones

Do not prioritize these in the first milestones:
- live scraping from Wattpad or any external site
- direct TikTok publishing
- cloud deployment
- heavy UI polish
- large architecture refactors without approval
- adding many optional providers before the first end-to-end pipeline works

## Core architecture

The project must remain split into these stages:

1. ingest
2. normalize
3. split
4. tts
5. captions
6. render
7. publish

Rules:
- each stage must have a clear input and output
- each stage must be runnable independently
- each stage must be testable independently
- each stage should pass data via JSON manifests or typed models
- do not tightly couple one stage’s internal logic to another stage’s implementation

## Local-first source policy

Source ingestion must begin with local files placed into a local inbox directory.

Approved early input methods:
- `.txt`
- `.md`
- `.json` if clearly documented

Do not assume scraping rights or API availability for third-party platforms.
Treat external source adapters as optional plugins that feed data into the same local pipeline.

Source collection logic must never be hard-wired into rendering logic.

## Repository structure

Prefer this structure unless explicitly changed:

```text
.
├── AGENTS.md
├── README.md
├── pyproject.toml
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── apps/
│   ├── cli/
│   ├── api/
│   └── worker/
├── packages/
│   ├── core/
│   ├── ingest/
│   ├── normalize/
│   ├── split/
│   ├── tts/
│   ├── captions/
│   ├── render/
│   ├── publish/
│   └── schemas/
├── story_inbox/
├── assets/
│   ├── backgrounds/
│   ├── music/
│   └── fonts/
├── temp/
├── output/
├── tests/
└── docs/
```

If the repository begins smaller, keep the stage boundaries even if fewer folders exist at first.

## Preferred stack
Default implementation preferences:
- Python for pipeline logic
- FFmpeg for rendering
- JSON manifests or Pydantic models for stage boundaries
- Docker Compose for reproducible local execution
- CLI-first before heavy web UI
- simple config files over hardcoded constants

Use additional tools only when they clearly improve delivery.

## Coding style
General preferences:
- prefer readable and boring code over clever code
- prefer small functions with clear responsibilities
- prefer explicit naming over abbreviations
- avoid large god-files
- avoid hidden side effects
- keep configuration external where practical
- keep file paths and output locations predictable

When editing:
- change as little as necessary
- do not refactor unrelated code
- do not rename files casually
- do not introduce architecture churn without a clear reason

## Agent workflow
All coding agents working in this repository must follow this workflow:

1. Read `AGENTS.md` first.
2. For large tasks, produce a short plan before coding.
3. Work in small milestones.
4. Implement one stage or one bounded improvement at a time.
5. Validate the change before moving to the next milestone.
6. Avoid unrelated edits.

For ambiguous tasks:
- ask for clarification if the ambiguity affects architecture
- otherwise choose the simplest local-first option

## Planning rules
Use plan-first execution for non-trivial work.

A good plan:
- identifies the exact files to create or modify
- names the stage being implemented
- defines inputs and outputs
- states how success will be tested
- does not mix multiple major milestones together

Bad plans:
- “build the whole project”
- “make Wattpad fully work”
- “improve everything”
- “refactor for flexibility” without specific scope

## Prompt discipline for agents
When receiving instructions, prefer narrow scope over broad interpretation.

Good task shapes:
- implement local text ingestion only
- add manifest schema only
- add caption export only
- build render command builder only
- add tests for the split stage only

Bad task shapes:
- finish the full app
- explore all possible options
- improve the entire pipeline
- fix whatever looks wrong

Do not invent extra work that was not requested.

## Manifest contract
Inter-stage communication should use structured data.

Preferred options:
- JSON manifest files
- Pydantic models mirrored to JSON
- clearly documented schema fields

Each stage should either:
- enrich the manifest, or
- emit a new manifest with a clear name and location

At minimum, manifests should make it easy to trace:
- source input
- normalized text
- story parts
- audio files
- caption files
- render outputs
- publish metadata

## Stage-specific expectations

### Ingest
Responsibilities:
- scan local inbox
- load supported story files
- extract title and body
- create initial manifest

Rules:
- never overwrite original source files
- normalize encoding safely
- reject unsupported or malformed files clearly

### Normalize
Responsibilities:
- clean raw text
- remove junk formatting
- preserve sentence meaning
- identify title, hook, body, and optional CTA
- estimate duration

Rules:
- preserve the original text in manifest history where possible
- avoid aggressive rewriting in early milestones
- optimize for narration clarity, not literary perfection

### Split
Responsibilities:
- split stories into balanced short-form parts
- respect sentence boundaries
- target configurable duration ranges

Rules:
- do not split by raw character count alone
- optimize around estimated spoken duration
- support single-part and multi-part output

### TTS
Responsibilities:
- convert part text into narration audio
- support configurable voice and speed
- support intentional pause insertion

Rules:
- TTS providers must be replaceable
- provider selection must be configurable
- pause timing must not be buried in random code paths

### Captions
Responsibilities:
- create subtitle timing assets from narration or aligned text
- support stable caption placement
- support pause gaps

Rules:
- export at least `.srt`
- support `.ass` when styling is needed
- do not implement subtitles as a huge inline FFmpeg text hack when proper subtitle assets are available

### Render
Responsibilities:
- assemble final vertical video
- combine background, narration, subtitles, text overlays, and optional music
- output final mp4 to `output/`

Rules:
- target 1080x1920 by default
- keep FFmpeg command creation centralized
- do not scatter raw FFmpeg strings across unrelated files
- fonts, positions, margins, and styling must be configurable

### Publish
Responsibilities:
- prepare metadata and publishing payloads
- optionally upload to target platforms later

Rules:
- keep publish logic isolated from rendering
- rendering must work even if publishing is disabled
- third-party platform integration is a later milestone

## Configuration rules
Configuration should be explicit and easy to inspect.

Preferred locations:
- `.env` for secrets
- `.env.example` for documented placeholders
- `config/` for preset files if added later

Do not:
- hardcode secrets
- hardcode absolute machine-specific paths
- hide important runtime configuration inside deep modules

## CLI-first execution
This repository should always support a clear CLI workflow.

Examples of good future commands:
- `python -m apps.cli ingest`
- `python -m apps.cli normalize`
- `python -m apps.cli split`
- `python -m apps.cli render`
- `python -m apps.cli run --preset standard`

A user should be able to validate each pipeline stage without needing a web UI.

## Docker expectations
Docker support is important, but Docker must not block basic local development.

Rules:
- the project should run locally without Docker where practical
- Docker should mirror the local workflow, not replace it
- container setup should stay minimal and predictable
- do not overengineer orchestration for an early-stage local tool

## File system expectations
Use these directory purposes consistently:
- `story_inbox/` for raw input stories
- `temp/` for intermediate files and manifests
- `output/` for final user-facing results
- `assets/` for reusable media resources

Do not mix final outputs into temp folders.
Do not write generated artifacts back into the source inbox.

## Testing expectations
Every non-trivial stage should have at least one happy-path test.

Minimum expectations:
- ingest test
- normalize test
- split test
- render smoke test if feasible

Tests should favor:
- deterministic sample inputs
- small fixtures
- quick runtime

Do not mark work complete if it was not validated.

## Logging and debugging
Prefer simple, useful logs.

Good logs include:
- what stage started
- which input file is being processed
- which output file was created
- any timing or duration info that helps debugging
- clear error messages with enough context to reproduce

Bad logs:
- giant noisy dumps with no structure
- silent failure
- swallowed exceptions

## Performance guidance
Optimize for fast iteration first.

Priorities:
1. correctness
2. debuggability
3. modularity
4. speed optimization after the pipeline works

Do not prematurely optimize at the cost of clarity.

## Safety and compliance
Treat third-party content and platform integrations carefully.

Rules:
- do not assume rights to external text content
- do not assume scraping is permitted
- do not block local text-to-video functionality on external platform access
- keep source adapters and publish adapters isolated from core pipeline logic

## Done criteria
A task is done only if all of the following are true:
- code is placed in the correct module or stage
- the change stays within requested scope
- the feature runs locally or has a clear runnable path
- outputs are written to the expected directories
- tests or validation steps were performed
- earlier working stages are not broken

## What agents should avoid
Do not:
- rewrite large parts of the repo without approval
- add UI before the underlying stage works
- add scraping before local ingestion works
- add publish automation before render works
- create broad speculative abstractions too early
- silently change file structure without explanation
- do unrelated cleanup during focused tasks

## How to respond to tasks
When asked to work on a task:
- briefly restate the target
- identify files likely affected
- implement only the requested scope
- report what changed
- report how it was validated
- note any blockers clearly

## First milestone default
If no milestone is specified, default to:
1. local story ingestion
2. manifest generation
3. normalization
4. split logic
5. TTS integration
6. captions
7. rendering
8. publishing later