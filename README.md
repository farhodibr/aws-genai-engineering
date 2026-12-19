# AWS Generative AI Engineering

## Overview

This repository documents my journey toward becoming an AI Engineer
and preparing for the AWS Certified Generative AI Developer –
Professional (AIP-C01) certification.

It contains hands-on labs, Python exercises, and practical projects
focused on building, deploying, and evaluating generative AI
applications on AWS.

## Technologies and Tools

### Programming
- Python
- SQL

### AWS Services
- Amazon Bedrock
- Amazon SageMaker
- Amazon S3
- AWS Lambda
- Amazon OpenSearch Service

### AI and Machine Learning
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Vector Embeddings
- AI Agents

### Development Tools
- Git and GitHub
- Visual Studio Code
- Jupyter Notebook
- Conda
## Set up on another PC

Install Git, Miniforge and VS Code with its Python extension. Run these commands in a Miniforge terminal from the folder where you keep projects. Clone only once per computer.

    git clone https://github.com/farhodibr/aws-genai-engineering.git
    cd aws-genai-engineering
    conda env create -f environment.yml
    conda activate aws-genai
    python check_environment.py
    code .

Expect Python 3.12.16 and an interpreter path inside aws-genai. In VS Code, use Python: Select Interpreter to choose that environment, then open a fresh terminal. If another Conda installation handles the terminal, use the Miniforge prompt or activate by the full environment path from conda env list.

## Switching computers

Sign in to GitHub separately on each PC before pushing. Set your local commit name and GitHub noreply email on each clone. Keep credentials and AWS profiles outside Git.

1. Before leaving a PC, check git status, stage the intended files, commit and push. Confirm the push succeeded.
2. On the other PC, check git status. With a clean working tree, run git pull --ff-only from main. If it fails, preserve your work and resolve the divergence before continuing.
3. When dependencies change, run conda env update -n aws-genai -f environment.yml from the repository root. Run python check_environment.py again.

The environment file specifies the Python version. Add project pip dependencies to requirements.txt. Local settings, datasets and secrets do not travel with the repository.
