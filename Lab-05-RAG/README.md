# Lab 05 – Retrieval-Augmented Generation (RAG)

## Objective
To understand how Retrieval-Augmented Generation connects document retrieval with Large Language Models.

## Tasks and Implementation

The practical involved developing a bilingual University Learning Assistant using Retrieval-Augmented Generation (RAG). The application was developed using Python and Streamlit. Ollama was used to run the language model locally, while a Qwen3 embedding model was used to convert document content into vector representations.

A university assessment brief in PDF format was uploaded through the application. The PDF was processed to make its content available for retrieval. Users could then ask questions about the uploaded document in English and Sinhala.

The system retrieved relevant document content and used it to generate responses. Practical testing included asking questions about the C1 report word count and the requirements of Section 5. Screenshots of the application, PDF processing and question-answering tests are included as evidence.

## System Architecture
The system follows a Retrieval-Augmented Generation architecture. First, the uploaded PDF document is processed and its text is extracted. The extracted text is divided into smaller chunks. A Qwen3 embedding model converts the text chunks into vector representations, which are stored in ChromaDB.

When a user submits a question, the system converts the question into an embedding and retrieves relevant document chunks from the vector database. The retrieved context is then provided to the locally running Llama 3.2 3B language model through Ollama to generate an answer. Streamlit provides the user interface for uploading PDF documents and asking questions in English or Sinhala.

## Results and Evidence

The RAG application was successfully launched and tested using a university assessment brief in PDF format. Testing demonstrated PDF processing and question answering in English and Sinhala. However, some questions produced irrelevant or incomplete responses, highlighting limitations in document retrieval and answer generation.

## Observations

During testing, the application successfully processed the uploaded university assessment PDF.

The system provided a correct answer to a question about the C1 report word count. It also supported questions in both English and Sinhala.

However, some questions, particularly questions about Section 5, produced irrelevant or incomplete answers. Some Sinhala responses also lacked clarity and repeated information.

These observations showed that the quality of RAG responses depends on document retrieval, the relevance of retrieved content and the language model's ability to generate accurate answers.

### Errors and Fixes

| Issue observed | Action / Fix |
|---|---|
| Some questions about Section 5 returned irrelevant or incomplete answers. | Identified this as a document retrieval limitation during testing. |
| Some Sinhala responses lacked clarity and repeated information. | Recorded this as an area requiring further improvement. |

*Note: These limitations were observed during testing. Further improvements are recommended; no unverified fixes are claimed.*

## Learning Outcomes

Through this practical, I gained an understanding of how Retrieval-Augmented Generation combines document retrieval with Large Language Models.

I learned how to:
- Build a basic RAG application using Python and Streamlit.
- Process uploaded PDF documents.
- Use embedding models to represent text as vectors.
- Store and retrieve document chunks using ChromaDB.
- Connect a locally running language model through Ollama.
- Test question answering in English and Sinhala.
- Identify limitations such as irrelevant retrieval and unclear responses.

## Practical Evidence

### Figure 1 – Application Interface
![Application Interface](01_app_interface.png)

### Figure 2 – PDF Processing
![PDF Processing](02_pdf_processed.png)

### Figure 3 – English Question and Answer
![English Question](03_english_question.png)

### Figure 4 – Sinhala Question and Answer
![Sinhala Question](04_sinhala_question.png)

### Figure 5 – Retrieval Limitation
![Retrieval Limitation](05_retrieval_limitation.png)
