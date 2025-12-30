# ICD10 Classification System

A Streamlit-based application for automated ICD-10 code classification using Azure OpenAI and LangChain. This system helps healthcare professionals identify primary and secondary conditions from patient data and assign appropriate ICD-10 codes with reasoning.

## Features

- **AI-Powered Classification**: Uses Azure OpenAI GPT models for accurate condition identification
- **ICD-10 Code Assignment**: Automatic code retrieval with clinical reasoning
- **RAG Pipeline**: FAISS-based vector store with ICD coding guidelines
- **Feedback Loop**: Interactive user feedback mechanism
- **Evaluation Suite**: Built-in RAGAS metrics for RAG evaluation
- **LangSmith Integration**: Optional tracing and monitoring

## Prerequisites

- Python 3.11+
- Azure OpenAI API access
- LangSmith account (optional, for tracing)

## Quick Start

### 1. Clone and Install

```bash
git clone <repository-url>
cd ICD10-LLMOps
pip install -r requirements.txt
```

### 2. Configure Environment

Copy the example environment file and fill in your credentials:

```bash
cp .env.example .env
```

Required environment variables:

| Variable | Description |
|----------|-------------|
| `AZURE_OPENAI_API_KEY` | Your Azure OpenAI API key |
| `AZURE_OPENAI_ENDPOINT` | Your Azure OpenAI endpoint URL |
| `OPENAI_API_VERSION` | API version (default: `2023-03-15-preview`) |

Optional (for LangSmith tracing):

| Variable | Description |
|----------|-------------|
| `LANGCHAIN_API_KEY` | LangSmith API key |
| `LANGCHAIN_TRACING_V2` | Enable tracing (`true`/`false`) |

### 3. Run the Application

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## Docker Deployment

### Using Docker Compose (Recommended)

```bash
docker-compose up --build
```

### Using Docker Directly

```bash
docker build -t icd10-classification .
docker run -p 8501:8501 --env-file .env icd10-classification
```

## Project Structure

```
ICD10-LLMOps/
├── icd10_streamlit_one_chain.py   # Main Streamlit application
├── icd10_streamlit_prompts.py     # Prompt templates
├── faiss_store_icd_guidelines/    # Vector store for ICD guidelines
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Container configuration
├── docker-compose.yaml            # Docker Compose config
├── .env.example                   # Environment variable template
└── .gitignore                     # Git ignore patterns
```

## Usage

1. Enter patient information in the text area
2. Click "Generate ICD10 Codes"
3. Review the generated conditions and codes with reasoning
4. Provide feedback if needed for refined results

## Evaluation

The application includes built-in evaluation using RAGAS metrics:

- Faithfulness
- Answer Relevancy
- Answer Correctness
- Context Recall
- Context Precision

Click "Run Eval" to evaluate the RAG chain on predefined test cases.

## License

MIT License
