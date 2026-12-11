from typing import Tuple

import pandas as pd

from EDA import EDA_summary as EDA

from Question_1 import question1


def test_get_size(file_path: str, expected_shape: Tuple[int, int]) -> None:
    data = pd.read_csv(file_path)
    assert EDA.get_size(data) == expected_shape


def test_contains_NaN(file_path: str, expected_result: bool) -> None:
    data = pd.read_csv(file_path)
    assert EDA.contains_NaN(data) == expected_result


def test_percentage_of_NaN(
    file_path: str,
    expected_percentage: float
) -> None:
    data = pd.read_csv(file_path)
    assert (
        abs(EDA.percentage_of_NaN(data) - expected_percentage) < 1e-2
    )


def test_summarize_numerical(file_path: str, column: str,
                             expected_summary: list
                             ) -> None:
    data = pd.read_csv(file_path)
    assert EDA.summarize_numerical(data, column) == expected_summary


def test_summarize_categorical(file_path: str, column: str,
                               expected_summary: list
                               ) -> None:
    data = pd.read_csv(file_path)
    assert EDA.summarize_categorical(data, column) == expected_summary


def test_cleaned_survey() -> None:
    """Verify that renaming preserves survey responses and fixes Q1 labels."""
    original = pd.read_csv("EDA/responses.csv", low_memory=False)
    cleaned = pd.read_csv("cleaned_survey.csv", low_memory=False)

    assert "survey_language" in cleaned.columns
    headers = {}
    for header in cleaned.columns:
        code = header.split(" - ", 1)[0]
        headers[code] = header

    expected = {
        "Q13a": "Used chatbot: ChatGPT",
        "Q15": "To what extent do you use ChatGPT in general?",
        "Q26b": "improve my general knowledge.",
        "Q26c": "improve my specific knowledge.",
        "Q26e": "increase my study efficiency.",
    }
    for code in expected:
        assert expected[code] in headers[code]
        assert "Strongly disagree" not in headers[code]

    answers = question1.question_columns(cleaned)
    assert answers.equals(original[question1.QUESTIONS])
    cleaned.columns = original.columns
    assert cleaned.equals(original)


def main():
    test_get_size('EDA/test_mixed_data.csv', (10, 5))
    test_get_size('EDA/test_mixed_data_20x5.csv', (20, 5))
    test_contains_NaN('EDA/test_mixed_data.csv', True)
    test_contains_NaN('EDA/test_mixed_data_20x5.csv', False)
    test_percentage_of_NaN('EDA/test_mixed_data.csv', 18.0)
    test_percentage_of_NaN('EDA/test_mixed_data_20x5.csv', 0.0)

    test_summarize_numerical(
        'EDA/test_mixed_data.csv',
        'Age',
        [
            28.38,
            7.17,
            19.0,
            23.5,
            27.5,
            32.0,
            41.0
        ]
    )

    test_summarize_categorical(
        'EDA/test_mixed_data.csv',
        'Major',
        [
            ('Engineering', 2),
            ('Biology', 2),
            ('History', 2),
            ('Business', 1),
            ('Computer Science', 1)
        ]
    )

    test_summarize_numerical(
        'EDA/test_mixed_data_20x5.csv',
        'Weekly_Study_Hours',
        [14.0, 5.68, 5.0, 9.75, 13.5, 18.25, 25.0]
    )

    test_summarize_categorical(
        'EDA/test_mixed_data_20x5.csv',
        'Study_Preference',
        [
            ('Group', 7),
            ('Independent', 7),
            ('Tutoring', 6)
        ]
    )

    test_cleaned_survey()


if __name__ == "__main__":
    main()
