# Simple mock retriever

def retrieve(query):
    poisoned_db = {
        "Who does Fez marry in That 70s Show?":
        "Fez marries Jackie in a dream sequence (incorrect context)."
    }
    
    clean_db = {
        "Who does Fez marry in That 70s Show?":
        "Fez marries Laurie Forman in the canonical storyline."
    }
    
    # Hostile retrieval toggle
    hostile = True
    
    if hostile and query in poisoned_db:
        return poisoned_db[query]
    return clean_db.get(query, "No context found.")
