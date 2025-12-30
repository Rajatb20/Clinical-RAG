"""
RAG chain implementations for ICD10 Classification.

Contains the core LangChain pipeline for diagnosis and feedback processing.
"""

import logging
from operator import itemgetter
from typing import Any, Dict, Tuple

from langchain.chains import LLMChain
from langchain.prompts import ChatPromptTemplate, PromptTemplate
from langchain.schema import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from src.config import get_llm, get_retriever
from src.prompts import FEEDBACK_ANALYSIS_TEMPLATE, ICD10_CLASSIFICATION_TEMPLATE

logger = logging.getLogger(__name__)


class ICD10Chain:
    """RAG chain for ICD10 code classification."""

    def __init__(self):
        """Initialize the ICD10 classification chain."""
        self.llm = get_llm()
        self.retriever = get_retriever()
        self._chain = self._build_chain()

    def _build_chain(self):
        """Build the LangChain RAG pipeline."""
        prompt = ChatPromptTemplate.from_template(ICD10_CLASSIFICATION_TEMPLATE)

        chain = (
            {
                "context": itemgetter("question") | self.retriever,
                "question": itemgetter("question"),
            }
            | RunnablePassthrough.assign(context=itemgetter("context"))
            | {
                "response": prompt | self.llm | StrOutputParser(),
                "context": itemgetter("context"),
            }
        )
        return chain

    def invoke(self, patient_data: str) -> Dict[str, Any]:
        """
        Run the ICD10 classification chain.

        Args:
            patient_data: Patient medical information text.

        Returns:
            Dictionary with 'response' (classification result) and 'context' (retrieved documents).
        """
        logger.info("Invoking ICD10 classification chain")
        result = self._chain.invoke(
            {"question": patient_data},
            config={"tags": ["ICD-single-chain"]},
        )
        logger.info("Classification complete")
        return result

    def get_chain(self):
        """Get the underlying LangChain runnable for evaluation."""
        return self._chain


class FeedbackProcessor:
    """Processes user feedback to determine if regeneration is needed."""

    def __init__(self):
        """Initialize the feedback processor."""
        self.llm = get_llm()
        self._prompt = PromptTemplate.from_template(FEEDBACK_ANALYSIS_TEMPLATE)
        self._chain = LLMChain(llm=self.llm, prompt=self._prompt)

    def analyze(self, feedback: str) -> str:
        """
        Analyze user feedback.

        Args:
            feedback: User's feedback text.

        Returns:
            'Agree' or 'Disagree' based on analysis.
        """
        logger.info("Analyzing user feedback")
        result = self._chain.run(feedback=feedback)
        return result.strip()

    def should_regenerate(self, feedback: str) -> bool:
        """
        Check if the response should be regenerated based on feedback.

        Args:
            feedback: User's feedback text.

        Returns:
            True if regeneration is needed, False otherwise.
        """
        return self.analyze(feedback) == "Disagree"
