# we have collected 129 news articles from thereporter.com 
# the following py file will be used to preprocess (tokenize, stopword removal , stemming) and the building an index and make the articles searchable

# We'll use NLTK for this. Since your corpus consists of English news articles from The Reporter, we'll use:
# 1. Tokenization: Split article text into individual words.
# 2. Stopword removal: Remove common words such as the, is, and, of.
# 3. Stemming: Reduce words to their stems using the Porter Stemmer (running → run, announced → announc).


import json
from collections import defaultdict, Counter


# -----------------------------------------
# 1. LOAD PROCESSED DOCUMENTS
# -----------------------------------------

def load_documents(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


# -----------------------------------------
# 2. BUILD INVERTED INDEX
# -----------------------------------------

def build_inverted_index(documents):

    inverted_index = defaultdict(dict)

    for document in documents:

        doc_id = str(document["id"])

        tokens = document.get("stemmed_tokens", [])

        # Count occurrences of each term in this document
        term_frequencies = Counter(tokens)

        for term, frequency in term_frequencies.items():

            inverted_index[term][doc_id] = frequency

    return dict(inverted_index)


# -----------------------------------------
# 3. CALCULATE DOCUMENT FREQUENCY
# -----------------------------------------

def calculate_document_frequency(inverted_index):

    document_frequency = {}

    for term, postings in inverted_index.items():

        document_frequency[term] = len(postings)

    return document_frequency


# -----------------------------------------
# 4. SAVE INDEX
# -----------------------------------------

def save_index(index, filename):

    with open(filename, "w", encoding="utf-8") as file:

        json.dump(
            index,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Saved index to {filename}")


# -----------------------------------------
# 5. MAIN
# -----------------------------------------

def main():

    documents = load_documents("processed_articles.json")

    print("Documents loaded:", len(documents))

    inverted_index = build_inverted_index(documents)

    document_frequency = calculate_document_frequency(
        inverted_index
    )

    save_index(
        inverted_index,
        "inverted_index.json"
    )

    save_index(
        document_frequency,
        "document_frequency.json"
    )

    print("\nIndex construction complete!")
    print("Total documents:", len(documents))
    print("Unique terms:", len(inverted_index))

    print("\nSample index entries:")

    for term, postings in list(inverted_index.items())[:10]:

        print(term, ":", postings)


if __name__ == "__main__":
    main()
