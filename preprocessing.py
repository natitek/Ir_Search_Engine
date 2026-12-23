
import json
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer


# Download English stopwords (only needed once)
nltk.download("stopwords", quiet=True)


# Initialize preprocessing tools
STOP_WORDS = set(stopwords.words("english"))
stemmer = PorterStemmer()


# --------------------------------------------------
# 1. TOKENIZATION
# --------------------------------------------------

def tokenize(text):
    """
    Convert text into individual word tokens.
    Converts everything to lowercase.
    """

    text = text.lower()

    # Extract words and numbers
    tokens = re.findall(r"\b[a-z0-9]+\b", text)

    return tokens


# --------------------------------------------------
# 2. STOPWORD REMOVAL
# --------------------------------------------------

def remove_stopwords(tokens):
    """
    Remove common English words that carry little
    information for retrieval.
    """

    filtered_tokens = [
        word for word in tokens
        if word not in STOP_WORDS
    ]

    return filtered_tokens


# --------------------------------------------------
# 3. STEMMING
# --------------------------------------------------

def stem_words(tokens):
    """
    Apply Porter Stemming to reduce words
    to their root-like stems.
    """

    stemmed_tokens = [
        stemmer.stem(word)
        for word in tokens
    ]

    return stemmed_tokens


# --------------------------------------------------
# 4. REMOVE COMMON WEBSITE BOILERPLATE
# --------------------------------------------------

def clean_content(text):
    """
    Remove repeated website text and advertisements.
    """

    text = re.sub(
        r"-\s*advertisement\s*-",
        " ",
        text,
        flags=re.IGNORECASE
    )

    return text


# --------------------------------------------------
# 5. COMPLETE PREPROCESSING PIPELINE
# --------------------------------------------------

def preprocess(text):
    """
    Execute the complete preprocessing pipeline.
    """

    text = clean_content(text)

    tokens = tokenize(text)

    filtered = remove_stopwords(tokens)

    stemmed = stem_words(filtered)

    return {
        "tokens": tokens,
        "filtered_tokens": filtered,
        "stemmed_tokens": stemmed
    }


# --------------------------------------------------
# 6. LOAD DOCUMENTS
# --------------------------------------------------

def load_documents(filename):
    """
    Load articles from the JSON dataset.
    """

    with open(filename, "r", encoding="utf-8") as file:
        documents = json.load(file)

    return documents


# --------------------------------------------------
# 7. PROCESS ALL DOCUMENTS
# --------------------------------------------------

def process_documents(documents):
    """
    Preprocess each document's title and content.
    Preserve the original document metadata.
    """

    processed_documents = []

    for document in documents:

        title = document.get("title", "")
        content = document.get("content", "")

        # Combine title and article content
        full_text = title + " " + content

        result = preprocess(full_text)

        processed_document = {
            **document,
            "tokens": result["tokens"],
            "filtered_tokens": result["filtered_tokens"],
            "stemmed_tokens": result["stemmed_tokens"]
        }

        processed_documents.append(processed_document)

        print(
            f"Processed document {document.get('id')}: "
            f"{title[:50]}..."
        )

    return processed_documents


# --------------------------------------------------
# 8. SAVE PROCESSED DOCUMENTS
# --------------------------------------------------

def save_documents(documents, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(
            documents,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"\nSaved {len(documents)} documents to {filename}")


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

def main():

    input_file = "reporter_articles.json"
    output_file = "processed_articles.json"

    documents = load_documents(input_file)

    print(f"Loaded {len(documents)} documents.")

    processed = process_documents(documents)

    save_documents(processed, output_file)


if __name__ == "__main__":
    main()
