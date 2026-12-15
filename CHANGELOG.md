## 1.10.0 (2026-12-09)
- feat: persist inference job parameters on the job row (#316)
- feat: add inference feature heatmap and classification-threshold endpoints (#320)
- chore: add software engineering team to CODEOWNERS for code reviews (#318)
- chore: bump `edvise` to 1.23.0

## 1.9.0 (2026-10-26)
- feat: pass the webapp batch id into PDP inference (#313)

## 1.8.0 (2026-10-09)
- fix: import `project_config_class` from `edvise.shared.schema_type` after edvise 1.17.2
- fix: encode 4.5Y model names for eligible inference terms (#310)
- feat: point ES inference at versioned launcher (#309)

## 1.7.0 (2026-09-22)
- feat: validate PDP uploads with bronze `dataio` converters (#306)

## 1.6.0 (2026-09-16)
- feat: return eligible academic terms via `/{inst_id}/eligible-inference-terms` and pass `term_filter` to inference (#201)
- feat: add `archived_at` timestamp to models (#300)
- feat: drop the stale `valid` field from models via Alembic migration (#303)
- fix: fetch all Databricks `EXTERNAL_LINKS` chunks in `fetch_table_data` (#299)
- fix: encode/decode Unity Catalog decimal model names via shared edvise helpers (#298)
- fix: display decimal time limits as `4.5Y` to match `3Y` (#301)
- refactor: unify local and cloud database connection setup (#300)
- chore: bump `edvise` to 1.14.4
- ci: update edvise auto-bump for the PEP 508 git pin

## 1.5.1 (2026-08-24)
- chore: pin `edvise` to 1.9.1
- ci: update edvise version check for the git pin

## 1.5.0 (2026-08-10)
- feat: cut over DB schema management to Alembic with `api-migrate` and skip flag (#286)
- feat: enable Alembic `api-migrate` on webapp Cloud Build (#289)
- feat: add `edvise-alembic` CLI for dated revision ids (#291)
- perf: stop reloading PDP course CSV for each datetime format during validation (#290)
- ci: bump stale edvise major/minor pin on release branches (#280)
- docs: add Alembic day-to-day local migration guide (#291)

## 1.4.0 (2026-07-28)
- feat: update PDP Inference pipeline name for versioned inference pipeline (#272)
- fix: send correct notification parameter names to PDP inference launcher (#281)
- fix: treat campus_name as non-PII column (#282)

## 1.3.0 (2026-07-22)
- feat: validate ES uploads with bronze `dataio` converters and Pandera (#273)
- feat: apply bronze `config.toml` `grade_map` before ES course Pandera (#273)
- feat: add PATCH endpoint to archive models (`/{inst_id}/models/{model_name}/archive`) (#274)
- feat: expose `archived` on `/models` endpoint responses (#275)

## 1.2.0 (2026-07-15)
- feat: list institution bronze volume CSVs via `/input/bronze-datasets` (#206)
- feat: import a bronze volume dataset into GCS via `/input/upload-from-volume-to-gcs-bucket` (#206)
- feat: add DELETE endpoint for model runs (`/{inst_id}/models/{model_name}/run/{job_run_id}`) (#268)
- feat: seed models and runs from `local_inst_data.json` for local development (#268)
- chore: pin `edvise` dependency to tag `v1.4.8`
- ci: add post-release shared workflow

## 1.1.0 (2026-06-29)
- feat: hook up Edvise Schema (ES) inference to the API (#253)
- feat: use batch parameters for run-inference endpoint (GenAI/Edvise/Legacy) (#257)
- feat: add `is_genai_institution` parameter to GenAI/Edvise inference job for SSoT (#254)
- feat: use `batch_id` for subfolder naming in GCS→bronze async job (#256)
- feat: expose `model_run_id` and `model_version` on RunInfo endpoints (#260)
- feat: mirror `accepted_terms` and `invite_validated` on `AccountTable` (#263)
- fix: sync ES pipeline rename and allow greater flexibility for legacy/GenAI/ES uploads (#262)
- fix: coerce Databricks model version to `str` for RunInfo responses (#264)
- refactor: remove API JSON schema validation from upload pipeline (#246)
- docs: add staging-verified shared DB schema contract for UI and API (#258)

## 1.0.0 (2026-06-16)
- feat: add GenAI as a fourth schema type (alongside PDP, Edvise, and Legacy) in API and uploads (#244)
- feat: legacy school inference Databricks job trigger (#212)
- feat: validate Edvise uploads against repo schemas (#242)
- feat: trigger Databricks GCS→bronze sync after file validation (Edvise/Legacy) (#239)
- feat: simplify create-model request to name only (#238)
- feat: add `clear_cache` option to `/eda` endpoint (#233)
- feat: establish `pyproject.toml` as canonical Edvise API version (#243)
- fix: derive PDP batch schema configs from institution schemas (#247)
- chore: bump `edvise` dependency to 1.2.0
- chore: standardize Python 3.12 across project, CI, devcontainer, and Docker
- ci: adopt DataKind shared workflows (#245)
- docs: inherit org community health files (#237)
