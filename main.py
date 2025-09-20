from dotenv import load_dotenv
from langchain_openai import ChatOpenAI 
from pydantic import BaseModel 
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wikipedia_tool, save_tool
import os

load_dotenv()

# Pydantic model for the output
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

# LLM
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Output parser
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

# BasePrompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a helpful assistant that answers questions about data structures and algorithms.
            You may use tools to find information, but the final response must ONLY be valid JSON
            matching this format:\n{format_instructions}
            """
        ),
        (
            "placeholder",
            "{chat_history}"
        ),
        (
            "human",
            "{query}"
        ),
        (
            "placeholder",
            "{agent_scratchpad}"
        )
    ]
).partial(format_instructions=parser.get_format_instructions())

# Tools
tools = [search_tool, wikipedia_tool, save_tool]

# Agent
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools
)

# AgentExecutor
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# User input
query = input("Any questions about datastructures and algorithms? ")

# Invoke the agent
raw_response = agent_executor.invoke({"query": query})

try:
    # Parse the output
    structured_response = parser.parse(raw_response["output"])
    print(structured_response)
except Exception as e:
    print("Error parsing output:", e, "raw response:", raw_response)