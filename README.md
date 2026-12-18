# AI Interview Preparation Chatbot

Practice interviews tailored to your target role, company type, interview style, and focus skills. The app generates questions, evaluates your answers with AI, and provides a performance report.

[![Live app](https://img.shields.io/badge/Live%20app-Open%20Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://ai-interview-preparation-chatbot.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-LLM%20orchestration-1C3C3C?logo=langchain&logoColor=white)](https://www.langchain.com/)
[![Groq](https://img.shields.io/badge/Groq-Inference-F55036)](https://groq.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)


## Features

- Configure interviews for software engineering, data science, and product management roles.
- Practice behavioral, technical, system design, case study, or mixed interviews.
- Receive AI-generated questions, answer evaluations, skill scores, strengths, and improvement areas.
- Review score summaries and skill visualizations after an interview.
- Export interview reports as JSON or PDF.
- Create an account and save profile and career details.

## Technologies

- **Application:** Python, Streamlit, Streamlit Option Menu, Streamlit Cookies Controller
- **AI:** LangChain and LangChain-Groq, using Groq's `openai/gpt-oss-120b` model
- **Reports:** Matplotlib, NumPy, and ReportLab
- **Authentication and utilities:** Werkzeug password hashing, Requests, and python-dotenv
- **Containerization:** Docker
- **Local persistence:** JSON files under `data/`

## Architecture

Streamlit provides the multipage user interface. `app.py` sets up the interview and session state, while pages under `pages/` handle authentication, profile management, the interview conversation, and the final report. The interview page calls reusable chains in `utils/llm_chains.py`; those chains combine prompts from `prompts/` with the Groq chat model to generate questions, evaluate answers, and select follow-up questions. Interview results are kept in Streamlit session state and used to build visual and downloadable reports. User and session data are stored locally as JSON.

```text
app.py / pages/
      |
      +--> utils/llm_chains.py --> prompts/ --> LangChain --> Groq
      |
      +--> Streamlit session state --> report visualizations and exports
      |
      +--> data/*.json (local user and session persistence)
```

## Getting started

### Prerequisites

- Python 3.14 (the version used by the included Dockerfile)
- A [Groq API key](https://console.groq.com/keys)

### Install and run locally

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/vrudish-waghmare/ai-interview-preparation-chatbot.git
   cd ai-interview-preparation-chatbot
   ```

2. Create and activate a virtual environment:

   **Windows PowerShell**

   ```powershell
   py -3.14 -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**

   ```bash
   python3.14 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your API key:

   ```dotenv
   GROQ_API_KEY=your_groq_api_key
   ```

   You can use `.env.example` as a template. Keep your real API key private; `.env` is excluded from Git.

5. Start the app:

   ```bash
   streamlit run app.py
   ```

   Open the local URL printed by Streamlit (typically `http://localhost:8501`).

## Run with Docker

Build the image from the project root:

```bash
docker build -t ai-interview-chatbot .
```

Run the container and pass the Groq API key through an environment variable:

```bash
docker run --rm -p 8501:8501 -e GROQ_API_KEY=your_groq_api_key ai-interview-chatbot
```

Then open `http://localhost:8501`.

## Project structure

```text
.
├── app.py                 # Interview setup and application entry point
├── pages/                # Sign-in, sign-up, profile, interview, and report pages
├── prompts/               # Prompts for interview questions and answer evaluation
├── utils/                  # Authentication, session, cookie, and LLM helpers
├── data/                   # Local JSON user and session data
├── assets/                 # Static assets
├── requirements.txt        # Python dependencies
└── Dockerfile              # Container configuration
```

## Contributing

Contributions are welcome. Open an issue to discuss a bug or proposed change, or submit a pull request with a clear description of what changed and how it was tested.

## Live demo

Try the deployed application: [AI Interview Chatbot · Streamlit](https://ai-interview-preparation-chatbot.streamlit.app/).
