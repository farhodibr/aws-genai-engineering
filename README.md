# Financial Risk and Regulatory Intelligence Platform

## Overview

The Financial Risk and Regulatory Intelligence Platform is a
financial data engineering and AI project designed to automate
the collection, processing, and analysis of publicly disclosed
corporate financial information.

Financial analysts frequently need to retrieve regulatory filings,
compare historical financial performance, and identify emerging
financial risks across multiple companies. This project aims to
automate these workflows while maintaining data provenance,
reproducibility, and traceability.

The current implementation provides a Python-based command-line
application that retrieves structured financial data from the
SEC EDGAR API, resolves company tickers, and stores timestamped
financial snapshots with associated metadata.

Planned capabilities include AWS-based data lake architecture,
financial analytics, machine learning for anomaly detection,
and retrieval-augmented generation (RAG) for evidence-based
financial intelligence.

## Key Features

- **Automated Financial Data Ingestion** — Retrieves structured
  financial data through the SEC EDGAR Company Facts API.

- **Dynamic Ticker Resolution** — Converts publicly traded company
  ticker symbols into SEC Central Index Key (CIK) identifiers.

- **Command-Line Interface** — Supports financial data ingestion
  through user-provided ticker symbols.

- **Input Validation** — Validates ticker symbols, CIK values,
  and required environment variables.

- **Historical Data Preservation** — Stores financial snapshots
  in timestamped directories using UTC timestamps.

- **Data Provenance** — Records company identifiers, source URLs,
  timestamps, and associated file names.

- **Automated Testing** — Includes 15 passing unit tests covering
  input validation, ticker resolution, and local data storage.

- **Code Quality** — Uses Ruff for automated linting and formatting.

## System Architecture

The current implementation runs locally and retrieves
structured financial data from SEC EDGAR.

```mermaid
flowchart TD
    A[User] --> B[Command-Line Interface]
    B --> C[Ticker Normalization]
    C --> D[Ticker Resolution]
    E[SEC Ticker API] --> D
    D --> F[Company CIK]
    F --> G[Financial Data Ingestion]
    H[SEC Company Facts API] --> G
    G --> I[Timestamped Local Storage]
    I --> J[companyfacts.json]
    I --> K[metadata.json]
    J --> L[Financial Data Exploration]
```

## Technology Stack

### Currently Implemented

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Requests | SEC EDGAR API integration |
| Argparse | Command-line interface |
| Pathlib | File and directory management |
| JSON | Data serialization and deserialization |
| Pytest | Automated unit testing |
| Ruff | Code linting and formatting |
| Git and GitHub | Version control |
| Conda | Environment management |
| python-dotenv | Environment configuration management |

### Planned Technologies

| Technology | Purpose |
|---|---|
| Amazon S3 | Cloud data lake |
| AWS IAM | Access control |
| AWS Lambda | Serverless data processing |
| Amazon SQS | Asynchronous processing |
| AWS Glue | Data catalog and ETL |
| Amazon Athena | SQL analytics |
| Pandas and NumPy | Financial data processing |
| Amazon SageMaker | Machine learning workflows |
| Amazon Bedrock | Generative AI integration |
| Amazon OpenSearch | Vector search and retrieval |

## Repository Structure

```text
aws-genai-engineering/
├── scripts/
│   ├── ingest.py
│   └── explore_sec_data.py
├── src/
│   └── aws_genai/
│       ├── __init__.py
│       ├── sec_client.py
│       ├── ticker_lookup.py
│       └── s3_list_buckets.py
├── tests/
│   ├── test_sec_client.py
│   ├── test_storage.py
│   └── test_ticker_lookup.py
├── .gitignore
├── check_environment.py
├── environment.yml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

### Project Components

| Component | Responsibility |
|---|---|
| `scripts/` | Executable ingestion and exploration workflows |
| `src/aws_genai/` | Reusable Python modules |
| `tests/` | Automated tests |
| `environment.yml` | Conda environment configuration |
| `requirements.txt` | Application dependencies |
| `requirements-dev.txt` | Development and testing dependencies |
| `.gitignore` | Excludes generated data and local configuration |

Downloaded financial datasets are stored locally under `data/raw/sec/`
and excluded from version control.

## Installation

### Prerequisites

- Git
- Conda or Miniforge
- Internet access for SEC data retrieval
- VS Code (optional)

### 1. Clone the repository

```bash
git clone https://github.com/farhodibr/aws-genai-engineering.git
cd aws-genai-engineering
```

### 2. Create the Conda environment

```bash
conda env create -f environment.yml
conda activate aws-genai
```

The environment configuration installs Python 3.12.16
and the application dependencies defined in requirements.txt.

### 3. Install development dependencies (optional)

```bash
python -m pip install -r requirements-dev.txt
```

This installs Pytest and Ruff for automated testing
and code quality checks.

### 4. Verify the environment

```bash
python check_environment.py
```

The output should display the Python interpreter path
and Python version.

### 5. Configure SEC API identification

The SEC requires automated requests to include a
descriptive User-Agent with contact information.

Create a local configuration file using the provided template.

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**Linux or macOS**

```bash
cp .env.example .env
```

Edit the `.env` file and replace the placeholder email
with your contact information.

```dotenv
SEC_USER_AGENT="FinancialRiskPlatform your_email@example.com"
```

The ingestion application automatically loads configuration
using python-dotenv.

The `.env` file is excluded from version control to prevent
accidental publication of private configuration.

## Usage

### Download company financial data

From the project root, activate the Conda environment
and configure the SEC User-Agent as described in the
installation instructions.

Run the ingestion pipeline using a company ticker.

```bash
python -m scripts.ingest --ticker MSFT
```

### Expected output

```text
Ticker: MSFT
CIK: 789019
Financial data saved successfully
```

### Additional examples

```bash
python -m scripts.ingest --ticker AAPL
python -m scripts.ingest --ticker NVDA
python -m scripts.ingest --ticker GOOGL
```

The application automatically normalizes ticker symbols,
resolves their SEC identifiers, retrieves financial data,
and creates timestamped local snapshots.

### View available command-line options

```bash
python -m scripts.ingest --help
```

## Data Storage

Each successful ingestion creates a timestamped directory
containing financial data and associated metadata.

### Example directory structure

```text
data/
└── raw/
    └── sec/
        └── MSFT/
            └── 2026-12-30T155340_848129Z/
                ├── companyfacts.json
                └── metadata.json
```

| File | Description |
|---|---|
| `companyfacts.json` | Structured financial facts retrieved from SEC EDGAR |
| `metadata.json` | Data source, company identifiers and UTC timestamp |

### Example metadata

```json
{
    "ticker": "MSFT",
    "cik": 789019,
    "company_name": "MICROSOFT CORP",
    "source": "SEC EDGAR",
    "source_url": "https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json",
    "retrieved_at": "2026-12-30T15:53:40.848129+00:00",
    "file_name": "companyfacts.json"
}
```

Timestamped snapshots support historical analysis,
data lineage, auditing, and reproducibility.

Downloaded datasets are excluded from version control.

## Testing and Code Quality

The project uses Pytest for automated testing and Ruff
for static code analysis and formatting.

### Run automated tests

```bash
python -m pytest -v
```

### Test coverage overview

| Test module | Functionality | Test cases |
|---|---|---:|
| test_sec_client.py | URL generation and CIK validation | 5 |
| test_storage.py | File creation and data integrity | 1 |
| test_ticker_lookup.py | Ticker mapping, normalization and validation | 9 |
| **Total** | | **15** |

The automated tests use simulated financial data and temporary
directories to avoid unnecessary external API requests and
modifications to existing financial datasets.

### Run static code analysis

```bash
python -m ruff check src scripts tests
```

### Verify code formatting

```bash
python -m ruff format --check src scripts tests
```

### Apply automatic formatting

```bash
python -m ruff format src scripts tests
```

Run the automated test suite after making code changes
to detect potential regressions.

## Project Roadmap

### Phase 1 — Financial Data Ingestion

- [x] SEC EDGAR API integration
- [x] Dynamic ticker-to-CIK resolution
- [x] Command-line ingestion application
- [x] Input validation and HTTP status handling
- [x] Timestamped financial snapshots
- [x] Data provenance and metadata
- [x] Automated unit testing
- [x] Code linting and formatting
- [ ] Structured logging and retry mechanisms
- [ ] Multi-company ingestion

### Phase 2 — AWS Data Engineering

- [ ] Amazon S3 data lake
- [ ] IAM least-privilege access
- [ ] AWS Lambda integration
- [ ] Amazon SQS asynchronous processing
- [ ] Financial data validation and transformation
- [ ] Parquet storage and AWS Glue Data Catalog
- [ ] SQL analytics using Amazon Athena

### Phase 3 — Financial Analytics and Machine Learning

- [ ] Financial ratio calculations
- [ ] Historical trend analysis
- [ ] Feature engineering
- [ ] Financial anomaly detection
- [ ] Model evaluation and explainability

### Phase 4 — Generative AI and RAG

- [ ] Regulatory document ingestion
- [ ] Amazon Bedrock integration
- [ ] Document chunking and embeddings
- [ ] Vector search
- [ ] Retrieval-augmented generation
- [ ] Evidence-based financial risk reports

### Phase 5 — Deployment and Monitoring

- [ ] Interactive financial intelligence dashboard
- [ ] Model and application monitoring
- [ ] Security and cost optimization
- [ ] CI/CD automation
- [ ] Deployment documentation

## Switching computers

Sign in to GitHub separately on each PC before pushing. Set your local commit name and GitHub noreply email on each clone. Keep credentials and AWS profiles outside Git.

1. Before leaving a PC, check git status, stage the intended files, commit and push. Confirm the push succeeded.
2. On the other PC, check git status. With a clean working tree, run git pull --ff-only from main. If it fails, preserve your work and resolve the divergence before continuing.
3. When dependencies change, run conda env update -n aws-genai -f environment.yml from the repository root. Run python check_environment.py again.

The environment file specifies the Python version. Add project pip dependencies to requirements.txt. Local settings, datasets and secrets do not travel with the repository.
