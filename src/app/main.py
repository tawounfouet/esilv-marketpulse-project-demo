
"""Minimal Dash entrypoint used to validate the project setup (Issue #1).

The functional dashboard, live data and calculations are implemented in later Issues.
"""

import os

from dash import Dash, html


def create_app() -> Dash:
    """Build a startup page without external API calls or financial data."""
    app = Dash(__name__)
    app.title = "MarketPulse - Initialisation"
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P("Socle du projet initialisé avec succès."),
            html.P(
                "Dashboard comparatif, données financières et indicateurs : "
                "fonctionnalités à développer dans les Issues suivantes."
            ),
            html.P("Aucune donnée financière LIVE n'est affichée sur cette page."),
        ],
        style={
            "fontFamily": "system-ui, sans-serif",
            "maxWidth": "800px",
            "margin": "5rem auto",
            "lineHeight": "1.6",
            "padding": "0 1.5rem",
        },
    )
    return app


def main() -> None:
    """Launch the development server on localhost."""
    port = int(os.environ.get("PORT", "8050"))
    app = create_app()
    app.run(host="127.0.0.1", port=port, debug=False)


if __name__ == "__main__":
    main()
