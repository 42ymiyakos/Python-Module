import importlib


def main() -> None:
    print("REAGENT STATUS: Loading reagents...\n")

    print("Checking dependencies:")
    missing = False
    for name, description in (
        ("pandas", "Data manipulation ready"),
        ("numpy", "Numerical computation ready"),
    ):
        try:
            module = importlib.import_module(name)
        except ImportError:
            print(f"[MISSING] {name}")
            missing = True
        else:
            print(f"[OK] {name} ({module.__version__}) - {description}")

    print("\npip vs Poetry:")
    print(
        "  requirements.txt declares what to install; "
        "pip resolves it at install time.\n"
        "  pyproject.toml declares the same constraints, "
        "and Poetry pins the resolved\n"
        "  versions in poetry.lock so every install is identical.\n"
    )

    if not missing:
        print("All reagents present and accounted for.")
    else:
        print("Install missing dependencies from Python-Module-05bis:")
        print(
            "  pip: lab_env/bin/python -m pip install "
            "-r ex0/requirements.txt"
        )
        print("  Poetry: .venv/bin/poetry -C ex0 install")


if __name__ == "__main__":
    main()
