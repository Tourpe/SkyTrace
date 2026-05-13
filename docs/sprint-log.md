# Sprint Log

Track outcomes at the end of each sprint.

## Sprint Entry Template

### Sprint ID

Example: Sprint 0

### Sprint Goal

What was this sprint intended to deliver?

### Completed Work

List delivered files, structure, and behavior.

### Acceptance Check Results

Document each acceptance criterion and whether it passed.

### Manual Verification Evidence

List the exact checks performed and what was observed.

### Deferred Items

What was intentionally left out for future sprints?

### Risks and Open Questions

What remains uncertain?

### Next Sprint Focus

What is the highest-priority next increment?

---

## Sprint Entry

### Sprint ID

Sprint 0

### Sprint Goal

Create a beginner-friendly repository baseline with clear rules and documentation,
without requiring connected hardware.

### Completed Work

- Created baseline folder structure for docs, samples, source domains, and tests.
- Added documentation templates for setup notes, hardware log, troubleshooting,
	and sprint outcomes.
- Added placeholder readmes for app/display/adsb/config/hardware boundaries.
- Updated root README with project purpose, Sprint 0 status, out-of-scope list,
	manual verification, and first commit message guidance.
- Added project governance in PROJECT_PRINCIPLES.md.

### Acceptance Check Results

- Folder structure present: PASS
- README explains project and Sprint 0 scope: PASS
- docs/hardware-log.md template usable: PASS
- docs/setup-notes.md template usable: PASS
- docs/sprint-log.md template usable: PASS
- docs/troubleshooting.md exists with starter structure: PASS
- samples/adsb/README.md placeholder exists: PASS
- Project principles file exists with required constraints: PASS
- No hardware required for verification: PASS

### Manual Verification Evidence

1. Opened repository in VS Code.
2. Confirmed existence of docs/, samples/adsb/, src/*, and tests/.
3. Read README and confirmed project purpose and sprint boundaries are clear.
4. Opened docs/hardware-log.md and confirmed test template structure.
5. Opened docs/sprint-log.md and confirmed sprint entry template and completion entry.
6. Confirmed no runtime code path depends on connected hardware.

### Deferred Items

- Aircraft tracking implementation
- ADS-B hardware integration and decoder tooling
- UI implementation
- Configuration loading implementation
- Live API integration
- LED logic
- Deployment and auto-start behavior

### Risks and Open Questions

- Hardware setup details are still unknown and should be logged as experiments
	in later sprints.
- The constitution template under .specify/memory/constitution.md is not yet
	project-specific and may need ratification later.

### Next Sprint Focus

Specify and implement the first mock-mode feature slice that demonstrates
functional behavior without hardware.

---

## Sprint Entry

### Sprint ID

Sprint 1

### Sprint Goal

Deliver the first working product slice by rendering one readable aircraft card
from mock data with no hardware or internet dependency.

### Completed Work

- Added startup entrypoint: `src/app/main.py`
- Added local mock data source: `src/app/mock_aircraft_data.py`
- Added display renderer: `src/display/aircraft_card.py`
- Added smoke tests: `tests/test_mock_aircraft_card.py`
- Updated `README.md` with run command, verification checklist, and
	mock-mode boundaries

### Acceptance Check Results

- App starts locally without hardware: PASS
- One aircraft card renders from mock data: PASS
- Card shows required fields and source label: PASS
- No ADS-B hardware integration present: PASS
- No live API usage: PASS
- No internet requirement for verification: PASS
- Display logic separated from hardware logic: PASS
- Documentation explains run and verification: PASS
- Verification path provided (tests + manual): PASS
- Mock mode is explicit and visible: PASS

### Acceptance Criteria Mapping Table

| Spec Criterion | Evidence | Result |
|---|---|---|
| Local start without hardware | `python -m src.app.main` succeeds with no devices connected | PASS |
| One aircraft card displayed | Single card block rendered by `render_aircraft_card()` | PASS |
| Required fields visible | Card output includes callsign, altitude, speed, heading, distance, last updated, source | PASS |
| No ADS-B hardware access | Startup path uses only `src/app/mock_aircraft_data.py` | PASS |
| No live APIs | No network/API calls in Sprint 1 startup/display modules | PASS |
| No internet required | Output unchanged when offline | PASS |
| Display logic separated | Startup in `src/app/`, rendering in `src/display/` | PASS |
| Docs updated | `README.md` and sprint log updated with run/verify guidance | PASS |
| Verification provided | Smoke tests + manual verification checklist | PASS |
| Mock mode explicit | Output includes `Mode: mock data` and card source `mock data` | PASS |

### Manual Verification Evidence

1. Ran `python -m src.app.main` from repository root.
2. Confirmed one aircraft card rendered with all required fields.
3. Confirmed output shows `Mode: mock data` and card source `mock data`.
4. Confirmed feature behavior does not require connected hardware.
5. Confirmed run instructions in `README.md` are sufficient to repeat the test.

### Deferred Items

- Live ADS-B reception and USB receiver integration
- External APIs and internet-backed data
- Maps and nearest-aircraft logic
- Configuration loading system
- Raspberry Pi auto-start and deployment automation
- LED strip/ring behavior

### Risks and Open Questions

- Future transition from static mock values to dynamic sample streams should keep
	the same display contract.
- Hardware integration sprint must preserve mock-mode fallback behavior.

### Next Sprint Focus

Add a small next-step enhancement while preserving mock mode and strict
hardware-isolation boundaries.

---

## Sprint Entry

### Sprint ID

Sprint 2

### Sprint Goal

Add a local configuration file and startup-time config validation while
preserving the existing mock aircraft card and hardware-independent workflow.

### Completed Work

- Added local config file: `config/default.json`
- Added config package marker: `src/config/__init__.py`
- Added config loader and validation: `src/config/loader.py`
- Updated startup flow in `src/app/main.py` to read config before rendering
- Added config loader tests: `tests/test_config_loader.py`
- Updated mock-card tests to cover config-backed mock startup
- Updated `src/config/README.md` and root `README.md` for Sprint 2 usage

### Acceptance Check Results

- App starts locally without hardware: PASS
- App reads config from local file during startup: PASS
- Config includes required Sprint 2 fields: PASS
- Mock aircraft card remains visible when mode is `mock`: PASS
- Card source still shows `mock data`: PASS
- Missing config shows clear error: PASS
- Invalid config shows clear validation error: PASS
- Config logic remains under `src/config/`: PASS
- Startup remains under `src/app/`: PASS
- Display rendering remains under `src/display/`: PASS
- Beginner-friendly docs updated: PASS
- Verification provided (tests + manual): PASS

### Acceptance Criteria Mapping Table

| Spec Criterion | Evidence | Result |
|---|---|---|
| Local start without hardware | `python -m src.app.main` runs with no devices connected | PASS |
| Reads config file on startup | `src/app/main.py` calls `load_application_config()` | PASS |
| Required settings present | `config/default.json` includes the five Sprint 2 settings | PASS |
| Mock mode preserved | Valid config with `mode: mock` still renders the mock card | PASS |
| Source label preserved | Rendered card still includes `Source: mock data` | PASS |
| Missing config handled clearly | Loader raises clear missing-file error | PASS |
| Invalid config handled clearly | Loader rejects invalid mode, units, coordinates, and refresh interval | PASS |
| Config logic separated | Config parsing stays in `src/config/loader.py` | PASS |
| Startup logic separated | Startup orchestration remains in `src/app/main.py` | PASS |
| Display logic separated | Rendering remains in `src/display/aircraft_card.py` | PASS |
| Docs updated | `README.md` and `src/config/README.md` explain config flow | PASS |
| Verification path provided | Automated tests plus README manual steps | PASS |

### Manual Verification Evidence

1. Ran `python3 -m unittest tests/test_config_loader.py tests/test_mock_aircraft_card.py`.
2. Confirmed all 9 tests passed.
3. Ran `python -m src.app.main` from repository root.
4. Confirmed output shows `SkyTrace Sprint 2` and `Mode: mock`.
5. Confirmed one aircraft card rendered with source `mock data`.
6. Confirmed missing and invalid config steps are documented in `README.md`.

### Deferred Items

- Live ADS-B reception and USB receiver integration
- Sample ADS-B parsing
- External APIs and internet-backed data
- Maps and nearest-aircraft logic
- Raspberry Pi auto-start and deployment automation
- LED strip/ring behavior
- Settings UI

### Risks and Open Questions

- Future non-mock modes should be added without weakening the current clear
	startup validation messages.
- If config settings expand in later sprints, documentation should stay short
	and beginner-focused.

### Next Sprint Focus

Build the next small behavior slice on top of the config-backed mock startup
without introducing hardware or live data dependencies.
