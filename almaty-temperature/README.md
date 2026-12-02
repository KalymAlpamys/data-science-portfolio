# Predicting Hourly Air Temperature in Almaty

**Tools:** Python, pandas, scikit-learn, statsmodels, matplotlib, seaborn  
**Notebook:** [`almaty_temperature.ipynb`](almaty_temperature.ipynb) · **Data:** [`data/almaty_weather_raw.csv`](data/almaty_weather_raw.csv)  
**Course:** SDS 307 Modern Regression Analysis, Homework 1 (individual work)

## Question

Can a linear model estimate the hourly air temperature in Almaty from other weather measurements? And how accurate is it when it has to make a real forecast for the next day?

## Data

- **Source:** [Open-Meteo historical weather archive](https://open-meteo.com/en/docs/historical-weather-api), point 43.24° N, 76.95° E (Almaty), downloaded through the free API.
- **One row:** one hour of weather in Almaty.
- **Size:** 70,128 rows (every hour from 1 January 2018 to 31 December 2025) and 33 columns: the time stamp and 32 measurements such as humidity, pressure, cloud cover, wind, rain, snow, sunlight and soil temperature.
- **Target:** `temperature_2m`, the air temperature 2 metres above the ground, in °C.
- The data has no missing cells and no repeated hours, so no rows were removed.

## Method

- Added calendar features: hour, month and day of the year (hour and day written as sine and cosine so that 23:00 is next to 00:00). In total 38 predictors.
- Split the data **by time**: the first 80% of hours (until 26 May 2024) for training and the last 20% (14,026 hours) for testing, so every model is tested on a later period it has not seen.
- Compared three models: the average temperature as a baseline, **linear regression** (simple and easy to interpret) and **Ridge regression** (linear regression with a penalty that keeps coefficients small, useful when many predictors are correlated).
- Checked the errors with an actual-vs-predicted plot and a residual plot, and looked at the coefficients with statsmodels.
- Added an **honest check**: a next-day forecast that only uses the weather measured 24 hours earlier, compared with the simple rule "tomorrow at this hour will be as warm as today".

## Main result

With measurements from the same hour, linear and Ridge regression miss the real temperature by only **0.17 °C on average** (R² = 0.9997), far better than the 10.7 °C error of the baseline. But this is not a forecast: dew point, air dryness and soil temperature of the same hour almost contain the answer. A real next-day forecast has an average error of **2.25 °C**, which still beats the "same as yesterday" rule (2.46 °C).

![Mean absolute error of the same-hour model, the persistence rule and the next-day forecast](figures/forecast_comparison.png)

| Model (test period) | R² | RMSE, °C | MAE, °C |
|---|---|---|---|
| Ridge regression, same hour | 0.9997 | 0.21 | 0.17 |
| Linear regression, same hour | 0.9997 | 0.21 | 0.17 |
| Linear regression, next-day forecast | 0.943 | 2.90 | 2.25 |
| Persistence (same hour yesterday) | 0.928 | 3.28 | 2.46 |
| Baseline (training mean) | −0.02 | 12.35 | 10.69 |

*RMSE = root mean squared error (gives more weight to big misses), MAE = mean absolute error.*

## What I learned

A very high R² is a reason to check the inputs, not to celebrate: when predictors are measured at the same moment as the target, the model can look perfect and still be useless for forecasting. I also learned to split time series by time, not at random, and to spot predictors that are sums of other columns (for example, `shortwave_radiation` = `direct_radiation` + `diffuse_radiation`).

## How to run

```bash
pip install -r ../requirements.txt
jupyter notebook almaty_temperature.ipynb
```

The notebook reads `data/almaty_weather_raw.csv`. If the file is missing, it downloads the same data from the Open-Meteo API (about 1 minute).
