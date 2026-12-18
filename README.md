# Monte-Carlo-Simulation: Bewerbungsprozess

## Forschungsfrage
Wie viele Bewerbungen benötigt eine Person im Modell durchschnittlich, bis sie ein Jobangebot erhält und dieses annimmt?

## Kennzahlen und Quellen
SmartRecruiters, *Recruiting Benchmarks 2025 Report*, Germany Scorecard (PDF-Seite 47):
- 5,4 % der Bewerber:innen wurden interviewt.
- 1,4 % der Bewerber:innen erhielten ein Jobangebot.
- 91 % der Jobangebote in Deutschland wurden angenommen.

Quellen:
- Bericht (Germany Scorecard): https://ta.smartrecruiters.com/rs/664-NIC-529/images/Recruitment-Benchmarks-2025-Report.pdf#page=47
- SmartRecruiters, Benchmark Recruiting Metrics for Germany: https://www.smartrecruiters.com/resources/article/benchmark-recruiting-metrics-for-germany/
- Deutschsprachige Seite: https://www.smartrecruiters.com/de/resources/article/benchmark-recruiting-in-deutschland/

Die bedingte Wahrscheinlichkeit für ein Angebot nach einem Interview wird nicht separat berichtet. Daher wird sie im Modell abgeleitet: 0,014 / 0,054 ≈ 25,9 %. Das setzt voraus, dass die beiden Kennzahlen vergleichbare Bezugsgrößen haben und Angebote zur Teilmenge der interviewten Bewerber:innen gehören. 25,9 % ist also eine Modellableitung, kein direkt berichteter Messwert.

Die Daten beschreiben allgemeines Recruiting in Deutschland, nicht speziell Werkstudentenstellen. Werte in der Sensitivitätsanalyse sind hypothetische Szenarien und keine zusätzlichen empirischen Werte.

## Annahmen und Grenzen
- Jede Bewerbung ist ein unabhängiger Versuch mit konstanten Wahrscheinlichkeiten.
- Unterschiede zwischen Berufen, Branchen, Bewerbenden und Arbeitgebern werden nicht individuell modelliert.
- Wartezeiten werden nicht simuliert.
- Das Modell endet bei der ersten angenommenen Zusage.
- Das Ergebnis ist eine Modellschätzung, keine persönliche Prognose.

## Projektstruktur
```text
bewerbungsprozess-simulation/
├── README.md
├── requirements.txt
├── pyproject.toml
├── parameter.toml
├── .gitignore
├── data/raw/
├── data/processed/
├── notebooks/01_exploration.ipynb
├── notebooks/02_simulation_und_sensitivitaetsanalyse.ipynb
├── bewerbungsmodell/
│   ├── __init__.py
│   ├── __main__.py
│   ├── simulation.py
│   └── reporting.py
├── tests/test_simulation.py
└── reports/figures/
```

## Reproduzieren
Voraussetzung: Python 3.13.x. Das Notebook ist ebenfalls auf Python 3.13 eingestellt.

macOS/Linux:
```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest tests -q
python -m bewerbungsmodell
```

Windows PowerShell:
```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest tests -q
python -m bewerbungsmodell
```

Ergebnisse werden unter `data/processed/` gespeichert; Abbildungen unter `reports/figures/`. Der CLI-Lauf erstellt ein Basishistogramm und neun zusätzliche Histogramme für die Sensitivitätsanalyse. Die Szenarioergebnisse stehen in `data/processed/sensitivitaet.csv`.

## Notebook
`notebooks/02_simulation_und_sensitivitaetsanalyse.ipynb` enthält den vollständigen Notebook-Code aus `yolo.ipynb`: Basissimulation, statistische Auswertung, Basishistogramm und neun Sensitivitätsszenarien mit eigenen Histogrammen. Wähle in Jupyter/VS Code den Kernel **Python 3.13** und führe die Zelle aus. Für reproduzierbare Projektläufe ist alternativ `python -m bewerbungsmodell` vorgesehen; dabei werden Dateien in die Projektordner geschrieben. Beim Start werden zusätzlich neun Sensitivitätsszenarien simuliert: Für jeden der drei Modellparameter werden die drei in `parameter.toml` definierten Werte einzeln getestet, während die übrigen Parameter auf ihren Basiswerten bleiben. Die neun Histogramme liegen in `reports/figures/sensitivity/`; `data/processed/sensitivitaet.csv` fasst Mittelwert, Median und theoretischen Erwartungswert je Szenario zusammen. Werte der Sensitivitätsanalyse sind hypothetische Szenarien und keine zusätzlichen empirischen Messwerte.

## Ausgewiesene Kennzahlen
Mittelwert, Median, Standardabweichung, Standardfehler, approximatives 95%-Konfidenzintervall, Minimum, Maximum, 25%- und 75%-Quantil sowie durchschnittliche Interviews und Angebote. Der theoretische Erwartungswert wird als Vergleich ausgegeben. Das Konfidenzintervall beschreibt nur die Monte-Carlo-Unsicherheit unter dem Modell, nicht die Unsicherheit der empirischen Eingabewerte.

## Ordnerregeln
`parameter.toml` ist die zentrale Quelle für Seed und Annahmen. `bewerbungsmodell/` enthält Modelllogik, `tests/` prüft sie, `notebooks/` dient Exploration und Erklärung. Rohdaten werden nicht überschrieben; abgeleitete Dateien und Grafiken werden per Code erzeugt. `.venv`, Zugangsdaten und personenbezogene Daten gehören nicht ins Repository.
