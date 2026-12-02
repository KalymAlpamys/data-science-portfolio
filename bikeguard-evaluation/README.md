# BikeGuard: Should a Risk Score Decide Which Bicycles Are Inspected First?

**Tools:** Python, pandas, NumPy, matplotlib  
**Notebook:** [`bikeguard_evaluation.ipynb`](bikeguard_evaluation.ipynb) · **Data:** [`data/`](data/) (four CSV files, synthetic)  
**Course:** practical assignment P4 (individual work); the case and the synthetic data were provided by the course

## Question

A bike-rental company receives a fault-risk score for every bicycle from a vendor's model. Can these scores decide which bicycles get a priority safety inspection? If so, at which threshold, and are they equally reliable in both service districts and in a later period?

## Data

- **Source:** synthetic teaching data with already computed model scores. The model is frozen, so this project evaluates its scores and does not train a model.
- **One row:** one bicycle inspection case: model score (0–1), whether an inspection confirmed a safety fault, the old alarm flag and the service district (Core or Hills).
- **Size:** four files: train (400 rows, only for checking the data), validation (200, to choose the threshold), test (200, opened once for the final result) and shadow (80, a later period for monitoring). About 26% of test cases are real faults.
- **Assumptions:** a missed fault costs 5 loss units and a false alarm 1; at most 90 priority inspections per 200 cases. These numbers are teaching assumptions.

## Method

- **Leakage checks:** record IDs do not overlap between files, and `post_inspection_code` is not used because it is only known after the inspection.
- **Threshold choice on validation only:** tried 0.3, 0.5, 0.7 and 0.9 and took the lowest loss among thresholds that stay within inspection capacity.
- **Final test:** compared the model with two simple rules (the old alarm flag, and "never prioritise") using counts, recall, precision, accuracy and loss.
- **Uncertainty and fairness:** missed-fault rate in each district with a 95% Wilson interval.
- **Calibration and drift:** a reliability plot (does a score of 0.7 mean a 70% chance of a fault?) and the same threshold on the later shadow period.

## Main result

Threshold **0.5** was chosen: 0.3 had a lower loss but needed 130 inspections, above the capacity of 90. On the test set the model found **73% of real faults** with the lowest loss (107), compared with 136 for the alarm flag and 260 for "never prioritise". At the same time "never prioritise" still reached 74% accuracy, which shows why accuracy alone gives the wrong answer here. The model is less reliable in Hills (missed 43% of faults vs 21% in Core, but only 14 faults, so the interval is wide), its scores are too high (scores near 0.5 had faults only 35% of the time), and in a later period (labelled a new rainy period in the data) it found only 44% of faults. Recommendation: a supervised trial only, with inspectors making the final decision and a clear pause rule.

![Loss on the held-out test set for the model and two simple rules](figures/test_comparison.png)

| Test set (200 cases) | Faults found (recall) | Missed faults | False alarms | Inspections | Accuracy | Loss |
|---|---|---|---|---|---|---|
| **Model, threshold 0.5** | **73.1%** | 14 | 37 | 75 | 74.5% | **107** |
| Alarm-flag rule | 57.7% | 22 | 26 | 56 | 76.0% | 136 |
| Always negative | 0% | 52 | 0 | 0 | 74.0% | 260 |

More plots: [threshold selection](figures/threshold_selection.png) · [missed faults by district](figures/district_fnr.png) · [calibration](figures/calibration.png)

## What I learned

Evaluating a model is a separate job from building one: the threshold must be fixed on validation data before the test data is opened, the cost of each type of error and the real capacity matter more than accuracy, and a small subgroup or a later period can behave very differently from the overall test result. No single number certifies that a model is safe or fair.

## How to run

```bash
pip install -r ../requirements.txt
jupyter notebook bikeguard_evaluation.ipynb
```

The four CSV files must be in the `data/` folder.
