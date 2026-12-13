# ft_linear_regression

Predict the price of a car from its mileage with a single-feature linear regression, trained from scratch by gradient descent (42 school project, AI/ML branch).

![Python](https://img.shields.io/badge/python-3.12+-blue) ![Status](https://img.shields.io/badge/status-done-brightgreen)

## Overview

The model is a straight line:

```
estimatePrice(mileage) = θ0 + θ1 × mileage
```

`train.py` learns `θ0` and `θ1` from `data.csv` without any ML library:

- **Min-max normalization** of mileage and price so gradient descent converges fast and stably.
- **Batch gradient descent** with simultaneous updates of both parameters.
- **Denormalization** of the learned thetas back to real units (km → €), saved to `thetas.json`.

`predict.py` reads those thetas and returns the estimated price for a mileage typed by the user. Before training (no `thetas.json`), both thetas default to `0`.

## Project structure

| File | Role |
| --- | --- |
| `train.py` | Loads `data.csv`, runs gradient descent, writes `thetas.json` |
| `predict.py` | Prompts for a mileage and prints the estimated price |
| `plot.py` | Scatter plot of the dataset with the fitted regression line |
| `data.csv` | Training data (`km`, `price`) |

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Usage

```bash
make install       # create the venv and install dependencies
make run-train     # train the model -> thetas.json
make run-predict   # Mileage: 100000 -> Price: ...
make run-plot      # visualize data + regression line
```

Other targets: `make lint` (flake8 + mypy), `make lint-strict`, `make clean`, `make fclean`.

## Result

After training on the provided dataset:

```
θ0 ≈ 8499.60
θ1 ≈ -0.02145
```

The car loses about **€21 per 1,000 km**, starting from roughly **€8,500** at 0 km.
