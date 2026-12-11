# AI and Its Effect on Students

CSE 163 final project by Erik Kramarevskiy, Daniel Polonsky, and Jin Dai.

## Setup

Clone [the repository](https://github.com/ekrama18/AI-project-163) and open a terminal in its root folder. Use Python 3.13 or newer. All data and test files are included.

```sh
python -m pip install pandas matplotlib seaborn scipy pypdf flake8
```

## Run the project

From the repository root, run these commands in order. Close the Question 3 plot window to continue if it opens.

```sh
python EDA/clean_survey.py
python EDA/EDA_summary.py
python question1.py
python Question_2/Question2.py
cd "Question 3"
python question3_code.py
python analyze_question3_data.py
cd ..
```

Results print in the terminal. Charts are saved in the root folder, `Question_2/images/`, and `Question 3/grade_visualizations/`.

For the Question 2 correlation coefficients, open `python` from the root and enter these commands.

```python
from Question_2.Question2 import get_data
print(get_data(1).corr(numeric_only=True)['ai_usage_time_minutes'])
print(get_data(2).corr(numeric_only=True)['Weekly_GenAI_Hours'])
exit()
```

## Run the tests

Run these from the repository root.

```sh
python test_part2.py
python Question_2/test_q2.py
cd "Question 3"
python test_question3_code.py
python test_analyze_question_3_data.py
cd ..
python -m flake8 question1.py test_part2.py EDA Question_2 "Question 3"
```

To run `python -m EDA.test_EDA` from the root, first fix three lines in `EDA/test_EDA.py`. Import `Tuple` from `typing`, use `from EDA import EDA_summary as EDA`, and read `EDA/responses.csv`.

## Python files

- `EDA/clean_survey.py` adds the questionnaire labels to the survey CSV.
- `EDA/EDA_summary.py` prints dataset summaries and missing-value percentages.
- `EDA/test_EDA.py` tests the summary and survey-cleaning results.
- `question1.py` compares perceived study benefits across ChatGPT use groups.
- `test_part2.py` tests the Question 1 group calculations.
- `Question_2/Question2.py` analyzes factors associated with AI use.
- `Question_2/test_q2.py` tests the Question 2 statistics.
- `Question 3/question3_code.py` combines the datasets and plots grade improvement.
- `Question 3/analyze_question3_data.py` summarizes the Question 3 datasets.
- `Question 3/test_question3_code.py` tests the combined data and plots.
- `Question 3/test_analyze_question_3_data.py` tests the Question 3 summaries.
