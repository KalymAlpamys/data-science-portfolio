# What Makes an Anime Highly Rated? Web Scraping and Analysis of World-Art.ru

**Tools:** Python, requests, BeautifulSoup, pandas, SciPy, scikit-learn, matplotlib, seaborn  
**Notebook:** [`anime_ratings.ipynb`](anime_ratings.ipynb) · **Scraper:** [`scraper.py`](scraper.py) · **Data:** [`data/world_art_anime_raw.csv`](data/world_art_anime_raw.csv) (raw), [`data/world_art_anime_clean.csv`](data/world_art_anime_clean.csv) (cleaned)  
**Course:** SDS 106 Algorithms and Programming 2, **team project** with Daryn Zhamali, Assanali Toktassynov and Dinmukhammed Sherniyazov

## Question

Which characteristics of an anime (number of episodes, episode length, genre, source material) go together with a high audience rating? And can a model pick out top-rated titles from these characteristics alone?

## Data

- **Source:** collected by our team with a web scraper from the Russian-language database [World-Art.ru](http://www.world-art.ru/animation/list.php) (anime list, 25 titles per page, pages in windows-1251 encoding).
- **One row:** one anime title (TV series, film or short).
- **Size:** 5,825 rows and 10 columns in the raw data: title, average audience rating (1–10), number of episodes, episode length in minutes, genres, release date, source material, cast, description and link. After cleaning, 5,629 titles remain.
- **Cleaning:** removed titles without a rating or release date; filled a few missing lengths and genres with the most common value and missing source material with "Unknown"; translated genres and source types into English; added new features such as format (movie or series), release year and decade.

## Method

- **Exploratory analysis:** distributions, releases per year, most common genres and correlations.
- **Hypothesis tests:** Pearson correlation for "more episodes → higher rating" and "longer episodes → higher rating"; comparison of average ratings and one-way ANOVA for "source material affects the rating".
- **Model:** a **Random Forest classifier** that predicts whether a title is a top title (rating above 8.5) from genres, source material, number of episodes and length. Random Forest handles many 0/1 columns and non-linear patterns without extra preparation. Because only 5% of titles are top titles, it is judged by **ROC AUC** rather than accuracy, on a separate test set.
- **Recommendation list:** every title gets a "looks like a top title" score from a model that did not see it during training (5-fold cross-validation).

## Main result

The number of episodes and their length are practically unrelated to the rating (correlations 0.01 and 0.05). The source material does matter: adaptations of light novels (7.63) and manga (7.50) are rated higher on average than original stories (7.31) and video games (7.34), and the ANOVA shows the difference is not random. The Random Forest ranks titles clearly better than chance (ROC AUC 0.76): among the 50 test titles it scores highest, 20% are real top titles, four times the 5% base rate.

![Average rating by source material](figures/rating_by_source.png)

More plots: [rating distribution](figures/rating_distribution.png) · [releases by year](figures/releases_by_year.png) · [top genres](figures/top_genres.png) · [feature importance](figures/feature_importance.png)

## What I learned

Real web data is messy: encoding, missing fields and Russian text all had to be handled before any analysis. I also learned that with an unbalanced target accuracy is misleading, and that a model must be scored on titles it has not seen: our first version ranked the same titles it was trained on, which made the recommendation list look better than it really was.

## How to run

```bash
pip install -r ../requirements.txt
jupyter notebook anime_ratings.ipynb
```

The notebook starts from `data/world_art_anime_raw.csv`. To collect the data again, run `python scraper.py` (about 8 minutes; the site must be reachable).
