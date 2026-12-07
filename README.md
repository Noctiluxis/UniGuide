# UniGuide – AI-Powered University Policy Assistant

**Brunel Genesis Hackathon 2026 · Problem Statement 3**

UniGuide is an AI-powered university policy assistant that helps students understand and navigate published university regulations and policies.

Instead of manually searching through lengthy PDF documents, students can ask questions in natural language and receive concise, AI-generated answers supported by references to the relevant source documents and page numbers.

Built using **React, Python, FastAPI and Google's Gemini API**, UniGuide uses Retrieval-Augmented Generation (RAG) to retrieve relevant information before generating answers. It is designed to make university information easier to find, understand and verify.

---

## 1. The Problem

University regulations and policies often contain lengthy, detailed information that can be difficult for students to navigate.

Students may struggle to locate relevant guidance concerning:

- Coursework and assessment regulations.
- Exceptional circumstances.
- Academic procedures and requirements.
- Other university policies and regulations.

Finding a specific answer can involve searching through multiple documents and manually identifying the relevant sections.

This can be particularly challenging for new students who may be unfamiliar with university terminology and procedures.

## 2. Our Solution

UniGuide provides a conversational interface through which students can ask questions about published university documents.

Using Retrieval-Augmented Generation (RAG), the application first identifies relevant passages from its available documents and then provides those passages to Google's Gemini API to generate an answer.

The system aims to:

- Answer questions using retrieved university document passages.
- Provide references to the relevant source document and page number.
- Display supporting excerpts so users can verify the information.
- Avoid generating unsupported answers when relevant information cannot be found.
- Present information through a clean and accessible interface.
- Remind users that the application does not provide official university advice.

## 3. Features

| Feature | Description |
|---|---|
| Natural-language questions | Ask questions using everyday language. |
| AI-powered answers | Generates responses using Google's Gemini API. |
| Semantic document retrieval | Finds relevant passages using vector embeddings and cosine similarity. |
| Source references | Displays source document titles and relevant page numbers. |
| Supporting excerpts | Shows retrieved passages alongside generated answers. |
| PDF navigation | Opens the original PDF at the referenced page. |
| Unsupported-question handling | Refuses to generate an answer when sufficient supporting information cannot be retrieved. |
| Markdown-formatted answers | Presents generated responses with readable formatting. |
| Simple user interface | Provides a clean, responsive interface designed to be straightforward to use. |

## 4. Technologies Used

### Frontend
- **React** – User interface development.
- **Vite** – Frontend development and build tooling.
- **JavaScript** – Application logic.
- **CSS** – Styling and responsive layout.
- **React Markdown** – Rendering formatted AI-generated responses.

### Backend
- **Python** – Core application logic.
- **FastAPI** – REST API development.
- **Uvicorn** – ASGI server.
- **PyMuPDF** – PDF text extraction.
- **NumPy** – Numerical operations and similarity calculations.
- **python-dotenv** – Environment variable management.

### AI and Retrieval
- **Google Gemini API** – Embedding generation and answer generation.
- **`gemini-embedding-001`** – Document and question embeddings.
- **`gemini-3.5-flash-lite`** – AI answer generation.
- **Cosine similarity** – Ranking retrieved document passages by relevance.

### Testing
- **pytest** – Automated backend testing.
- **httpx** – HTTP client support for FastAPI testing.

## 5. How It Works

UniGuide follows a Retrieval-Augmented Generation (RAG) pipeline.

### Document Processing

1. **PDF extraction:** PyMuPDF extracts text from published university PDF documents while preserving page numbers.
2. **Text chunking:** Extracted text is divided into smaller, overlapping passages to make retrieval more focused.
3. **Embedding generation:** Gemini converts each document passage into a numerical vector using `gemini-embedding-001`.
4. **Storage:** Document passages and their corresponding embeddings are saved for subsequent retrieval.

### Question Processing

5. **Question embedding:** When a student submits a question, the application converts it into an embedding using the same embedding model.
6. **Semantic retrieval:** The system calculates cosine similarity between the question embedding and stored document embeddings to identify relevant passages.
7. **Relevance filtering:** Passages below the configured similarity threshold are excluded.
8. **Answer generation:** Relevant passages are provided to Gemini, which generates an answer using the retrieved information.
9. **Source presentation:** The application displays the generated answer alongside supporting excerpts and references to the original document.

### Unsupported Questions

If the retrieval process cannot identify sufficiently relevant passages, UniGuide returns a refusal instead of asking Gemini to generate an answer without supporting evidence.

This helps reduce unsupported or fabricated responses.

## 6. Current Document Sources

UniGuide currently includes the following published university document:

**Senate Regulation 4 – Assessment of Students on Taught Programmes**

- Institution: Brunel University London.
- Document publication date: September 2025.
- Document format: PDF.
- Source: Official Brunel University London published regulations.

The application displays the document's publication date to help users identify the version being referenced.

**Important:** The included document is dated September 2025. It should not automatically be assumed to represent the latest applicable university regulations. Users should consult Brunel University's official publications or authorised university staff for definitive and up-to-date guidance.

## 7. Project Structure

The repository is organised into separate frontend and backend components.

```text
UniGuide/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── pdf_processor.py
│   │   ├── chunker.py
│   │   ├── embeddings.py
│   │   ├── retriever.py
│   │   ├── storage.py
│   │   ├── answer_generator.py
│   │   └── main.py
│   │
│   ├── data/
│   │   └── chunks.json
│   │
│   ├── documents/
│   │   └── Senate-Regulation-4-2025.pdf
│   │
│   └── tests/
│       ├── test_chunker.py
│       ├── test_retriever.py
│       └── test_api.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.css
│   ├── package.json
│   └── package-lock.json
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 8. Installation and Setup

### Prerequisites

Make sure the following are installed:

- Python 3.10 or later.
- Node.js and npm.
- Git.
- A Google Gemini API key.

### Step 1: Clone the repository

Open a terminal and run:

```bash
git clone https://github.com/Noctiluxis/UniGuide.git
cd UniGuide
```

### Step 2: Set up the Python backend

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

### Step 3: Configure the Gemini API key

Create a file named `.env` in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own API key.

Never commit your `.env` file or expose your API key publicly. The repository's `.gitignore` excludes this file.

### Step 4: Start the backend

From the project root, run:

```bash
uvicorn app.main:app --reload --app-dir backend
```

The backend should now be available at:

**http://localhost:8000**

Interactive API documentation is available at:

**http://localhost:8000/docs**

### Step 5: Start the frontend

Open a second terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

If npm commands do not work in Windows PowerShell, try:

```powershell
npm.cmd install
npm.cmd run dev
```

Open the local URL displayed by Vite, normally:

**http://localhost:5173**

Both the backend and frontend must be running for the application to work.

## 9. Running Automated Tests

UniGuide includes an automated backend test suite using pytest.

The tests cover:

- Text chunking and overlap behaviour.
- Page number preservation.
- Cosine similarity calculations.
- Similarity-based document retrieval.
- Retrieval thresholds and result limits.
- Input validation.
- FastAPI endpoint behaviour.
- Successful and unsuccessful question requests.

### Running the tests

First, make sure your Python virtual environment is activated and the dependencies are installed.

From the project root:

```bash
cd backend
```

Run:

```bash
python -m pytest tests -v
```

The test suite uses mocked retrieval and answer-generation functions where appropriate, so the API tests do not require live Gemini API requests.

### RAG Retrieval Evaluation

UniGuide includes a small retrieval evaluation script to assess whether relevant document passages are retrieved and unsupported questions are correctly rejected.

Run it from the `backend` directory:

```bash
python evaluate_rag.py
```

The current evaluation covers:
- Supported questions: 2/2 successfully retrieved relevant passages.
- Unsupported questions: 1/1 correctly rejected.
- Total: 3/3 evaluation cases passed.

These results represent a small manually selected test set, not a general accuracy guarantee.

## 10. Limitations and Future Improvements

UniGuide is an initial prototype, and several improvements could be explored in future development.

### Current Limitations

- **Limited document collection:** The application currently uses one university regulation document.
- **Retrieval accuracy:** The quality of retrieved passages depends on the source documents, chunking strategy and similarity threshold.
- **Document versions:** Different versions of university regulations may contain different requirements.
- **AI-generated responses:** Although the system uses retrieved evidence and refusal handling, generated responses should always be checked against the original source.
- **API dependency:** Gemini API availability, rate limits and usage restrictions may affect response generation.
- **No official status:** UniGuide is an independent student prototype and is not affiliated with or endorsed as an official university service.

### Potential Future Improvements

- Support for additional university policies and regulations.
- Improved retrieval techniques and relevance ranking.
- Document version management and automatic source updates.
- More comprehensive source attribution.
- Expanded automated testing and evaluation using a larger set of questions.
- Improved accessibility and user experience.

## 11. AI Tools and Third-Party Resources

AI tools and third-party libraries were used during development. Their suggestions and outputs were reviewed and tested as part of the implementation process.

### AI Tools

- **ChatGPT:** Used for brainstorming, technical explanations, programming assistance, debugging and documentation support.
- **Google Gemini API:** Used for document embedding generation and AI-powered answer generation.

### Third-Party Libraries and Frameworks

- React
- Vite
- React Markdown
- FastAPI
- Uvicorn
- PyMuPDF
- NumPy
- Google Gen AI SDK
- python-dotenv
- pytest
- httpx

Additional dependencies are listed in `requirements.txt` and `frontend/package.json`.

## 12. Demonstration

**Brunel Genesis Hackathon 2026**

Demonstration video:

[Add your demonstration video link here]

The demonstration covers:

- The problem UniGuide aims to address.
- The application's interface and main functionality.
- Asking questions about university regulations.
- AI-generated answers and supporting source references.
- PDF navigation to referenced pages.
- Handling questions without sufficient supporting information.
- An overview of the RAG architecture and Gemini API integration.

## 13. Disclaimer

UniGuide is an independently developed student prototype created for educational and hackathon purposes.

It is not an official Brunel University London application, does not represent official university advice and should not be relied upon as a substitute for published university regulations or guidance from authorised university staff.

Users should always consult the relevant official university publications or contact the appropriate university department when making important academic decisions.

---

**Developed for Brunel Genesis Hackathon 2026 · Problem Statement 3**