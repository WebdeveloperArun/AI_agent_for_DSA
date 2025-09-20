from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import Tool
from datetime import datetime

# Save to file tool
def save_to_file(data: str, filename: str = "DSA_output.txt"):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    formatted_data = f"Timestamp: {timestamp}\n\n{data}"
    with open(filename, "a") as file:
        file.write(formatted_data)
        file.write("\n\n" + "-"*50 + "\n\n")
    return f"Data saved to {filename}"

save_tool = Tool(
    name="save_text_to_file",
    func=save_to_file,
    description="useful for when you need to save text to a file",
)

# Search tool
search = DuckDuckGoSearchRun()
search_tool = Tool(
        name="Search",
        func=search.run,
        description="useful for when you need to answer questions about general coding",
    )

# Wikipedia tool
wiki_api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100)
wikipedia_tool = WikipediaQueryRun(api_wrapper=wiki_api_wrapper)