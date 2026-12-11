import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import scipy.stats as stats


DATASET_1 = 'ai_impact_student_performance_dataset.csv'
DATASET_2 = 'ai_student_impact_dataset (1).csv'


def get_data(dataset: int) -> pd.DataFrame:
    if dataset == 1:
        data = pd.read_csv(DATASET_1)
    elif dataset == 2:
        data = pd.read_csv(DATASET_2)
    else:
        raise ValueError(
            "Invalid dataset number. Please choose 1, 2, or 3."
        )
    return data


def correlation_analysis(data: pd.DataFrame, col1: str, col2: str) -> float:
    if col1 not in data.columns or col2 not in data.columns:
        raise ValueError(
            f"One or both columns '{col1}' and '{col2}' do not exist in the dataset."
        )

    pair = data[[col1, col2]].dropna()
    r, p_value = stats.pearsonr(pair[col1], pair[col2])
    t = r * ((len(data) - 2) ** 0.5) / ((1 - r ** 2) ** 0.5)
    p_value = 2 * stats.t.sf(abs(t), df=len(pair) - 2)
    return p_value


def anova_analysis(data: pd.DataFrame, dependent_var: str, independent_var: str) -> float:
    if dependent_var not in data.columns or independent_var not in data.columns:
        raise ValueError(
            f"One or both columns '{dependent_var}' and '{independent_var}' do not exist in the dataset."
        )

    groups = [group[dependent_var].dropna().values for name, group in data.groupby(independent_var)]
    f_statistic, p_value = stats.f_oneway(*groups)
    return p_value


def main():
    data = [get_data(1), get_data(2)]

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

    categorical_columns = [
        'Major_Category',
        'Institutional_Policy',
        'Burnout_Risk_Level',
        'gender'
    ]

    graph_1 = sns.catplot(
        x='Major_Category',
        y='Weekly_GenAI_Hours',
        data=data[1],
        kind='bar',
        hue='Major_Category',
        height=6,
        aspect=1.5
    )
    graph_1.fig.subplots_adjust(top=0.88)
    graph_1.fig.suptitle('AI Usage Time vs Major Category', fontsize=16)
    graph_1.set_xlabels('Major Category')
    graph_1.set_ylabels('AI Usage Time (minutes)')
    graph_1.figure.savefig('Question_2/images/ai_usage_vs_major.png')

    graph_2 = sns.catplot(
        x='social_media_hours',
        y='ai_generated_content_percentage',
        data=data[0],
        height=6,
        aspect=1.5,
        kind='box'
    )
    graph_2.fig.subplots_adjust(top=0.88)
    graph_2.fig.suptitle(
    'AI-Generated Content vs Social Media Hours',
    fontsize=16
    )
    graph_2.set_xlabels('Social Media Hours')
    graph_2.set_ylabels('AI Generated Content Percentage')
    graph_2.set_xticklabels(rotation=90)
    graph_2.figure.savefig('Question_2/images/ai_usage_vs_social_media.png')

    graph_3 = sns.catplot(
            x='Burnout_Risk_Level',
            y='Weekly_GenAI_Hours',
            data=data[1],
            kind='bar',
            hue='Burnout_Risk_Level',
            height=6,
            aspect=1.5,
            order = ['Low', 'Medium', 'High']
        )
    graph_3.fig.subplots_adjust(top=0.88)
    graph_3.fig.suptitle('AI Usage Time vs Burnout Risk Level', fontsize=16)
    graph_3.set_xlabels('Burnout Risk Level')
    graph_3.set_ylabels('AI Usage Time (minutes)')
    graph_3.figure.savefig('Question_2/images/ai_usage_vs_burnout.png')

    sns.set_theme(style='whitegrid', context='talk')

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.regplot(
        x = 'Weekly_GenAI_Hours',
        y='Traditional_Study_Hours',
        data=data[1],
        x_jitter=0.2,
        scatter_kws={'alpha': 0.3, 's': 25},
        line_kws={'color': 'crimson', 'linewidth': 2},
        ax=ax
    )
    ax.set_title('Traditional Study Hours vs. Weekly GenAI Use', fontsize=16, pad=12)
    ax.set_xlabel('Weekly GenAI Hours')
    ax.set_ylabel('Traditional Study Hours')
    sns.despine()
    fig.tight_layout()
    fig.savefig('Question_2/images/ai_usage_vs_traditional_study.png', dpi=300, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.regplot(
        x = 'Weekly_GenAI_Hours',
        y='Anxiety_Level_During_Exams',
        data=data[1],
        x_jitter=0.2,
        scatter_kws={'alpha': 0.3, 's': 25},
        line_kws={'color': 'crimson', 'linewidth': 2},
        ax=ax
    )
    ax.set_title('Anxiety Level During Exams vs. Weekly GenAI Use', fontsize=16, pad=12)
    ax.set_xlabel('Weekly GenAI Hours')
    ax.set_ylabel('Anxiety Level During Exams')
    sns.despine()
    fig.tight_layout()
    fig.savefig('Question_2/images/ai_usage_vs_anxiety.png', dpi=300, bbox_inches='tight')
    plt.close(fig)

    for i in numerical_columns[:5]:
        print(f"Correlation p-value between {i} and ai_usage_time_minutes:")
        print(str(correlation_analysis(data[0], i, 'ai_usage_time_minutes')))
    for i in numerical_columns[6:8]:
        print(f"Correlation p-value between {i} and Weekly_GenAI_Hours:")
        print(str(correlation_analysis(data[1], i, 'Weekly_GenAI_Hours')))
    for i in categorical_columns[:3]:
        print(f"ANOVA between {i} and Weekly_GenAI_Hours:")
        print(str(anova_analysis(data[1], 'Weekly_GenAI_Hours', i)))
    print(f"ANOVA between gender and ai_usage_time_minutes:")
    print(str(anova_analysis(data[0], 'ai_usage_time_minutes', 'gender')))

    


if __name__ == "__main__":
    main()