# Cybersecurity Threat Detection · quality review

**READY FOR OWNER REVIEW** · 2026-12-21 · Windows x64, CPython 3.11.16. Independent source copy, one freshly installed project environment and a fresh notebook kernel. No Git revision was created. Linux execution was outside the observed environment.

| Check | Expected | Observed | Status | Evidence |
|---|---|---|---|---|
| installation | Install from pinned development requirements | pip install -r requirements-dev.txt | PASS | requirements-dev.txt |
| dependencies | Compatible installation | python -m pip check | PASS | No broken requirements found |
| syntax | Compilable Python | python -m compileall -q app.py src data tests | PASS | Source tree |
| pytest | Project-specific assertions pass | 7 passed in 5.35s | PASS | tests/ |
| ruff | Clean static checks | python -m ruff check . | PASS | Source and notebook |
| notebook | Generation through guided evaluation executes | Fresh kernel executed exploratory_analysis.ipynb | PASS | notebooks/verify.py |
| results | Fixed-sample comparison | Seed 42, scale 1; current and guided settings below | PASS | src/model.py |
| launch | Local service responds | http://127.0.0.1:8520 | PASS | Streamlit health endpoint |
| desktop | 1440 × 900 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-desktop.png |
| mobile | 390 × 844 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-mobile.png |
| server_log | No uncaught application error | Inspected server output | PASS | Isolated launch |

## Numerical audit

For the seed-42 default, 400 reviews yield 122 true positives and 278 false positives. Independently, 122/400 gives 30.5% precision and 278/(60 × 20) gives 0.2317 false positives per device-day. The tests perturb future counts, invert truth labels and exercise cold starts and stable ties.

```text
43200 generated rows
20 reviews/day
Isolation Forest sent 400 device-hours for review. Precision was 30.5%, recall was 31.7%, and false positives averaged 0.232 per device-day.
                   Precision (%)  Recall (%)  False positives / device-day
Isolation Forest         30.5000     31.6883                        0.2317
Rolling deviation        42.4242     43.6364                        0.1900
40 reviews/day
Isolation Forest sent 770 device-hours for review. Precision was 21.6%, recall was 43.1%, and false positives averaged 0.503 per device-day.
                   Precision (%)  Recall (%)  False positives / device-day
Isolation Forest         21.5584     43.1169                        0.5033
Rolling deviation        28.7856     49.8701                        0.3958
```

## Interaction and repository review

AppTest changes the seed, decision and detail selection, visits every stage, then verifies the restored default KPIs. Export tests compare selected keys and values after a CSV round trip and parse the JSON settings. Browser checks use reduced motion and verify page width at each stage. The source copy runs without neighboring projects, credentials or downloaded runtime data. Local documentation and screenshot links are relative.

## Findings

No blocking failure remains in the executed checks.

The earlier cross-project placeholder tests and results are superseded. Remaining modeling limits: These are end-of-day rankings on synthetic aggregate counts. Maintenance can mimic unusual activity, and percentile ties can make queue order sensitive to the documented tie-break rule.

## Browser downloads and boundaries

Chromium changed the decision to **40 reviews/day** and selected **D001**. The downloaded JSON reproduced the three displayed metrics (21.558, 43.117, 0.503). All 480 downloaded CSV rows matched a fresh calculation, including column values, ordering and IDs. Reset restored the original three values and the All selection.

Scale 0.5 with seed 0 generated 21,600 records. Scale 2 with seed 99999 generated 86,400. The most stressful decision option ran at both ends of the numerical control. The output contained 14,400 and 57,600 detail rows respectively.

## Reproduction

Windows 11 build 26300, AMD64. Run these commands from this project’s root using its installed environment. The clean-source audit used the same interpreter against a temporary copy.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe notebooks/verify.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8520
```

All relative Markdown file links and the three PNG dimensions were verified. The application disables Streamlit usage telemetry in its local config. Desktop and mobile denote Chromium viewport sizes. Native mobile devices, screen readers and Linux were outside the test matrix.
