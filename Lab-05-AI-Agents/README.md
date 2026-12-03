# Lab 05 – Building a Tool-Using AI Agent with Ollama

## 1. Laboratory Session

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Lab:** Building a Tool-Using AI Agent with Ollama  
**Parts:** Calculator Agent, SQLite Memory Agent, and RAG-powered Agent

## 2. Objective

The objective of this practical is to build tool-using AI agents with Ollama. The practical explores how an AI agent can use external tools to perform calculations, store and retrieve information using SQLite memory, and search information from documents using a Retrieval-Augmented Generation (RAG) system.

## 3. Tasks and Implementation

### Part A – Calculator Agent

The calculator agent was implemented using Python, Ollama, and LangChain.

Main implementation steps:

1. Check the availability of the `llama3.2:3b` model in Ollama.
2. Install the required Python libraries.
3. Initialize the Ollama language model.
4. Create a calculator tool.
5. Register the calculator tool with the agent.
6. Implement the agent execution loop.
7. Test the agent using mathematical expressions.

**Test result:** The agent successfully calculated `25 * 4` and returned `100`.

### Part B – SQLite Memory Agent

A memory-enabled agent was implemented using SQLite to store and retrieve information.

Main implementation steps:

1. Create an SQLite database.
2. Create a table to store user memories.
3. Implement a function to save information.
4. Implement a function to search stored memories.
5. Integrate memory search and calculator functionality with the Ollama-based agent.
6. Test saving and retrieving information.

**Test result:** The agent successfully stored the information "my favourite subject is AI" and retrieved it when requested.

### Part C – RAG-powered Agent

A RAG-powered agent was implemented by connecting the agent to the document retrieval system developed in Lab 05 – RAG.

Main implementation steps:

1. Prepare the RAG document database using ChromaDB.
2. Ingest the assessment brief PDF into the vector database.
3. Connect the agent to the existing RAG database.
4. Implement document search functionality.
5. Integrate document retrieval with the calculator and memory functionality.
6. Test the agent using a question about the practical portfolio.

**Test result:** The agent successfully retrieved relevant information from the assessment brief and generated an answer about the objective of the practical portfolio.

### Technologies Used

- Python
- Ollama
- Llama 3.2 (3B)
- LangChain
- SQLite
- ChromaDB
- RAG (Retrieval-Augmented Generation)

## 4. Results and Evidence

The following screenshots provide evidence of the practical implementation and testing:

| Screenshot | Description |
|---|---|
| `01_agent_running.png` | Calculator agent running |
| `02_calculator_result.png` | Calculator tool test result |
| `03_sqlite_memory_test.png` | SQLite memory save and retrieval test |
| `04_rag_agent_test.png` | RAG-powered agent test result |

The tests demonstrated that the agent could perform calculations, retrieve stored information, and search relevant content from an ingested document.

## 5. Observations

- The calculator agent can use an external calculator tool to perform mathematical operations.
- SQLite provides persistent storage for information that can be retrieved in later interactions.
- The RAG component allows the agent to retrieve relevant information from the ingested assessment brief.
- Combining these components provides a practical example of an AI agent using different external capabilities.
- The quality of RAG responses depends on the relevance and availability of the information stored in the vector database.

## 6. Learning Outcomes

After completing this practical, the following concepts were explored:

- Understand the basic concept of tool-using AI agents.
- Initialize and use an LLM through Ollama.
- Create and integrate a calculator tool.
- Store and retrieve information using SQLite.
- Understand how an agent can access a RAG-based document retrieval system.
- Combine calculation, memory, and document retrieval capabilities in an AI agent.
- Test and evaluate the behaviour of an AI agent.

## 7. Limitations and Challenges

- The agent depends on the availability of the Ollama model and the required Python libraries.
- The memory agent can only retrieve information that has been stored in its SQLite database.
- RAG responses depend on the quality and content of the ingested documents.
- Retrieval may not always provide complete or relevant information for every question.
- The implementation uses a basic approach to combine the different agent capabilities and can be improved further.

## 8. Conclusion

This practical provided hands-on experience in building AI agents that use external tools and information sources. The calculator agent demonstrated tool usage, the SQLite memory agent demonstrated information storage and retrieval, and the RAG-powered agent demonstrated document-based question answering. Overall, the practical helped develop an understanding of how different capabilities can be combined to build more useful AI agents.
