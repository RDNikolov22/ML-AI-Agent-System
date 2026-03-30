
import weaviate, os
from dotenv import load_dotenv
load_dotenv()

client = weaviate.connect_to_weaviate_cloud(
    cluster_url=os.getenv("WEAVIATE_URL"),
    auth_credentials=weaviate.auth.AuthApiKey(os.getenv("WEAVIATE_API_KEY")),
    headers={"X-OpenAI-Api-Key": os.getenv("OPENAI_API_KEY")}
)

agent = client.agents.transform()

wf = agent.run(
    collection="Movies",
    instruction="Add short summary property called summary"
)

print("Workflow ID:", wf.id)
