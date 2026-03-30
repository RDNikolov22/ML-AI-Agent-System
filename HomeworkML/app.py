from flask import Flask, render_template, request
import os
from dotenv import load_dotenv
import weaviate

load_dotenv()

app = Flask(__name__)

client = weaviate.connect_to_weaviate_cloud(
    cluster_url=os.getenv("WEAVIATE_URL"),
    auth_credentials=weaviate.auth.AuthApiKey(os.getenv("WEAVIATE_API_KEY")),
    headers={"X-OpenAI-Api-Key": os.getenv("OPENAI_API_KEY")}
)

movies_collection = client.collections.get("Movies")

history = []

@app.route("/", methods=["GET", "POST"])
def index():
    global history
    movies_data = []

    if request.method == "POST":
        query = request.form.get("query", "").strip()
        if query:
            history.append(query)

            try:
                result = movies_collection.query.bm25(
                    query=query,
                    limit=5
                )

                movies_data = [
                    {
                        "title": obj.properties.get("title", "Unknown"),
                        "year": obj.properties.get("year", ""),
                        "genre": obj.properties.get("genre", ""),
                        "rating": obj.properties.get("rating", "")
                    }
                    for obj in result.objects
                ]

                if not movies_data:
                    movies_data = [{
                        "title": "No results found",
                        "year": "",
                        "genre": "Try another query",
                        "rating": ""
                    }]

            except Exception as e:
                movies_data = [{
                    "title": "Error",
                    "year": "",
                    "genre": str(e),
                    "rating": ""
                }]

    return render_template("index.html", movies=movies_data, history=history)

if __name__ == "__main__":
    app.run(debug=True)