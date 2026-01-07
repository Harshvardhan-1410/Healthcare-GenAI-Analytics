import streamlit as st
from src.pipeline import run_data_pipeline
from src.analytics import generate_analytics
from src.genai_insights import generate_ai_summary
from src.logger import get_logger

logger = get_logger(__name__)

st.set_page_config(
    page_title="Healthcare GenAI Analytics Platform",
    layout="wide"
)

st.title("User-Driven Healthcare Data Analytics Platform")
st.write("Upload an anonymized healthcare dataset (CSV) to generate insights.")

uploaded_file = st.file_uploader(
    "Upload Healthcare Dataset",
    type=["csv"]
)

# Initialize state variables
processed_df = None
insights = None
figures = None

# ---------------- DATA PIPELINE ----------------
if uploaded_file is not None:
    try:
        logger.info("User uploaded a dataset")

        temp_path = "data/raw/uploaded_healthcare_data.csv"
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("Dataset uploaded successfully")
        logger.info("Dataset saved to raw data directory")

        with st.spinner("Running data pipeline..."):
            logger.info("Pipeline triggered from Streamlit UI")
            processed_df = run_data_pipeline(temp_path)

        st.success("Data pipeline executed successfully")

        st.subheader("Processed Dataset Preview")
        st.dataframe(processed_df.head())

    except ValueError as ve:
        logger.warning(f"Validation error: {ve}")
        st.warning(str(ve))

    except Exception as e:
        logger.exception("Unexpected error during Streamlit execution")
        st.error("An unexpected error occurred. Please check logs.")

# ---------------- ANALYTICS ----------------
if processed_df is not None:

    st.subheader("Healthcare Data Analytics")

    with st.spinner("Generating analytics..."):
        logger.info("Starting analytics generation")
        insights, figures = generate_analytics(processed_df)

    for fig in figures:
        st.pyplot(fig)

    st.subheader("Key Analytical Insights")
    for insight in insights:
        st.markdown(f"- {insight}")

# ---------------- GENERATIVE AI ----------------
if insights is not None:

    st.subheader("AI-Generated Clinical Insight Summary")

    with st.spinner("Generating AI-based explanation..."):
        logger.info("Generating AI-based insight summary")
        ai_summary = generate_ai_summary(insights)

    st.text(ai_summary)
