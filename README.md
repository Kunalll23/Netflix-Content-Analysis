# Netflix-Content-Analysis
Netflix Content &amp; Trend Analysis using Python, SQL and Data Visualization

# Netflix Content & Trend Analysis

## Project Overview

This project analyzes Netflix movies and TV shows to identify content trends, distribution patterns, and useful business insights.

The analysis uses Python, SQL, Pandas, NumPy, Matplotlib, and SQLite.

## Objectives

- Analyze the distribution of Movies and TV Shows.
- Identify the top countries producing Netflix content.
- Find the most common content genres.
- Analyze content release years and ratings.
- Study movie durations and TV show seasons.
- Examine Netflix content addition trends.
- Generate business insights through data analysis and visualization.

## Technologies Used

- Python
- SQLite
- SQL
- Pandas
- NumPy
- Matplotlib
- VS Code

## Project Structure

```text
Netflix-Content-Analysis/
├── Data/
│   ├── Raw/
│   └── Processed/
├── Database/
├── Output/
│   └── Charts/
├── Src/
│   ├── database_setup.py
│   ├── data_inspection.py
│   ├── data_preprocessing.py
│   ├── eda_analysis.py
│   ├── visualization.py
│   └── business_insights.py
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Dataset

Dataset: Netflix Movies and TV Shows

Source: [Kaggle - Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows)

- Original records: 8,807
- Original columns: 12
- Content types: Movies and TV Shows

The dataset is a historical snapshot and does not represent the current Netflix catalogue.

## Project Workflow

1. Database Setup
2. Data Inspection
3. Data Cleaning and Preprocessing
4. Exploratory Data Analysis (EDA)
5. Data Visualization
6. Business Insights and Reporting

## How to Run

1. Clone this repository.
2. Download the dataset from Kaggle.
3. Place `netflix_titles.csv` inside `Data/Raw/`.
4. Install the required libraries:

```bash
pip install -r requirements.txt
```

5. Run the Python files in this order:

```bash
python Src/database_setup.py
python Src/data_inspection.py
python Src/data_preprocessing.py
python Src/eda_analysis.py
python Src/visualization.py
python Src/business_insights.py
```

## Output

The project generates:

- Cleaned Netflix dataset.
- Exploratory analysis results.
- Data visualization charts.
- Business insights report.

## Author

Kunall23

## License

This project is licensed under the MIT License.
