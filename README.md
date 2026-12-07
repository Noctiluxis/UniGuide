# UniGuide – AI-Powered University Policy Assistant

**Brunel Genesis Hackathon 2026 – Problem Statement 3**

UniGuide is an AI-powered university policy assistant that helps students find clear answers to questions about university regulations and policies.

Instead of manually searching through lengthy PDF documents, students can ask questions in natural language and receive concise answers generated using Google's Gemini API, supported by references to the relevant source documents and page numbers.

## The Problem

University policies and regulations are often lengthy and difficult to navigate. Students may struggle to locate relevant information about assessments, coursework, exceptional circumstances and other academic procedures.

UniGuide aims to make published university information easier to access and understand.

## Our Solution

UniGuide uses Retrieval-Augmented Generation (RAG) to retrieve relevant passages from published university documents before generating an answer.

The system is designed to:
- Answer questions using retrieved university document passages.
- Provide references to the source document and page number.
- Avoid guessing when sufficient supporting information cannot be found.
- Display supporting source excerpts alongside answers.
- Remind users that the application does not provide official university advice.

## Features

- **Natural-language questions:** Ask questions in everyday language.
- **AI-powered answers:** Uses Google's Gemini API.
- **Document retrieval:** Finds relevant passages using semantic similarity.
- **Source references:** Displays document titles, publication dates and page numbers.
- **Supporting excerpts:** Shows the retrieved text behind an answer.
- **Unsupported-question handling:** Returns a refusal when relevant information cannot be found.
- **Simple interface:** Clean, accessible and responsive user interface.

## Technologies Used

### Frontend
- React
- Vite
- JavaScript
- CSS

### Backend
- Python
- FastAPI
- Uvicorn
- PyMuPDF
- NumPy

### AI and Retrieval
- Google Gemini API
- Gemini embedding model: `gemini-embedding-001`
- Gemini generation model: `gemini-3.5-flash-lite`
- Cosine similarity for semantic retrieval

## How It Works

1. **PDF extraction:** Extracts text from university PDF documents while preserving page numbers.
2. **Text chunking:** Splits extracted text into smaller overlapping passages.
3. **Embedding generation:** Converts document passages into numerical vectors using Gemini embeddings.
4. **Storage:** Saves the passages and their embeddings for retrieval.
5. **Question processing:** Converts a student's question into an embedding.
6. **Semantic retrieval:** Uses cosine similarity to identify relevant passages.
7. **Answer generation:** Sends the retrieved passages to Gemini, which generates an answer based on the supplied evidence.
8. **Source presentation:** Displays the answer alongside supporting document references.

## Current Document Sources

UniGuide currently uses:

- **Senate Regulation 4 – Assessment of Students on Taught Programmes**
- Document version: September 2025
- Source: Official Brunel University London published regulations.

The document is identified by its publication date in the application. Users should check the university's official website for the latest applicable regulations.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- A Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/Noctiluxis/UniGuide.git
cd UniGuide
```

### 2. Set up the Python backend

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your API key or `.env` file to GitHub.
Make sure to keep your own API keys safe and private!

### 4. Start the backend

From the project root:

```bash
uvicorn app.main:app --reload --app-dir backend
```

The backend will be available at:

`http://localhost:8000`

Interactive API documentation:

`http://localhost:8000/docs`


### 5. Start the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

If `npm` commands do not work in Windows PowerShell, try using `npm.cmd` instead:

```powershell
npm.cmd install
npm.cmd run dev
```

Open the local URL displayed by Vite, normally:

`http://localhost:5173`

## Limitations and Future Improvements

- UniGuide can only answer questions based on the university documents currently available to it.
- Retrieval accuracy depends on the relevance and quality of the source documents.
- The application does not replace official university guidance.
- Gemini API availability and usage limits may affect response generation.
- Future improvements could include support for additional university documents, direct PDF page links, improved retrieval accuracy and document version management.

## AI Tools and Third-Party Resources

AI tools were used during development for brainstorming, programming assistance, explanations and debugging. Generated suggestions were reviewed and tested during implementation.

- **ChatGPT:** Development guidance, coding assistance, debugging and documentation support.
- **Google Gemini API:** Document embedding generation and AI-powered answer generation.
- **Third-party libraries:** React, Vite, FastAPI, Uvicorn, PyMuPDF, NumPy and other dependencies listed in `requirements.txt`.

## Demonstration

**Brunel Genesis Hackathon 2026**

Demonstration video: [Add your video link here]

## Disclaimer

UniGuide is an independently developed student prototype for educational purposes. It is not an official Brunel University London service. Users should consult official university publications or authorised university staff for definitive guidance.