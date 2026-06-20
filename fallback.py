def fallback_response(query, docs):
    return {
        "status": "FALLBACK MODE",
        "message": "The AI summary engine is currently unavailable due to a network or API limit. Showing raw retrieved knowledge directly from your textbook chunks below:",
        "chunks": docs
    }