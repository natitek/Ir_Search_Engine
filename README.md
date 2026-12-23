# The Reporter Ethiopia – News Search Engine

A Python-based Information Retrieval System for searching and retrieving news articles from **The Reporter Ethiopia**.

The project implements text preprocessing, inverted indexing, TF-IDF weighting, and cosine similarity to retrieve and rank articles based on their relevance to a user's search query. It features a desktop graphical interface built with CustomTkinter.

## Features

- **Text Preprocessing:** Tokenization, stopword removal, and stemming using NLTK.
- **Inverted Index:** Maps terms to the documents in which they appear.
- **TF-IDF Weighting:** Calculates the importance of terms within documents.
- **Cosine Similarity:** Measures similarity between search queries and indexed documents.
- **Ranked Retrieval:** Displays the most relevant articles first.
- **Desktop GUI:** User-friendly search interface built with CustomTkinter.
- **Article Metadata:** Displays article titles, publication dates, authors, and relevance scores.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NLTK | Text preprocessing and stemming |
| CustomTkinter | Desktop graphical interface |
| JSON | Data and index storage |
| TF-IDF | Document and query weighting |
| Cosine Similarity | Document ranking |

## Project Structure

```text
reporter_search/
│
├── main.py
├── retrieval.py
├── preprocessing.py
│
├── processed_articles.json
├── inverted_index.json
├── tfidf_weights.json
│
├── requirements.txt
└── README.md
```

### File Descriptions

- `main.py` – Runs the CustomTkinter graphical interface.
- `retrieval.py` – Implements query processing, vector construction, cosine similarity, and document ranking.
- `preprocessing.py` – Handles tokenization, stopword removal, and stemming.
- `processed_articles.json` – Stores preprocessed article data and metadata.
- `inverted_index.json` – Stores terms and their corresponding document occurrences.
- `tfidf_weights.json` – Stores calculated TF-IDF weights for documents.
- `requirements.txt` – Lists the Python dependencies.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/reporter-search.git
```

Navigate into the project directory:

```bash
cd reporter-search
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

On Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download NLTK resources

If your preprocessing module uses the NLTK English stopwords corpus, download it:

```bash
python -c "import nltk; nltk.download('stopwords')"
```

## Running the Application

Once the dependencies and required data files are available, launch the application:

```bash
python main.py
```

The graphical search interface will open.

Enter a search query in the search field and press **Search** to retrieve matching articles ranked by cosine similarity.

## How the Search Engine Works

The system follows an Information Retrieval pipeline:

```text
       News Articles
             |
             v
      Text Preprocessing
             |
             v
      Inverted Indexing
             |
             v
        TF-IDF Weighting
             |
             v
       Document Vectors
             |
             |
       User Search Query
             |
             v
      Query Preprocessing
             |
             v
       Query Vector
             |
             v
     Cosine Similarity
             |
             v
      Ranked Documents
             |
             v
       Search Results GUI
```

### 1. Text Preprocessing

Article content is processed through:

- Tokenization
- Stopword removal
- Stemming

### 2. Inverted Indexing

The inverted index maps each processed term to the documents containing that term.

Example:

```json
{
    "ethiopia": {
        "1": 5,
        "2": 3
    },
    "govern": {
        "1": 2
    }
}
```

### 3. TF-IDF Weighting

TF-IDF assigns weights to terms based on their frequency within documents and their distribution across the collection.

### 4. Query Processing

User queries go through the same preprocessing pipeline as the indexed articles.

### 5. Document Ranking

Cosine similarity calculates the similarity between the query vector and document vectors. Documents are sorted in descending order of similarity.

## Requirements

- Python 3.9 or later
- Internet connection for initial dependency installation and NLTK resource download
- Windows or Linux desktop environment

## Future Improvements

- Boolean retrieval (AND, OR, NOT).
- BM25 ranking algorithm.
- Date-based filtering.
- Search result highlighting.
- Pagination.
- Improved article preview and reading experience.
- Search performance optimization.

## Acknowledgements

This project was developed as an Information Retrieval project for academic purposes, using news articles from The Reporter Ethiopia as its document collection.

---

**Note:** The collected news articles and generated index files are required to run the application. They should be included in the project or generated using the project's indexing pipeline.
