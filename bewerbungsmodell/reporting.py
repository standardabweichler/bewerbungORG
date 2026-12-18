import csv
import json
import platform
import sys
import statistics
from pathlib import Path
import matplotlib
import matplotlib.pyplot as plt

from .simulation import kennzahlen, simuliere_szenario


def schreibe_bericht(ergebnisse, p_interview, p_offer_nach_interview, p_accept, seed, output_dir, figure_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    figure_dir.mkdir(parents=True, exist_ok=True)
    stats = kennzahlen(ergebnisse)
    p_erfolg = p_interview * p_offer_nach_interview * p_accept
    stats["p_erfolg_pro_bewerbung"] = p_erfolg
    stats["theoretischer_erwartungswert"] = 1 / p_erfolg

    with (output_dir / "bewerbungen.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["bewerbungen", "interviews", "angebote"])
        writer.writerows((e.bewerbungen, e.interviews, e.angebote) for e in ergebnisse)

    metadata = {
        "frage": "Wie viele Bewerbungen bis zur Annahme eines Jobangebots?",
        "seed": seed,
        "parameter": {
            "p_interview": p_interview,
            "p_offer_nach_interview": p_offer_nach_interview,
            "p_accept": p_accept,
        },
        "kennzahlen": stats,
        "umgebung": {
            "python": sys.version,
            "plattform": platform.platform(),
            "matplotlib": matplotlib.__version__,
        },
        "quellen_und_annahmen": "Siehe README.md und parameter.toml.",
    }
    (output_dir / "ergebnis.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    values = [e.bewerbungen for e in ergebnisse]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(values, bins=30, edgecolor="black")
    ax.axvline(statistics.mean(values), linestyle="--", linewidth=2,
               label=f"Mittelwert: {statistics.mean(values):.2f}")
    ax.axvline(statistics.median(values), linestyle=":", linewidth=2,
               label=f"Median: {statistics.median(values):.2f}")
    ax.set(title="Basismodell: Bewerbungen bis zur Annahme eines Jobangebots",
           xlabel="Anzahl Bewerbungen", ylabel="Häufigkeit der Simulationsläufe")
    ax.legend()
    fig.tight_layout()
    fig.savefig(figure_dir / "bewerbungen_histogramm.png", dpi=160)
    plt.close(fig)
    return metadata


def schreibe_sensitivitaet(n_simulationen, seed, basiswerte, sensitivitaet, figure_dir, output_dir):
    """Erzeugt neun Ein-Parameter-Szenarien und je ein Histogramm plus CSV-Übersicht."""
    ziel = figure_dir / "sensitivity"
    ziel.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)
    parameter_info = [
        ("p_interview", "Intervieweinladung", "Interviewwahrscheinlichkeit"),
        ("p_offer_nach_interview", "Angebot nach Interview", "Angebotswahrscheinlichkeit nach Interview"),
        ("p_accept", "Annahme eines Angebots", "Annahmewahrscheinlichkeit"),
    ]
    zeilen = []
    laufnummer = 0
    for parameter, titel, beschreibung in parameter_info:
        for wert in sensitivitaet[parameter]:
            laufnummer += 1
            werte = dict(basiswerte)
            werte[parameter] = float(wert)
            ergebnisse = simuliere_szenario(
                n_simulationen, seed + laufnummer,
                werte["p_interview"],
                werte["p_offer_nach_interview"],
                werte["p_accept"],
            )
            bewerbungen = [e.bewerbungen for e in ergebnisse]
            mittelwert = statistics.mean(bewerbungen)
            median = statistics.median(bewerbungen)
            p_erfolg = werte["p_interview"] * werte["p_offer_nach_interview"] * werte["p_accept"]
            dateiname = f"{parameter}_{wert:.4f}".replace(".", "p") + ".png"

            fig, ax = plt.subplots(figsize=(9, 5))
            ax.hist(bewerbungen, bins=30, edgecolor="black")
            ax.axvline(mittelwert, linestyle="--", linewidth=2, label=f"Mittelwert: {mittelwert:.2f}")
            ax.axvline(median, linestyle=":", linewidth=2, label=f"Median: {median:.2f}")
            ax.set_title(f"Sensitivität: {titel} = {wert:.1%}")
            ax.set_xlabel("Bewerbungen bis zur angenommenen Zusage")
            ax.set_ylabel("Häufigkeit der Simulationsläufe")
            ax.legend()
            fig.tight_layout()
            fig.savefig(ziel / dateiname, dpi=160)
            plt.close(fig)

            zeilen.append({
                "veraenderter_parameter": parameter,
                "szenario": titel,
                "parameterwert": wert,
                "mittelwert_bewerbungen": mittelwert,
                "median_bewerbungen": median,
                "theoretischer_erwartungswert": 1 / p_erfolg,
                "histogramm": f"reports/figures/sensitivity/{dateiname}",
            })

    with (output_dir / "sensitivitaet.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=zeilen[0].keys())
        writer.writeheader()
        writer.writerows(zeilen)
    return zeilen
