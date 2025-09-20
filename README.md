# DSA AI Agent

A Python-based AI agent that helps answer questions about Data Structures and Algorithms (DSA) using LangChain, OpenAI GPT-4o-mini, and various research tools.

## Features

- **AI-Powered DSA Assistant**: Uses GPT-4o-mini to answer complex DSA questions
- **Multi-Tool Research**: Integrates web search, Wikipedia, and file saving capabilities
- **Structured Output**: Returns organized responses with topics, summaries, sources, and tools used
- **Interactive Interface**: Simple command-line interface for asking questions
- **Research Logging**: Automatically saves research results to timestamped files

## Requirements

- Python 3.8+
- OpenAI API key (via OpenRouter)
- Required Python packages (see installation)

## Installation

1. Clone or download this repository
2. Install the required dependencies:

\`\`\`bash
pip install langchain-openai langchain-anthropic langchain-community pydantic python-dotenv
\`\`\`

3. Create a `.env` file in the project root:

\`\`\`env
OPENAI_API_KEY=your_openrouter_api_key_here
\`\`\`

## Usage

1. Run the main script:

\`\`\`bash
python research-response.py
\`\`\`

2. Enter your DSA question when prompted:

\`\`\`
Any questions about datastructures and algorithms? What is the time complexity of quicksort?
\`\`\`

3. The agent will research your question and provide a structured response including:
   - Topic summary
   - Detailed explanation
   - Source references
   - Tools used in the research

## Project Structure

\`\`\`
├── research-response.py    # Main agent script
├── tools.py               # Tool definitions (search, wikipedia, save)
├── .env                   # Environment variables
└── DSA_output.txt         # Generated research logs
\`\`\`

## Tools Available

- **Search Tool**: DuckDuckGo web search for current information
- **Wikipedia Tool**: Wikipedia queries for foundational knowledge
- **Save Tool**: Automatically saves research results to files

## Example Output

\`\`\`json
{
  "topic": "Quicksort Time Complexity",
  "summary": "Quicksort has an average time complexity of O(n log n)...",
  "sources": ["https://example.com/quicksort", "Wikipedia: Quicksort"],
  "tools_used": ["Search", "Wikipedia", "save_text_to_file"]
}
\`\`\`

## Configuration

The agent uses OpenRouter to access OpenAI's GPT-4o-mini model. Make sure to:
1. Sign up at [OpenRouter](https://openrouter.ai/)
2. Get your API key
3. Add it to your `.env` file

## License

This project is open source and available under the MIT License.
