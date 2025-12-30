"""
RAGAS evaluation module for ICD10 Classification.

Provides evaluation metrics for the RAG pipeline quality.
"""

import logging
from typing import Any, Dict, List

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    answer_correctness,
    answer_relevancy,
    context_precision,
    context_recall,
    faithfulness,
)

from src.chains import ICD10Chain
from src.config import get_embeddings, get_llm
from src.test_data import get_ground_truths, get_test_questions

logger = logging.getLogger(__name__)

# Default metrics for evaluation
DEFAULT_METRICS = [
    faithfulness,
    answer_relevancy,
    answer_correctness,
    context_recall,
    context_precision,
]


class RAGEvaluator:
    """Evaluates the RAG pipeline using RAGAS metrics."""

    def __init__(self, chain: ICD10Chain):
        """
        Initialize the evaluator.

        Args:
            chain: The ICD10Chain instance to evaluate.
        """
        self.chain = chain
        self.llm = get_llm()
        self.embeddings = get_embeddings()

    def run_evaluation(
        self,
        questions: List[str] = None,
        ground_truths: List[str] = None,
    ) -> Dict[str, Any]:
        """
        Run RAGAS evaluation on the chain.

        Args:
            questions: List of test questions. Defaults to built-in test data.
            ground_truths: List of expected answers. Defaults to built-in test data.

        Returns:
            Dictionary with evaluation metrics.
        """
        # Use default test data if not provided
        if questions is None:
            questions = get_test_questions()
        if ground_truths is None:
            ground_truths = get_ground_truths()

        logger.info(f"Running evaluation on {len(questions)} questions")

        # Generate answers and collect contexts
        answers = []
        contexts = []
        runnable_chain = self.chain.get_chain()

        for question in questions:
            response = runnable_chain.invoke({"question": question})
            answers.append(response["response"])
            contexts.append([doc.page_content for doc in response["context"]])

        # Create dataset for RAGAS
        dataset = Dataset.from_dict(
            {
                "question": questions,
                "answer": answers,
                "contexts": contexts,
                "ground_truth": ground_truths,
            }
        )

        # Run evaluation
        logger.info("Computing RAGAS metrics")
        results = evaluate(
            dataset,
            metrics=DEFAULT_METRICS,
            llm=self.llm,
            embeddings=self.embeddings,
        )

        logger.info("Evaluation complete")
        return dict(results)
