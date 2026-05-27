
from dotenv import load_dotenv
import os
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
load_dotenv()

model = os.getenv("AI_MODEL")
endpoint = os.getenv("ENDPOINT")
token = os.getenv("GITHUB_TOKEN")


if not model or not endpoint or not token:
    raise ValueError("Please set the AI_MODEL, ENDPOINT, and GITHUB_TOKEN environment variables in the .env file.")

SYSTEM_PROMPT = """
You are an auto parts sales agent.
You answer with part numbers, usage, and compatibility for Tata trucks.
"""

llm=ChatOpenAI(
  model=model,
  base_url=endpoint,
  openai_api_key=token,
)

sales_agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SYSTEM_PROMPT
)

def main():
    response = sales_agent.invoke({"input": "What clutch plates are used in the front of a Tata 407 truck?"}) # What clutch plates are used in the front of a Tata 407 truck?"})
    print(response["messages"][-1].content)

if __name__ == "__main__":
    main()

