# NLP Resume Analyzer

An intelligent resume analyzer that uses advanced NLP techniques to match resumes with job descriptions while preventing keyword farming and gaming.

## Features

- **Advanced Semantic Analysis**: Uses sentence-transformers for context-aware matching
- **Anti-Farming Protection**: Detects keyword stuffing and context-less skill lists
- **Readability Analysis**: Flags poorly written or machine-generated resumes
- **Multi-format Support**: Processes PDF and DOCX resume files
- **Web Interface**: Clean, user-friendly Flask application
- **Job Board Integration**: Optional scraping of job descriptions from URLs

## Project Structure

```
nlp-resume-analyzer/
├── src/
│   ├── nlp_engine/          # Core NLP processing
│   └── web_app/             # Flask web application
├── tests/                   # Unit and integration tests
├── data/                    # Sample data for testing
├── uploads/                 # Temporary file storage
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
4. Install dependencies: `pip install -r requirements.txt`
5. Download spaCy model: `python -m spacy download en_core_web_sm`

## Usage

1. Run the web application: `python src/web_app/app.py`
2. Open your browser to `http://localhost:5000`
3. Upload a resume and paste a job description
4. Get intelligent matching results with anti-farming protection

## Development Phases

### Phase 1: Core NLP Engine ✓
- Resume parsing (PDF/DOCX)
- Information extraction
- Semantic similarity analysis
- Keyword farming detection
- Readability scoring

### Phase 2: Web Application
- Flask backend
- HTML/CSS frontend
- File upload handling
- Results display

### Phase 3: Integration & Deployment
- Job board API integration
- Cloud deployment
- Performance optimization

## License

MIT License
