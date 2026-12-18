from dataclasses import dataclass
import random
import statistics


@dataclass(frozen=True)
class Ergebnis:
    bewerbungen: int
    interviews: int
    angebote: int


def simuliere_bewerbungsprozess(p_interview, p_offer_nach_interview, p_accept, rng):
    """Simuliert bis zur ersten angenommenen Angebotszusage."""
    for name, p in {
        "p_interview": p_interview,
        "p_offer_nach_interview": p_offer_nach_interview,
        "p_accept": p_accept,
    }.items():
        if not 0 <= p <= 1:
            raise ValueError(f"{name} muss zwischen 0 und 1 liegen.")

    bewerbungen = interviews = angebote = 0
    while True:
        bewerbungen += 1
        if rng.random() < p_interview:
            interviews += 1
            if rng.random() < p_offer_nach_interview:
                angebote += 1
                if rng.random() < p_accept:
                    return Ergebnis(bewerbungen, interviews, angebote)


def simuliere_szenario(n_simulationen, seed, p_interview, p_offer_nach_interview, p_accept):
    if n_simulationen <= 0:
        raise ValueError("n_simulationen muss größer als 0 sein.")
    rng = random.Random(seed)
    return [
        simuliere_bewerbungsprozess(p_interview, p_offer_nach_interview, p_accept, rng)
        for _ in range(n_simulationen)
    ]


def kennzahlen(ergebnisse):
    if not ergebnisse:
        raise ValueError("Die Ergebnisliste darf nicht leer sein.")
    werte = [e.bewerbungen for e in ergebnisse]
    n = len(werte)
    mean = statistics.mean(werte)
    sd = statistics.stdev(werte) if n > 1 else 0.0
    se = sd / (n ** 0.5)
    q = statistics.quantiles(werte, n=4, method="inclusive") if n > 1 else [werte[0]] * 3
    return {
        "n_simulationen": n,
        "mittelwert_bewerbungen": mean,
        "median_bewerbungen": statistics.median(werte),
        "standardabweichung": sd,
        "standardfehler_mittelwert": se,
        "ci95_unten": mean - 1.96 * se,
        "ci95_oben": mean + 1.96 * se,
        "minimum": min(werte),
        "q25": q[0],
        "q75": q[2],
        "maximum": max(werte),
        "mittelwert_interviews": statistics.mean(e.interviews for e in ergebnisse),
        "mittelwert_angebote": statistics.mean(e.angebote for e in ergebnisse),
    }
