
import json
import math

from preprocessing import preprocess


# -----------------------------------------
# 1. LOAD DATA
# -----------------------------------------

def load_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


# -----------------------------------------
# 2. CALCULATE VECTOR MAGNITUDE
# -----------------------------------------

def vector_magnitude(vector):

    return math.sqrt(
        sum(weight ** 2 for weight in vector.values())
    )


# -----------------------------------------
# 3. CALCULATE COSINE SIMILARITY
# -----------------------------------------

def cosine_similarity(query_vector, document_vector):

    dot_product = sum(
        weight * document_vector.get(term, 0)
        for term, weight in query_vector.items()
    )

    query_magnitude = vector_magnitude(query_vector)
    document_magnitude = vector_magnitude(document_vector)

    if query_magnitude == 0 or document_magnitude == 0:
        return 0

    return dot_product / (
        query_magnitude * document_magnitude
    )


# -----------------------------------------
# 4. PROCESS QUERY
# -----------------------------------------

def process_query(query):

    result = preprocess(query)

    return result["stemmed_tokens"]


# -----------------------------------------
# 5. BUILD QUERY VECTOR
# -----------------------------------------

def build_query_vector(query_terms, inverted_index, total_documents):

    query_vector = {}

    from collections import Counter

    term_counts = Counter(query_terms)
    total_terms = len(query_terms)

    for term, frequency in term_counts.items():

        if term not in inverted_index:
            continue

        df = len(inverted_index[term])

        tf = frequency / total_terms
        idf = math.log(total_documents / df)

        query_vector[term] = tf * idf

    return query_vector


# -----------------------------------------
# 6. BUILD DOCUMENT VECTORS
# -----------------------------------------

def build_document_vectors(tfidf_weights):

    document_vectors = {}

    for term, postings in tfidf_weights.items():

        for doc_id, weight in postings.items():

            if doc_id not in document_vectors:
                document_vectors[doc_id] = {}

            document_vectors[doc_id][term] = weight

    return document_vectors


# -----------------------------------------
# 7. SEARCH AND RANK DOCUMENTS
# -----------------------------------------

def search(query, documents, inverted_index, tfidf_weights, limit=10):

    query_terms = process_query(query)

    if not query_terms:
        return []

    total_documents = len(documents)

    query_vector = build_query_vector(
        query_terms,
        inverted_index,
        total_documents
    )

    document_vectors = build_document_vectors(tfidf_weights)

    results = []

    for doc_id, document_vector in document_vectors.items():

        score = cosine_similarity(
            query_vector,
            document_vector
        )

        if score > 0:

            results.append({
                "doc_id": doc_id,
                "score": score
            })

    # Highest similarity first
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Connect results to article metadata
    document_lookup = {
        str(doc["id"]): doc
        for doc in documents
    }
    
    final_results = []

    for result in results[:limit]:

        doc = document_lookup.get(result["doc_id"])

        if doc:
            final_results.append({
                "id": doc.get("id"),
                "title": doc.get("title"),
                "date": doc.get("date"),
                "author": doc.get("author"),
                "url": doc.get("url"),
                "content": doc.get("content", ""),
                "score": round(result["score"], 4)
            })

    return final_results

# -----------------------------------------
# 8. DISPLAY RESULTS
# -----------------------------------------

def display_results(results):

    if not results:
        print("\nNo matching articles found.")
        return

    print("\n========== SEARCH RESULTS ==========")

    for rank, result in enumerate(results, 1):

        print(f"\nRank: {rank}")
        print(f"Title: {result['title']}")
        print(f"Date: {result['date']}")
        print(f"Author: {result['author']}")
        print(f"Similarity: {result['score']}")
        print(f"URL: {result['url']}")

        print("------------------------------------")


# -----------------------------------------
# 9. MAIN
# -----------------------------------------

# def main():

#     documents = load_json("processed_articles.json")
#     inverted_index = load_json("inverted_index.json")
#     tfidf_weights = load_json("tfidf_weights.json")

#     print("Reporter News Search Engine")
#     print("Documents loaded:", len(documents))

#     while True:

#         query = input("\nEnter search query (or exit): ").strip()

#         if query.lower() == "exit":
#             print("Goodbye!")
#             break

#         if not query:
#             continue

#         results = search(
#             query,
#             documents,
#             inverted_index,
#             tfidf_weights
#         )

#         display_results(results)


# if __name__ == "__main__":
#     main()
