
import json
import math


# -----------------------------------------
# 1. LOAD JSON FILES
# -----------------------------------------

def load_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


# -----------------------------------------
# 2. CALCULATE TERM FREQUENCY
# -----------------------------------------

def calculate_tf(frequency, total_terms):
    if total_terms == 0:
        return 0

    return frequency / total_terms


# -----------------------------------------
# 3. CALCULATE INVERSE DOCUMENT FREQUENCY
# -----------------------------------------

def calculate_idf(total_documents, document_frequency):

    if document_frequency == 0:
        return 0

    return math.log(total_documents / document_frequency)


# -----------------------------------------
# 4. CALCULATE TF-IDF WEIGHTS
# -----------------------------------------

def calculate_tfidf(documents, inverted_index):

    total_documents = len(documents)

    # Get document lengths
    document_lengths = {}

    for document in documents:
        doc_id = str(document["id"])

        document_lengths[doc_id] = len(
            document.get("stemmed_tokens", [])
        )

    tfidf_weights = {}

    for term, postings in inverted_index.items():

        # Number of documents containing this term
        df = len(postings)

        # Calculate IDF
        idf = calculate_idf(total_documents, df)

        tfidf_weights[term] = {}

        for doc_id, frequency in postings.items():

            total_terms = document_lengths[doc_id]

            tf = calculate_tf(
                frequency,
                total_terms
            )

            weight = tf * idf

            tfidf_weights[term][doc_id] = round(
                weight, 6
            )

    return tfidf_weights


# -----------------------------------------
# 5. SAVE TF-IDF WEIGHTS
# -----------------------------------------

def save_weights(weights, filename):

    with open(filename, "w", encoding="utf-8") as file:

        json.dump(
            weights,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"Saved TF-IDF weights to {filename}")


# -----------------------------------------
# 6. MAIN
# -----------------------------------------

def main():

    documents = load_json("processed_articles.json")

    inverted_index = load_json("inverted_index.json")

    print("Documents loaded:", len(documents))
    print("Unique terms:", len(inverted_index))

    weights = calculate_tfidf(
        documents,
        inverted_index
    )

    save_weights(
        weights,
        "tfidf_weights.json"
    )

    print("\nTF-IDF calculation complete!")

    print("\nSample weights:")

    for term, postings in list(weights.items())[:5]:
        print(f"\n{term}:")

        for doc_id, weight in postings.items():
            print(f"  Document {doc_id}: {weight}")


if __name__ == "__main__":
    main()
