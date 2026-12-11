from typing import Tuple

import matplotlib.pyplot as plt
import pandas as pd


DATASET_1 = 'ai_impact_student_performance_dataset.csv'
DATASET_2 = 'ai_student_impact_dataset (1).csv'
DATASET_3 = 'cleaned_survey.csv'


def get_data(dataset: int) -> pd.DataFrame:
    if dataset == 1:
        data = pd.read_csv(DATASET_1)
    elif dataset == 2:
        data = pd.read_csv(DATASET_2)
    elif dataset == 3:
        data = pd.read_csv(DATASET_3)
    else:
        raise ValueError(
            "Invalid dataset number. Please choose 1, 2, or 3."
        )
    return data


def get_size(data: pd.DataFrame) -> Tuple[int, int]:
    return data.shape


def contains_NaN(data: pd.DataFrame) -> bool:
    return data.isnull().values.any()


def percentage_of_NaN(data: pd.DataFrame) -> float:
    total_cells = data.size
    total_missing = data.isnull().sum().sum()
    return (total_missing / total_cells) * 100


def summarize_numerical(data: pd.DataFrame, column: str) -> list:
    if column not in data.columns:
        raise ValueError(
            f"Column '{column}' does not exist in the dataset."
        )

    mean = float(round(data[column].mean(), 2))
    median = float(round(data[column].median(), 2))
    std_dev = float(round(data[column].std(), 2))
    first_quartile = float(round(data[column].quantile(0.25), 2))
    third_quartile = float(round(data[column].quantile(0.75), 2))
    min_value = float(round(data[column].min(), 2))
    max_value = float(round(data[column].max(), 2))

    return [
        mean,
        std_dev,
        min_value,
        first_quartile,
        median,
        third_quartile,
        max_value
    ]


def summarize_categorical(data: pd.DataFrame, column: str) -> list:
    values = []

    if column not in data.columns:
        raise ValueError(
            f"Column '{column}' does not exist in the dataset."
        )

    for value in data[column].dropna().unique():
        count = data[data[column] == value].shape[0]
        values.append((str(value), count))

    return values


def main():
    for dataset_number in [1, 2, 3]:
        data = get_data(dataset_number)
        size = get_size(data)
        has_nan = contains_NaN(data)

        print(f"Dataset {dataset_number}:")
        print(f"Size: {size}")
        print(f"Contains NaN values: {has_nan}")
        print(
            f"Percentage of NaN values: "
            f"{percentage_of_NaN(data):.2f}%"
        )
        print("-" * 30)

    data = [get_data(1), get_data(2), get_data(3)]

    # Insert any list of numerical variables in the array below
    # (Question 2 variables used as an example).
    numerical_columns = [
        'attendance_percentage',
        'study_consistency_index',
        'sleep_hours',
        'social_media_hours',
        'class_participation_score',
        'ai_usage_time_minutes',
        'Traditional_Study_Hours',
        'Anxiety_Level_During_Exams',
        'Weekly_GenAI_Hours'
    ]

    # Insert any list of categorical variables in the array below
    # (Question 2 variables used as an example).
    categorical_columns = [
        'Major_Category',
        'Institutional_Policy',
        'Burnout_Risk_Level',
        'gender'
    ]

    for i in numerical_columns:
        for j in data:
            if i in j.columns:
                print(f"Summary statistics for " + i + ":")
                print(str(summarize_numerical(j, i)))

    for i in categorical_columns:
        for j in data:
            if i in j.columns:
                print(f"Summary statistics for " + i + ":")
                print(str(summarize_categorical(j, i)))


if __name__ == "__main__":
    main()