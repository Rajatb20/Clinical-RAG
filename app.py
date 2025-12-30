"""
ICD10 Classification Streamlit Application.

A web application for automated ICD-10 code classification using Azure OpenAI and LangChain.
"""

import streamlit as st

from src.chains import FeedbackProcessor, ICD10Chain
from src.evaluation import RAGEvaluator

# Page configuration
st.set_page_config(
    page_title="ICD10 Classification",
    page_icon="🏥",
    layout="wide",
)


def init_session_state():
    """Initialize Streamlit session state variables."""
    if "chain" not in st.session_state:
        st.session_state.chain = ICD10Chain()
    if "feedback_processor" not in st.session_state:
        st.session_state.feedback_processor = FeedbackProcessor()
    if "patient_data" not in st.session_state:
        st.session_state.patient_data = ""
    if "result" not in st.session_state:
        st.session_state.result = None


def render_sidebar():
    """Render the sidebar with instructions."""
    st.sidebar.header("Instructions")
    st.sidebar.info(
        """
        This application provides ICD-10 code classification using AI.
        
        **How to use:**
        1. Enter patient information in the text area
        2. Click "Generate ICD10 Codes"
        3. Review the diagnosis and codes
        4. Provide feedback if needed
        """
    )


def render_classification_section():
    """Render the main classification input and output section."""
    st.header("Patient Information")

    patient_data = st.text_area(
        "Enter patient's medical information:",
        height=200,
        placeholder="Enter symptoms, medical history, diagnoses...",
        key="patient_input",
    )

    if st.button("Generate ICD10 Codes", type="primary"):
        if not patient_data.strip():
            st.warning("Please enter patient information.")
            return

        with st.spinner("Analyzing patient data..."):
            result = st.session_state.chain.invoke(patient_data)
            st.session_state.result = result["response"]
            st.session_state.patient_data = patient_data

    if st.session_state.result:
        st.subheader("Classification Result")
        st.markdown(st.session_state.result)


def render_feedback_section():
    """Render the feedback input section."""
    if not st.session_state.result:
        return

    st.divider()
    st.header("Feedback")

    feedback = st.text_area(
        "Any feedback about the generated information?",
        height=100,
        key="feedback_input",
    )

    if st.button("Submit Feedback"):
        if not feedback.strip():
            st.warning("Please enter your feedback.")
            return

        with st.spinner("Processing feedback..."):
            if st.session_state.feedback_processor.should_regenerate(feedback):
                result = st.session_state.chain.invoke(st.session_state.patient_data)
                st.session_state.result = result["response"]
                st.success("Response regenerated based on your feedback.")
                st.rerun()
            else:
                st.success("Thank you for confirming the classification is satisfactory.")


def render_evaluation_section():
    """Render the RAG evaluation section."""
    st.divider()
    st.header("RAG Evaluation")
    st.write("Evaluate the RAG chain on predefined test cases using RAGAS metrics.")

    if st.button("Run Evaluation"):
        with st.spinner("Running evaluation (this may take a few minutes)..."):
            evaluator = RAGEvaluator(st.session_state.chain)
            results = evaluator.run_evaluation()

            st.subheader("Evaluation Results")
            for metric, value in results.items():
                st.metric(label=metric.replace("_", " ").title(), value=f"{value:.3f}")


def main():
    """Main application entry point."""
    st.title("🏥 ICD10 Classification")

    init_session_state()
    render_sidebar()
    render_classification_section()
    render_feedback_section()
    render_evaluation_section()


if __name__ == "__main__":
    main()
