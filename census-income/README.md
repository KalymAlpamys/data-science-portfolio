# Who Earns More Than $50,000? Logistic Regression on US Census Data

**Tools:** Python, pandas, scikit-learn, matplotlib  
**Notebook:** [`census_income.ipynb`](census_income.ipynb) · **Data:** [`data/adult_census_income.csv`](data/adult_census_income.csv)  
**Course:** SDS 307 Modern Regression Analysis, Homework 2 (individual work)

## Question

Which personal characteristics, such as age, education, job and family status, go with a yearly income above $50,000? And how well can a logistic regression model predict whether a person earns that much?

## Data

- **Source:** the "Adult" (Census Income) dataset from the 1994 US Census, [OpenML ID 1590](https://www.openml.org/d/1590) (originally from the UCI Machine Learning Repository).
- **One row:** one adult person.
- **Size:** 48,842 rows and 15 columns: 6 numeric features (age, years of education, hours worked per week, capital gain, capital loss, census weight), 8 categorical features (work class, education, marital status, occupation, relationship, race, sex, native country) and the income class.
- **Target:** 1 = earns more than $50,000 a year (23.9% of people), 0 = earns $50,000 or less (76.1%).

## Method

- **Cleaning:** removed 52 duplicate rows; filled missing work class, occupation and country with an "Unknown" category instead of deleting 6% of the people; dropped `education` because it repeats `education-num`; turned categories into 0/1 dummy columns (85 feature columns in total).
- **Split and scaling:** 70% training / 30% test, keeping the same share of high earners in both; numeric features standardised using the training part only.
- **Models:** **logistic regression**, because the target is yes/no and the model gives probabilities and odds ratios that are easy to explain.
  1. A simple model with only age and years of education.
  2. A full model with all 85 columns.
  3. The full model with three regularization strengths (C = 0.01, 1, 100).
- **Extra:** how recall and precision change when the decision threshold moves away from 0.5.

## Main result

The full model is right for **85.4%** of people in the test set, compared with 76.1% for a lazy model that always says "low income". Education has the strongest effect in the simple model: about 2.6 more years of education multiply the odds of a high income by 2.5, while about 14 more years of age multiply them by 1.8. The main weakness is that the model finds only 61% of real high earners; lowering the threshold to 0.4 raises this to 70% while accuracy drops only to 84.9%.

![Confusion matrix of the full model on the test set](figures/confusion_matrix.png)

| C (inverse penalty strength) | Test accuracy | Coefficient size (L2 norm) |
|---|---|---|
| 0.01 (strong penalty) | 0.8501 | 2.98 |
| **1 (chosen)** | **0.8543** | **5.91** |
| 100 (weak penalty) | 0.8545 | 6.94 |

More plots: [effect of the decision threshold](figures/threshold_tradeoff.png).

## What I learned

Accuracy alone can hide a weak model when classes are unbalanced, so I compare it with the "always the majority class" baseline and look at the confusion matrix, recall and precision. I also learned to read logistic regression coefficients as odds ratios and to fit the scaler on the training data only, so the test data stays unseen.

## How to run

```bash
pip install -r ../requirements.txt
jupyter notebook census_income.ipynb
```

The notebook reads `data/adult_census_income.csv`. If the file is missing, it downloads the same data from OpenML.
