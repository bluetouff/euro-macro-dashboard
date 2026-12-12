"""Render the separate /en/ document, using the same root snapshot."""

from pathlib import Path


def render_english(source: str) -> str:
    # Keep one renderer and one set of snapshots. Fail if the shell changes.
    replacements = (
        ('<html lang="fr">', '<html lang="en">'),
        ('Le radar macro de la zone euro par l0g : indicateurs BCE, Eurostat et DG ECFIN, sources datées et méthode publique.',
         'Euro area indicators from the ECB, Eurostat and DG ECFIN, with dates, sources and methodology.'),
        ('Aller au tableau de bord', 'Skip to dashboard'),
        ('href="https://l0g.fr/"', 'href="https://l0g.fr/en/"'),
        ('aria-label="l0g, accueil"', 'aria-label="l0g home"'),
        ('Lire les mécanismes</strong>avant qu’ils deviennent l’événement',
         'Understand the forces</strong>behind the headlines'),
        ('Retour à l0g.fr', 'Back to l0g.fr'),
        ("Chargement de l'instantané…", 'Loading the latest data…'),
        ('Activez JavaScript pour lire le tableau de bord. Les <a href="snapshot.json">données datées</a> restent accessibles.',
         'Turn on JavaScript to view the dashboard or <a href="../snapshot.json">download the dated snapshot</a>.'),
        ('src="snapshot.js"', 'src="../snapshot.js"'),
        ("const english = new URLSearchParams(window.location.search).get('lang') === 'en';", "const english = true;"),
        ("href='?view=\"+view+\"&amp;lang=", "href='../?view=\"+view+\"&amp;lang="),
    )
    for before, after in replacements:
        if before not in source:
            raise ValueError(f"Unrecognised page template at {before!r}")
        source = source.replace(before, after)
    return source


if __name__ == "__main__":
    template = Path(__file__).resolve().parents[1] / "index.html"
    print(render_english(template.read_text(encoding="utf-8")), end="")
