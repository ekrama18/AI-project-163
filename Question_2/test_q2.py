import Question2
import pandas as pd


def test_correlation_analysis(file_path: str, col1: str, col2: str,
                              expected_correlation: float
                              ) -> None:
    data = pd.read_csv(file_path)
    assert (Question2.correlation_analysis(data, col1, col2)
            - expected_correlation < 2e-10)


def test_anova_analysis(file_path: str, dependent_var: str,
                        ind_var: str, expected_p_value: float) -> None:
    data = pd.read_csv(file_path)
    assert (Question2.anova_analysis(data, dependent_var, ind_var)
            - expected_p_value < 2e-10)


def main():
    test_correlation_analysis("EDA/test_mixed_data.csv", "Study_Hours",
                              "AI_Usage_Minutes", 0.0097994085)
    test_correlation_analysis("EDA/test_mixed_data_20x5.csv", "Age",
                              "Weekly_Study_Hours", 0.5734325864)
    test_anova_analysis("EDA/test_mixed_data.csv", "AI_Usage_Minutes",
                        "Major", 0.2013021268)
    test_anova_analysis("EDA/test_mixed_data_20x5.csv", "Weekly_Study_Hours",
                        "Major", 0.0002552033)


if __name__ == "__main__":
    main()
