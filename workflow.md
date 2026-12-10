# AGU 2026 Workflow and Journal

This file is both a short guide to the hackathon workflow and the participant's working journal. The agent maintains the journal under `AGENTS.md`. Preserve this guide and existing entries, and append new milestones; never rewrite the file from scratch.

This is not the final report. The final report is written separately under `reports/`.

## How this works

### Before you start

1. Fork this repository to your GitHub account, or use **Use this template** to create your own copy.
2. Clone your copy and open the folder in Claude Code, ChatGPT Codex, OpenCode, or Pi.
3. Optional: run `./start` to configure the Earthaccess inference connection and launch your agent. In a Codespace, run `./start` in the terminal.
4. Start working on your scientific question. The agent will fill in the journal sections below as the work develops.

### During the hackathon

- Work normally on your Earthdata question.
- The agent records only meaningful milestones: dataset discovery, data access, preparation, processing, analysis, visualization, interpretation, failures, blockers, and human decisions.
- You do not need to write a diary or continuously evaluate the agent.
- Do not record every prompt, response, shell command, or tool call.

### Data and work directories

- Put downloaded or staged NASA data in `data/`. Raw and staged files are ignored by Git.
- After downloading or staging data, update `data/manifest.tsv` with one row per staged file: relative path, size in bytes, modified time in UTC, and optionally a SHA-256. The manifest is tracked; the data files are not.
- Put notebooks, analysis scripts, small figures, and notes in `work/`. Commit the code and small artifacts; large intermediate outputs are ignored by `work/.gitignore`.
- Review `data/manifest.tsv` before committing. It contains only relative paths and file stats; never add credentials, signed URLs, or private filenames.

### At the end

1. Ask the agent to finalize the workflow report. A universal prompt is:

   > Finalize the AGU workflow report and prepare it for submission to the earthaccess-agu26/reports repository.

2. Review the report for accuracy and privacy.
3. Complete the participant assessment questions at the end of the report.
4. Explicitly approve submission.
5. The agent opens a pull request to `earthaccess-agu26/reports`.
6. Share the pull request URL with the organizers if you wish.

The report will be visible to people with access to the central repository. Remove or redact anything you do not want to share before approving. The agent must not submit without explicit approval, and it must not merge the pull request automatically.

Submission uses the GitHub CLI (`gh`). If it is not installed, not signed in, or your account lacks access to the central repository, the agent will explain the issue and give you the report file for manual submission.

### Platform notes

- **Claude Code:** reads `CLAUDE.md`, which imports `AGENTS.md`, and discovers the skill in `.claude/skills/`. Use your installed version's skill mechanism.
- **ChatGPT Codex:** reads `AGENTS.md` and can follow `.agents/skills/workflow-postmortem/SKILL.md` directly.
- **OpenCode:** reads `AGENTS.md` and discovers `.agents/skills/`. Mention `@workflow-postmortem` in a prompt to load the skill.
- **Pi:** reads `AGENTS.md` and discovers `.agents/skills/`. Use `/skill:workflow-postmortem` when skill commands are enabled.

The agents share the same instructions, so the workflow is the same in all four. Skill invocation differs by agent and installed version. If the skill cannot be invoked directly, use the universal prompt above.

Final submission uses `gh` and `git`, which work in PowerShell on Windows and in POSIX shells on macOS and Linux.

## Privacy

Do not record API keys, credentials, tokens, passwords, unnecessary personal information, raw NASA datasets, large data files, or private research data that has not been approved for sharing. Only the approved Markdown report is submitted to the central repository.

---

## Research objective

To best access the MODIS data the participant needs (the Landsat SST algorithm work in `~/Landsat_SST_algorithm` uses MODIS MOD07 atmospheric data, `mod07*.nc`). Specific MODIS products, region and time range: Unknown so far.

## Agent and tools

- Agent: Claude Code (Sonnet 5.5)
- Tools: `earthaccess` (planned); Python, pandas, intake-stac in the participant's notebooks

## Milestones

_Append short, factual entries below. Include only the fields that are relevant._

### YYYY-MM-DD HH:MM — Short milestone title

- **Task:** What the agent was trying to accomplish.
- **Resources:** Relevant datasets, dataset identifiers, NASA services, APIs, tools, and libraries.
- **Outcome:** Successful, partially successful, failed, or blocked.
- **Evidence:** Relevant output, artifact path, result identifier, or other verifiable evidence.
- **Human involvement:** Important participant decisions, corrections, or interventions.

### 2026-12-10 — Reviewed SST pipeline notebook errors

- **Task:** Diagnose errors in `~/Landsat_SST_algorithm/SSTpipeline-Copy1.ipynb`.
- **Resources:** `SSTutils.py`, pandas 3.x, intake-stac, setuptools.
- **Outcome:** Partially successful. Diagnosed both errors; no code changed.
- **Evidence:** `ModuleNotFoundError: pkg_resources` (intake-stac needs setuptools<81); `KeyError: 1` at `SSTutils.py:2427` (integer lookup on a label-indexed Series, pandas 3.0 behavior change).
- **Human involvement:** Participant asked about a "geopackage error"; none exists in the notebook, and the `pkg_resources` error was the likely match.

### 2026-12-10 — Streamed MOD07_L2 (Getz East, Jan 2020) into xarray

- **Task:** Find and stream MOD07 granules for Getz East, 2020-01-01 to 2020-01-31, into xarray without downloading.
- **Resources:** `earthaccess` 0.18.0, collection `MOD07_L2` v6.1 (LAADS DAAC, DOI 10.5067/MODIS/MOD07_L2.061), xarray, netCDF4; bbox (-126.46, -73.99, -114.35, -73.5) taken from the participant's `SSTtimeseries-Getz.ipynb`.
- **Outcome:** Partially successful. Search returned 309 MOD07_L2 granules (310 for MYD07_L2). Remote streaming through xarray engines failed because files are HDF4 (h5netcdf, netcdf4 file object, scipy, pydap, GDAL `/vsimem` all failed). Working approach: read bytes into RAM with `earthaccess.open`, stage in `/dev/shm` (RAM tmpfs), open with netCDF4, load, delete. Tested on 3 granules only; the full month has not been run.
- **Evidence:** `work/stream_mod07.py`, `work/search_mod07.py`; the test returned a bbox-subset Dataset with Latitude, Longitude, Water_Vapor and other variables.
- **Human involvement:** Participant chose the product (MOD07), dates, site (Getz; I picked the Getz East bbox active in their notebook) and the stream-to-xarray requirement.
