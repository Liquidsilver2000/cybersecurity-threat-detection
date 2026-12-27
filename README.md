# Cybersecurity Threat Detection

Which unusual device-hours can a fixed daily review budget recover? Compare 20 and 40 reviews per day with the same scored hourly event counts.

**Author** Sital Nayee · Constellations of Intelligence · Synthetic demonstration

## Executive summary

Rank fictional aggregate activity using a learned anomaly score and a rolling deviation baseline. Evaluate review workload against simulator labels. A larger queue may recover more unusual hours while also consuming review time on ordinary maintenance. Review precision alongside recall and false positives per device-day.

## Data and analytical workflow

60 pseudonymous devices report integer event counts once an hour for 30 days. Poisson activity follows work hours and weekend cycles. Scheduled maintenance and randomly injected dips or bursts sometimes look similar. No real identifiers or network access are involved.

For each device and hour of day, shift counts back before averaging up to seven prior days. Require three available observations. Eligible rows before day 10 fit the detector; days 10–29 are evaluated. Maintenance and unusual labels are reserved for interpretation and scoring. Fit an Isolation Forest on count, historical expectation, signed deviation and calendar features. Compare against absolute historical deviation. Convert both to training-score percentiles, apply the sensitivity cutoff and review up to the daily budget per method. Break score ties by timestamp and device.

```mermaid
flowchart LR
  A[Synthetic inputs] --> B[Preparation] --> C[Model and baseline] --> D[Evaluation] --> E[Scenario comparison]
```

Use Scenario controls to set the seed, scale and decision. Workflow opens nine analysis stages. The detail selector filters the plots and exported CSV. JSON records the run settings. View Case Study explains the current result.

## Installation and launch

Use Python 3.11 from the repository root. Dependencies are pinned in the requirements files.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m streamlit run app.py --server.port 8520
```

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py --server.port 8520
```

## Testing

Activate the environment (PowerShell: `.\.venv\Scripts\Activate.ps1`) and run from this directory. The notebook also supports a kernel started in `notebooks/`.

```sh
python -m pip check
python -m pytest -q
python -m ruff check .
python notebooks/verify.py
```

## Architecture

Streamlit serves the dashboard from `app.py` using the local `.streamlit/` theme. NumPy and pandas power `data/` and `src/`. Plotly draws interactive views. scikit-learn fits Isolation Forest on historical device-hours. `tests/` exercises algorithms and UI behavior. `notebooks/` reproduces the analysis. `assets/screenshots/` contains browser evidence when captured.

## Limitations and future work

These are end-of-day rankings on synthetic aggregate counts. Maintenance can mimic unusual activity, and percentile ties can make queue order sensitive to the documented tie-break rule. Test season changes and analyst review costs in a longer simulation.

[Methodology](docs/methodology.md) · [Field dictionary](docs/data_dictionary.md) · [Validation report](QA_REPORT.md)

## Reproduced findings

Python 3.11, seed 42, scale 1, default minimum training-score percentile.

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

![Dashboard at desktop width](assets/screenshots/dashboard-desktop.png)


![Analytical workflow](assets/screenshots/02_analytical_workflow.png)

*Analytical workflow: representative analytical results from the application.*
[Mobile dashboard](assets/screenshots/dashboard-mobile.png) · [Guided comparison](assets/screenshots/guided-comparison.png)
