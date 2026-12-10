
"""Verify the MarketPulse foundation without contacting a data provider."""

from importlib.metadata import PackageNotFoundError, version

from src.app.main import create_app


def main() -> None:
    for dependency in ("dash", "pandas", "yfinance"):
        try:
            installed_version = version(dependency)
        except PackageNotFoundError as exc:
            raise SystemExit(
                f"Dépendance manquante : {dependency}. "
                "Exécuter python -m pip install -r requirements.txt"
            ) from exc
        print(f"[OK] {dependency} {installed_version}")

    app = create_app()
    if app.layout is None:
        raise SystemExit("[ERREUR] Dash n'a pas de page d'accueil")

    print("[OK] Application Dash initialisable sans connexion Yahoo Finance")
    print("[OK] Setup MarketPulse validé")


if __name__ == "__main__":
    main()
