# AI and Its Effect on Students

CSE 163 final project by Erik Kramarevskiy, Daniel Polonsky, and Jin Dai.

## Setup

Use Python 3.13 or newer. Download or clone the repository and open a terminal in the folder containing this README. All datasets and test files are included.

```sh
python -m pip install pandas matplotlib seaborn scipy pypdf flake8
```

## Run the project

Run these commands in order from the repository root. If Question 3 opens a chart window, close it to continue.

```sh
python EDA/clean_survey.py
python EDA/EDA_summary.py
python Question_1/question1.py
python Question_2/Question2.py
cd "Question 3"
python question3_code.py
python analyze_question3_data.py
cd ..
```

Results print in the terminal. The charts are saved in `Question_1/images/`, `Question_2/images/`, and `Question 3/grade_visualizations/`. The first command regenerates `cleaned_survey.csv`.

For the Question 2 correlation coefficients, open `python` from the repository root and enter these lines.

```python
from Question_2.Question2 import get_data
print(get_data(1).corr(numeric_only=True)["ai_usage_time_minutes"])
print(get_data(2).corr(numeric_only=True)["Weekly_GenAI_Hours"])
exit()
```

## Run the tests

Start from the repository root.

```sh
python -m EDA.test_EDA
python Question_1/test_question1.py
python Question_2/test_q2.py
cd "Question 3"
python test_question3_code.py
python test_analyze_question_3_data.py
cd ..
python -m flake8 EDA Question_1 Question_2 "Question 3"
```

## Python files

- `EDA/clean_survey.py` matches the questionnaire labels to the survey columns.
- `EDA/EDA_summary.py` prints dataset sizes, missing values, and summary statistics.
- `EDA/test_EDA.py` tests the summaries and checks that cleaning preserved the original responses.
- `Question_1/question1.py` compares perceived study benefits across ChatGPT use groups and creates both Q1 charts.
- `Question_1/test_question1.py` checks group sizes, averages, and how incomplete responses are handled.
- `Question_2/Question2.py` tests which factors are associated with AI use and creates the Q2 charts.
- `Question_2/test_q2.py` checks the correlation and ANOVA calculations.
- `Question 3/question3_code.py` combines the datasets and plots grade improvement.
- `Question 3/analyze_question3_data.py` prints summaries of the Question 3 datasets.
- `Question 3/test_question3_code.py` checks the combined data, group calculations, and charts.
- `Question 3/test_analyze_question_3_data.py` checks the Question 3 summary functions.
