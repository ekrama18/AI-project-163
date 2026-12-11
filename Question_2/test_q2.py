import Question2
import pandas as pd


def test_correlation_analysis(file_path: str, col1: str, col2: str,
                              expected_correlation: float
                              ):    
    data = pd.read_csv(file_path)
    assert Question2.correlation_analysis(data, col1, col2) == expected_correlation


def test_anova_analysis(file_path: str, dependent_var: str, independent_var: str,
                        expected_p_value: float):
    data = pd.read_csv(file_path)
    assert Question2.anova_analysis(data, dependent_var, independent_var) == expected_p_value


def main():
    pass