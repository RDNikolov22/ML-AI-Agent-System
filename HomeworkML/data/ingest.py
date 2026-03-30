import weaviate
import os
from dotenv import load_dotenv
from weaviate.classes.config import Property, DataType

load_dotenv()

# Connect to Weaviate Cloud
client = weaviate.connect_to_weaviate_cloud(
    cluster_url=os.getenv("WEAVIATE_URL"),
    auth_credentials=weaviate.auth.AuthApiKey(os.getenv("WEAVIATE_API_KEY")),
    headers={
        "X-OpenAI-Api-Key": os.getenv("OPENAI_API_KEY")
    }
)

# (Optional) Delete old collections if they exist
try:
    client.collections.delete("Movies")
except:
    pass

try:
    client.collections.delete("Actors")
except:
    pass

# Create Movies collection
client.collections.create(
    name="Movies",
    properties=[
        Property(name="title", data_type=DataType.TEXT),
        Property(name="description", data_type=DataType.TEXT),
        Property(name="genre", data_type=DataType.TEXT),
        Property(name="year", data_type=DataType.INT),
        Property(name="rating", data_type=DataType.NUMBER),
    ],
)

# Create Actors collection
client.collections.create(
    name="Actors",
    properties=[
        Property(name="name", data_type=DataType.TEXT),
        Property(name="movie", data_type=DataType.TEXT),
        Property(name="role", data_type=DataType.TEXT),
    ],
)

# Sample data
movies = [
    {
        "title": "Inception",
        "description": "A thief who steals secrets through dream-sharing technology.",
        "genre": "Sci-Fi",
        "year": 2010,
        "rating": 8.8
    },
    {
        "title": "Titanic",
        "description": "A love story on the Titanic ship.",
        "genre": "Romance",
        "year": 1997,
        "rating": 7.8
    },
    {
        "title": "Interstellar",
        "description": "Explorers travel through a wormhole in space.",
        "genre": "Sci-Fi",
        "year": 2014,
        "rating": 8.6
    }
]

actors = [
    {
        "name": "Leonardo DiCaprio",
        "movie": "Inception",
        "role": "Cobb"
    },
    {
        "name": "Kate Winslet",
        "movie": "Titanic",
        "role": "Rose"
    },
    {
        "name": "Matthew McConaughey",
        "movie": "Interstellar",
        "role": "Cooper"
    }
]

# Insert data
movies_collection = client.collections.get("Movies")
actors_collection = client.collections.get("Actors")

for m in movies:
    movies_collection.data.insert(m)

for a in actors:
    actors_collection.data.insert(a)

print("✅ Data successfully inserted!")

# Close connection (important)
client.close()