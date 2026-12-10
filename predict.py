import json
import sys
import math


def load_thetas(path: str) -> tuple[float, float]:
    try:
        with open(path) as f:
            data = json.load(f)
        return float(data["theta0"]), float(data["theta1"])
    except FileNotFoundError:
        return 0.0, 0.0
    except (
        json.JSONDecodeError, ValueError,
        KeyError, TypeError
    ):
        print("Error on the JSON: both theta0 and theta1 are init at 0.0",
              file=sys.stderr)
        return 0.0, 0.0


def estimate_price(theta0: float, theta1: float, km: float) -> float:
    return theta0 + theta1 * km


def predict(path: str, km: float) -> float:
    theta0, theta1 = load_thetas(path)
    return estimate_price(theta0, theta1, km)


def main() -> None:
    try:
        km = float(input("Mileage: "))
    except (EOFError, KeyboardInterrupt):
        print()
        return None
    except Exception as e:
        print(e, file=sys.stderr)
        sys.exit(1)
    if km < 0:
        print("km should be positive float", file=sys.stderr)
        sys.exit(1)
    if not math.isfinite(km):
        print("km must be a finite number", file=sys.stderr)
        sys.exit(1)
    print("Price:", predict("thetas.json", km))


if __name__ == "__main__":
    main()
