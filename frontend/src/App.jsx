import { useState } from "react";
import ReactMarkdown from "react-markdown";
import "./App.css";

const categories = [
  {
    icon: "📋",
    title: "Assessment",
    description: "Rules, deadlines and submissions",
    question: "What are the university's assessment regulations?",
  },
  {
    icon: "📅",
    title: "Extensions",
    description: "Coursework extensions and exceptional circumstances",
    question: "How can I apply for a coursework extension?",
  },
  {
    icon: "🎓",
    title: "Academic regulations",
    description: "University rules and academic policies",
    question: "What are the university's academic regulations?",
  },
  {
    icon: "📄",
    title: "University documents",
    description: "Explore available policy documents",
    question: "What university policy documents are available?",
  },
];

const suggestions = [
  "Can I submit coursework after the deadline?",
  "How do exceptional circumstances work?",
  "What happens if I miss an examination?",
  "When should I submit an exceptional circumstances case?",
];

function App() {
  const [question, setQuestion] = useState("");
  const [submittedQuestion, setSubmittedQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();

    if (!question.trim() || loading) return;

    const currentQuestion = question.trim();

    setSubmittedQuestion(currentQuestion);
    setAnswer("");
    setSources([]);
    setError("");
    setLoading(true);

    try {
      const response = await fetch("http://localhost:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: currentQuestion,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        if (response.status === 503) {
          throw new Error(
            "UniGuide's document service is currently unavailable. Please try again shortly.",
          );
        }

        if (response.status >= 500) {
          throw new Error(
            "Something went wrong while generating your answer. Please try again.",
          );
        }

        throw new Error(
          data.detail ||
            "Your question could not be processed. Please try again.",
        );
      }

      setAnswer(data.answer);
      setSources(data.sources || []);
    } catch (err) {
      if (err instanceof TypeError) {
        setError(
          "Unable to connect to UniGuide. Please check that the backend server is running.",
        );
      } else {
        setError(
          err.message || "An unexpected error occurred. Please try again.",
        );
      }
    } finally {
      setLoading(false);
    }
  }

  function selectQuestion(selectedQuestion) {
    setQuestion(selectedQuestion);
    setSubmittedQuestion("");
  }

  async function copyAnswer() {
    try {
      await navigator.clipboard.writeText(answer);
      alert("Answer copied to clipboard!");
    } catch {
      setError("Unable to copy the answer. Please try again.");
    }
  }

  return (
    <div className="app">
      <header className="navbar">
        <a className="brand" href="/">
          <div className="brand-icon">U</div>
          <span>UniGuide</span>
        </a>

        <nav className="nav-links">
          <a href="#dashboard">Home</a>
          <a href="#explore">Explore</a>
          <a href="#about">About</a>
        </nav>

        <div className="nav-status">
          <span className="status-dot"></span>
          AI Assistant
        </div>
      </header>

      <main className="main-content" id="dashboard">
        <section className="welcome-section">
          <p className="eyebrow">YOUR UNIVERSITY INFORMATION HUB</p>

          <h1>
            University life,
            <br />
            made <span>simpler.</span>
          </h1>

          <p className="welcome-description">
            Find clear answers to your university policy and regulation
            questions, whenever you need them.
          </p>
        </section>

        <section className="assistant-card">
          <div className="assistant-heading">
            <div className="assistant-icon">✦</div>
            <div>
              <h2>Ask UniGuide</h2>
              <p>Your AI-powered university information assistant.</p>
            </div>
          </div>

          <form className="question-form" onSubmit={handleSubmit}>
            <input
              type="text"
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Ask about coursework, assessments, regulations..."
              aria-label="Ask UniGuide a question"
            />

            <button type="submit" disabled={!question.trim()}>
              Ask UniGuide <span>→</span>
            </button>
          </form>

          <div className="suggestions">
            <span className="suggestions-label">TRY ASKING</span>

            <div className="suggestion-list">
              {suggestions.map((suggestion) => (
                <button
                  key={suggestion}
                  className="suggestion-chip"
                  onClick={() => selectQuestion(suggestion)}
                  type="button"
                >
                  {suggestion}
                </button>
              ))}
            </div>
          </div>

          {submittedQuestion && (
            <div className="answer-section">
              <div className="answer-question">
                <span className="answer-label">YOUR QUESTION</span>
                <p>{submittedQuestion}</p>
              </div>

              {loading && (
                <p className="loading-message" role="status">
                  UniGuide is searching university documents and preparing your
                  answer...
                </p>
              )}

              {error && (
                <p className="error-message" role="alert">
                  {error}
                </p>
              )}

              {answer && (
                <div className="answer-content">
                  <div className="answer-title">
                    <div>
                      <span className="answer-check">✓</span>
                      <h3>UniGuide's answer</h3>
                    </div>

                    <button
                      className="copy-button"
                      onClick={copyAnswer}
                      type="button"
                    >
                      Copy answer
                    </button>
                  </div>

                  <div className="answer-text">
                    <ReactMarkdown>{answer}</ReactMarkdown>
                  </div>
                </div>
              )}
              {sources.length > 0 && (
                <div className="sources-section">
                  <h3>Supporting sources</h3>

                  {sources.map((source) => (
                    <article
                      className="source-card"
                      key={`${source.document_title}-${source.page_number}`}
                    >
                      <div className="source-card-heading">
                        <span className="source-file-icon">PDF</span>

                        <div>
                          <h4>{source.document_title}</h4>
                          <p>
                            Published September 2025 · Page {source.page_number}
                            <a
                              className="source-document-link"
                              href={`http://localhost:8000/documents/Senate-Regulation-4-2025.pdf#page=${source.page_number}`}
                              target="_blank"
                              rel="noopener noreferrer"
                            >
                              View original document →
                            </a>
                          </p>
                        </div>
                      </div>

                      <p className="source-excerpt">{source.excerpt}</p>
                    </article>
                  ))}
                </div>
              )}
            </div>
          )}
        </section>

        <section className="explore-section" id="explore">
          <div className="section-heading">
            <div>
              <p className="eyebrow">QUICK ACCESS</p>
              <h2>Explore university information</h2>
              <p>Find information by choosing a topic.</p>
            </div>
          </div>

          <div className="category-grid">
            {categories.map((category) => (
              <button
                className="category-card"
                key={category.title}
                onClick={() => selectQuestion(category.question)}
                type="button"
              >
                <div className="category-icon">{category.icon}</div>
                <h3>{category.title}</h3>
                <p>{category.description}</p>
                <span className="card-arrow">→</span>
              </button>
            ))}
          </div>
        </section>

        <section className="about-section" id="about">
          <div>
            <h2>Information you can trust.</h2>
            <p>
              UniGuide uses published university documents to help answer your
              questions, with references to the original sources.
            </p>
          </div>
          <div className="about-icon">✓</div>
        </section>
      </main>

      <footer className="footer">
        <span>© 2026 UniGuide</span>
        <span>Not official university advice.</span>
      </footer>
    </div>
  );
}

export default App;
