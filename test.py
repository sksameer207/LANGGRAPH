
from pathlib import Path
from dotenv import load_dotenv
import time

load_dotenv(Path(__file__).with_name(".env"), override=True)

from langsmith import Client, traceable

client = Client()

@traceable(
    name="langsmith_final_test",
    project_name="langgraph-learning",
    client=client
)
def test():
    return "LangSmith is receiving my trace!"

print("Starting trace...")
print(test())

print("Waiting for trace submission...")
client.flush()
time.sleep(3)

print("Checking project...")

projects = list(client.list_projects(name="langgraph-learning"))
print("Projects found:", len(projects))

for project in projects:
    print("Project name:", project.name)
    print("Project ID:", project.id)

print("Test finished.")
