from predict import estimate_price
import csv
import sys
import json


def extract_csv(path: str) -> tuple[list[float], list[float]]:
    mileages: list[float] = []
    prices: list[float] = []

    try:
        with open(path, mode="r", newline="") as f:
            lecteur = csv.DictReader(f, delimiter=",")
            for line in lecteur:
                mileages.append(float(line["km"]))
                prices.append(float(line["price"]))
    except Exception as e:
        print(e)
        sys.exit(1)

    return mileages, prices


def main() -> None:
    mileages, prices = extract_csv("data.csv")
    # normalize
    norm_mileages: list[float] = []
    min_km, max_km = min(mileages), max(mileages)
    for km in mileages:
        norm_mileages.append((km - min_km) / (max_km - min_km))

    norm_prices: list[float] = []
    min_price, max_price = min(prices), max(prices)
    for price in prices:
        norm_prices.append((price - min_price) / (max_price - min_price))

    m = len(mileages)
    theta0, theta1 = 0.0, 0.0
    total_iterations = 1001
    learning_rate = 0.5

    for i in range(total_iterations):
        sum0: float = 0
        sum1: float = 0

        for km, price in zip(norm_mileages, norm_prices):
            error = estimate_price(theta0, theta1, km) - price
            sum0 += error
            sum1 += error * km

        tmp0 = learning_rate * sum0 / m
        tmp1 = learning_rate * sum1 / m

        theta0 -= tmp0
        theta1 -= tmp1

        if i % 100 == 0:
            print(f"\nAfter {i} iterations:")
            print("theta0 =", theta0)
            print(f"theta1 = {theta1}")

    # denormalize
    range_km = max_km - min_km
    range_price = max_price - min_price
    final_theta1 = theta1 * range_price / range_km
    final_theta0 = min_price + range_price * theta0 - final_theta1 * min_km

    with open("thetas.json", "w") as f:
        json.dump(
            {"theta0": final_theta0, "tetha1": final_theta1}, f, indent=4)


if __name__ == "__main__":
    # print(extract_csv("data.csv"))
    main()
