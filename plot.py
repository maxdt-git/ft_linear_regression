import matplotlib.pyplot as plt
from train import extract_csv
from predict import load_thetas, estimate_price


mileages, prices = extract_csv("data.csv")
theta0, theta1 = load_thetas("thetas.json")

x1 = min(mileages)
x2 = max(mileages)
y1 = estimate_price(theta0, theta1, x1)
y2 = estimate_price(theta0, theta1, x2)

plt.scatter(mileages, prices, label="Data")
plt.plot([x1, x2], [y1, y2], color="red", label="Model")

plt.xlabel("Mileage (km)")
plt.ylabel("Price (€)")
plt.title("Car price vs mileage")
plt.legend()
plt.show()
