import pandas as pd
import matplotlib.pyplot as plt


def generate_analytics(df: pd.DataFrame):
    """
    Perform healthcare data analytics and generate insights + charts.

    Returns:
        insights (list): Textual insights
        figures (list): Matplotlib figures
    """
    insights = []
    figures = []

    # -------------------------------
    # 1. Age Distribution
    # -------------------------------
    fig1, ax1 = plt.subplots()
    df["age"].hist(bins=10, ax=ax1)
    ax1.set_title("Age Distribution of Patients")
    ax1.set_xlabel("Age")
    ax1.set_ylabel("Number of Patients")
    figures.append(fig1)

    avg_age = round(df["age"].mean(), 2)
    insights.append(f"Average patient age is {avg_age} years.")

    # -------------------------------
    # 2. Gender Distribution
    # -------------------------------
    fig2, ax2 = plt.subplots()
    df["gender"].value_counts().plot(kind="bar", ax=ax2)
    ax2.set_title("Gender Distribution")
    ax2.set_xlabel("Gender")
    ax2.set_ylabel("Count")
    figures.append(fig2)

    most_common_gender = df["gender"].value_counts().idxmax()
    insights.append(f"The most common gender in the dataset is {most_common_gender}.")

    # -------------------------------
    # 3. Diagnosis / Medication Frequency
    # -------------------------------
    fig3, ax3 = plt.subplots()
    top_diag = df["diagnosis"].value_counts().head(5)
    top_diag.plot(kind="bar", ax=ax3)
    ax3.set_title("Top Conditions / Medications")
    ax3.set_xlabel("Condition / Medication")
    ax3.set_ylabel("Count")
    figures.append(fig3)

    most_common_diag = top_diag.idxmax()
    insights.append(
        f"The most frequently observed condition or medication is {most_common_diag}."
    )

    # -------------------------------
    # 4. Age Group Analysis
    # -------------------------------
    bins = [0, 18, 35, 50, 65, 120]
    labels = ["0-18", "19-35", "36-50", "51-65", "65+"]

    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels)

    fig4, ax4 = plt.subplots()
    df["age_group"].value_counts().sort_index().plot(kind="bar", ax=ax4)
    ax4.set_title("Patient Age Groups")
    ax4.set_xlabel("Age Group")
    ax4.set_ylabel("Count")
    figures.append(fig4)

    dominant_age_group = df["age_group"].value_counts().idxmax()
    insights.append(
        f"The largest patient group falls in the {dominant_age_group} age range."
    )

    return insights, figures
