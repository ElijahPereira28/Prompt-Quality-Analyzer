# Prompt Quality Analyzer

The Prompt Quality Analyzer is a command line tool that evaluates user prompts entered by breaking them down into its **Role**, **Context** and **Task**, then provides an overall score, feedback and an improved and detailed example of the same prompt.

## Inspiration

* This project was inspired by the concepts I learnt in the **One Million Prompters** AI course (Dubai), with a focus on practical prompt engineering techniques such as role definition, context management, and task decomposition.


## Screenshots

### Good Prompt
![Good Prompt Screenshot](images/Good-Prompt.jpeg)

### Bad Prompt
![Bad Prompt Screenshot](images/Bad-Prompt.jpeg)


## Features

- Evaluates prompts entered based on three core components:
  - **Role** – who the AI is expected to act as
  - **Context** – relevant other information related to the prompt
  - **Task** – specific instruction to be carried out
- Scores prompt quality on a scale of 0–10
- Provides suggestions and an improved version of the prompt.
- Simple CLI interface for quick experimentation

## Implementation Details

* The project uses **LangChain** with a local **Ollama LLM** (llama3) to analyze the user's prompts. 
* The main script (<small>`main.py`</small>) runs a command line interface (CLI) chatbot which:
    - Takes user prompts and assesses them
    - Formats the prompt into **Role, Context, Task** using a <small>`ChatPromptTemplate`</small>
    - Invokes the AI model to provide a **score, suggestions, and an improved example prompt**
    - Outputs results clearly with colored text
* Demonstrates practical prompt engineering principles and runs in a Python virtual environment with the required dependencies (langchain, langchain-ollama, ollama).

## Tech Stack

- **Python**
- **LangChain**
- **Ollama (Llama 3)**
- Virtual Environment (`venv`)

## Setup & Installation

#### Prerequisites
- Python 3.9+
- Ollama installed and running locally
- A local Ollama model (e.g. `llama3`)

#### 1. Clone the repository
<small>`git clone https://github.com/your-username/prompt-quality-analyzer.git`  
`cd prompt-quality-analyzer` </small>

#### 2. Create a virtual environment
<small>`python3 -m venv chatbot` </small>

#### 3. Activate the virtual environment
<small>`source chatbot/bin/activate` </small>

#### 4. Install dependencies
<small>`pip install -r requirements.txt` </small>

#### 5. Pull the Ollama model
<small>`ollama pull llama3` </small>

#### 6. Run the application
<small>`python3 main.py` </small>