"""Check the cleaned survey and the Q1 group calculations."""

import pandas as pd

from question1 import QUESTIONS, question_columns, rating_summary


def test_rating_summary():
    """Check means, group sizes, and exclusion of incomplete responses."""
    answers = pd.DataFrame(
        [[1, 2, 3, 4], [1, 4, 5, 2], [5, 5, 4, 5], [5, 1, None, 1]],
        columns=QUESTIONS,
    )
    sizes, means = rating_summary(answers)
    assert sizes.loc[1] == 2
    assert sizes.loc[5] == 1
    assert sizes.loc[3] == 0
    assert means.loc[1].tolist() == [3.0, 4.0, 3.0]
    assert means.loc[5].tolist() == [5.0, 4.0, 5.0]


if __name__ == "__main__":
    test_rating_summary()
    print("Part 2 checks passed.")
