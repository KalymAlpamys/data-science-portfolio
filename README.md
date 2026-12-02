# Kalym Alpamys — Data Science Portfolio

**Aspiring Data Scientist · University student at SDU University, Kazakhstan**

## About me

I am a university student interested in data analysis, regression modelling and machine learning. I like taking a real dataset from raw files to a clear answer: cleaning the data, choosing a model that fits the question and checking honestly whether the result can be trusted. In this portfolio I show projects where I predict weather and income with regression models and collect my own data with web scraping in Python, and where I check whether a model's scores are safe and fair enough to support a real decision.

## Skills

- **Programming:** Python, Jupyter Notebook
- **Data collection:** web scraping (requests, BeautifulSoup), working with APIs (Open-Meteo, OpenML)
- **Data analysis:** pandas, NumPy, SciPy, data cleaning, hypothesis testing
- **Statistics and modelling:** linear regression, Ridge regression, logistic regression, Random Forest, regularization, odds ratios, cross-validation (statsmodels, scikit-learn)
- **Model evaluation:** R², RMSE, MAE, accuracy, confusion matrix, precision and recall, ROC AUC, cost-based threshold selection, calibration, subgroup analysis with confidence intervals
- **Data visualization:** Matplotlib, Seaborn

## Projects

| # | Project | One-line summary | Methods |
|---|---|---|---|
| 1 | [Predicting Hourly Air Temperature in Almaty](almaty-temperature/) | Estimates the hourly temperature in Almaty from 8 years of weather data and shows why a "perfect" model is not a real forecast. | Linear and Ridge regression, time-based split |
| 2 | [Who Earns More Than $50,000?](census-income/) | Predicts whether a person earns more than $50,000 a year from 1994 US Census data (85.4% accuracy). | Logistic regression, odds ratios, regularization |
| 3 | [What Makes an Anime Highly Rated?](anime-ratings/) | Team project: scraped 5,825 anime titles from World-Art.ru and tested which features go with a high rating. | Web scraping, hypothesis tests, Random Forest |
| 4 | [BikeGuard: Should a Risk Score Decide Which Bicycles Are Inspected First?](bikeguard-evaluation/) | Evaluates a frozen fault-risk model for bicycle safety inspections: threshold choice under capacity, district gaps, calibration and drift. | Threshold selection, Wilson intervals, calibration |

Each project folder contains a short description (question, data, method, main result, what I learned), a notebook that runs from top to bottom and the data.

## Education and coursework

- **SDU University**, Kazakhstan — university student
- Relevant courses: SDS 307 Modern Regression Analysis (linear, Ridge and logistic regression, model evaluation); SDS 106 Algorithms and Programming 2 (Python, web scraping, data analysis)

## Contact

- **Email:** [240183016@sdu.edu.kz](mailto:240183016@sdu.edu.kz)
- **GitHub:** [KalymAlpamys](https://github.com/KalymAlpamys)

## How to run the projects

```bash
git clone https://github.com/KalymAlpamys/data-science-portfolio.git
cd data-science-portfolio
pip install -r requirements.txt
jupyter notebook
```
