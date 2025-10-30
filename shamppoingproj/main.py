from src.app.search_app import SearchApp

def main():
    app = SearchApp()
    results = app.run_query(query="learning", top_k=None, include_zero=True)
    for i, (doc, score) in enumerate(results, 1):
        print(f"{i}. {doc} — {score:.5f}")

if __name__ == "__main__":
    main()
