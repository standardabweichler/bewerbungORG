import argparse
import json
import tomllib
from pathlib import Path

from .simulation import simuliere_szenario
from .reporting import schreibe_bericht, schreibe_sensitivitaet


def main():
    parser = argparse.ArgumentParser(description="Simuliere den Bewerbungsprozess.")
    parser.add_argument("--config", default="parameter.toml")
    args = parser.parse_args()
    config = tomllib.loads(Path(args.config).read_text(encoding="utf-8"))
    sim = config["simulation"]
    p = config["wahrscheinlichkeiten"]

    basiswerte = {
        "p_interview": p["p_interview"],
        "p_offer_nach_interview": p["p_offer_nach_interview"],
        "p_accept": p["p_accept"],
    }
    results = simuliere_szenario(
        sim["n_simulationen"], sim["seed"],
        basiswerte["p_interview"], basiswerte["p_offer_nach_interview"], basiswerte["p_accept"]
    )
    report = schreibe_bericht(
        results, basiswerte["p_interview"], basiswerte["p_offer_nach_interview"], basiswerte["p_accept"],
        sim["seed"], Path("data/processed"), Path("reports/figures")
    )

    sensitivity = config.get("sensitivitaet", {})
    if sensitivity:
        szenarien = schreibe_sensitivitaet(
            sim["n_simulationen"], sim["seed"], basiswerte, sensitivity,
            Path("reports/figures"), Path("data/processed")
        )
        print(f"Sensitivitätsanalyse: {len(szenarien)} Szenarien erstellt.")
        print("Histogramme: reports/figures/sensitivity/")
        print("Szenariovergleich: data/processed/sensitivitaet.csv")

    print(json.dumps(report["kennzahlen"], indent=2, ensure_ascii=False))
    print("Ergebnisse: data/processed/bewerbungen.csv, data/processed/ergebnis.json")
    print("Basishistogramm: reports/figures/bewerbungen_histogramm.png")


if __name__ == "__main__":
    main()
