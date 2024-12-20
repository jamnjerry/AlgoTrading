# AlgoTrading
Using Trump's Tweets to trade index funds on the NYSE that are US economy indiators

## Overview

This project analyzes Trump’s tweets for specific geopolitical and policy-related keywords ("trigger words") and calculates relevance scores. These scores are used in conjunction with stock price data to assess the impact of sentiment on defense sector stocks. The workflow employs natural language processing (NLP) and linear regression techniques to uncover potential trading strategies.

---

## Scripts

### **1. Trigger Word Analysis Script**

**File:** `trigger_word_analysis.py`

#### Purpose

- Parses tweets from a CSV file.
- Identifies and scores tweets based on the presence of predefined trigger words.
- Outputs a sorted CSV file with calculated scores and tweet dates.

#### Key Features

- **Input:** A CSV file containing Trump’s tweets (e.g., `tweets_01-08-2021.csv`).
- **Trigger Words Dictionary:** Includes words like `"iran"`, `"china"`, and `"nuclear"` with associated importance scores.
- **Output:** `scored_sorted.csv` containing relevance scores and tweet dates.

#### Example Output

| score | date       |
| ----- | ---------- |
| 12.56 | 2021-01-06 |
| 15.32 | 2021-01-07 |

---

### **2. Sentiment Analysis Script**

**File:** `sentiment_analysis.py`

#### Purpose

- Assigns sentiment labels (positive, negative, or neutral) to tweets.
- Gathers stock data for defense sector companies.
- Calculates profit/loss percentages and linear regression metrics for stock performance based on tweet scores.

#### Key Features

- **Stock Data:** Fetches data from Yahoo Finance for defense sector stocks like Lockheed Martin (LMT) and Raytheon Technologies (RTX).
- **Sentiment Classification:** Uses a pre-trained transformer pipeline to classify sentiment.
- **Output:** CSV files named after individual stocks (e.g., `Lockheed Martin_data.csv`).

---

### **3. Conditional Probability Script**

**File:** `conditional_probability.py`

#### Purpose

- Calculates conditional probabilities for stock movement given tweet sentiment.

#### Key Features

- **Input:** CSV files generated from the sentiment analysis script.
- **Conditional Probabilities:** E.g., `P(+|p)` (probability of positive stock movement given positive sentiment).
- **Output:** Conditional probabilities for each stock saved to CSV files (e.g., `Northrop Grumman_CondProb.csv`).

---

### **4. Linear Regression Analysis Script**

**File:** `linear_regression_analysis.py`

#### Purpose

- Performs linear regression to assess relationships between tweet scores and stock performance.
- Visualizes the regression results with scatter plots and best-fit lines.

#### Key Features

- **Regression Metrics:** Calculates R-squared values to evaluate model fit.
- **Visualization:** Generates scatter plots with regression lines for each sentiment-condition pair (e.g., `P(+|p)`).
- **Output:** Graphical insights into the relationship between tweet sentiment and stock movement.

---

## Workflow

1. **Trigger Word Scoring**:
   - Run `trigger_word_analysis.py` to score tweets and output `scored_sorted.csv`.
2. **Sentiment Analysis & Stock Data Collection**:
   - Execute `sentiment_analysis.py` to generate stock-specific data files.
3. **Conditional Probability Calculation**:
   - Use `conditional_probability.py` to compute probabilities for stock movement based on sentiment.
4. **Linear Regression Analysis**:
   - Visualize relationships between tweet scores and stock performance using `linear_regression_analysis.py`.

---

## Requirements

### Python Libraries

- `numpy`
- `pandas`
- `matplotlib`
- `regex`
- `sklearn`
- `yfinance`
- `transformers`

### Installation

```bash
pip install numpy pandas matplotlib regex scikit-learn yfinance transformers
```

---

## Data

### Input

1. **Trump Tweets:** A CSV file with the following columns:

   - `date`: The timestamp of the tweet.
   - `text`: The content of the tweet.

2. **Stock Data:** Fetched automatically using the `yfinance` library.

### Output

1. **Sorted Scores:** `scored_sorted.csv`
2. **Stock Analysis:** CSV files named after each stock, containing:
   - Sentiment labels.
   - Linear regression coefficients.
   - Profit/Loss percentages.
3. **Conditional Probabilities:** CSV files with probabilities for each stock.
4. **Regression Plots:** Visualizations showing relationships between tweet scores and stock performance.

---

## License

This project is licensed under the MIT License.

---

## Contributing

Feel free to submit issues or pull requests to improve the project.

---

## Acknowledgments

Special thanks to open-source contributors and the developers of the `transformers` and `yfinance` libraries.

---

## Contact

For questions or feedback, please contact devine.j.kalekyezi-1\@ou.edu

