Mini RAG Assistant

Mini RAG Assistant is a lightweight Retrieval-Augmented Generation application built for document-based question answering. The app allows users to upload local documents, convert them into searchable embeddings, retrieve the most relevant text passages for a query, and generate grounded answers with source transparency.

Overview

The project demonstrates an end-to-end RAG workflow:

document ingestion
text extraction
chunking
embedding generation
vector storage
semantic retrieval
grounded answer generation
source highlighting
multi-turn conversation context
confidence scoring

The goal of the project is to reduce unsupported responses by ensuring answers are generated from retrieved document context rather than relying only on the language model.

Features
Supports PDF and TXT file upload
Extracts text from uploaded documents
Splits documents into chunks for retrieval
Stores embeddings in ChromaDB
Retrieves semantically relevant chunks for user queries
Generates grounded answers using retrieved context
Displays highlighted source passages
Supports multi-turn conversation context
Shows confidence based on retrieval score
Supports both local embedding experimentation and OpenAI-based retrieval
Tech Stack
Python
Streamlit
LangChain
ChromaDB
OpenAI API
Sentence Transformers
PyPDF
Python Dotenv
Architecture

The application follows this flow:

User uploads PDF or TXT documents
Text is extracted from the uploaded files
The text is split into smaller chunks
Chunks are converted into embeddings
Embeddings are stored in ChromaDB
User submits a question
The system retrieves top relevant chunks using semantic similarity
The language model generates an answer using only the retrieved context
The app displays the answer, confidence, and highlighted source passages
How It Works
Document Ingestion

The app accepts PDF and TXT files and stores them locally for processing.

Chunking

Large documents are broken into smaller overlapping text chunks so retrieval remains precise and context-preserving.

Embeddings and Vector Store

Each chunk is converted into a vector representation and stored in ChromaDB for semantic search.

Retrieval

When a user asks a question, the query is embedded and matched against the stored document chunks. The top matching chunks are returned.

Grounded Answer Generation

The retrieved chunks are passed into the answer-generation prompt so the model responds only from available evidence.

Source Transparency

The app displays the retrieved source passages and highlights matched terms to show why the answer was produced.

Multi-Turn Context

Session-based history is maintained to support follow-up questions while keeping the answer grounded in retrieved context.

Confidence Scoring

The project uses retrieval score as a confidence proxy.

High confidence indicates a strong semantic match between the question and the retrieved chunks
Medium confidence indicates partial support
Low confidence indicates weak evidence, in which case the system can return a fallback response

This approach improves transparency and helps reduce hallucinated responses.

Evaluation

The project can be extended with evaluation metrics such as:

precision@k
hit rate
grounding accuracy
response confidence

These metrics help measure how often the relevant evidence appears in the top retrieved results and how well the final answer is supported by source context.

Example Use Cases
Employee handbook question answering
Policy document search
IT support documentation lookup
Internal knowledge retrieval from uploaded files
Running the Project
Clone the repository
Create a virtual environment
Install dependencies
Add your API key in the .env file
Run the Streamlit app
Upload documents and start asking questions
Future Improvements
Add OCR support for scanned PDFs
Support more file formats such as DOCX and CSV
Improve evaluation metrics
Add reranking for better retrieval quality
Add local LLM support for fully offline usage
Improve UI for chat-style interaction
Project Outcome

This project demonstrates practical implementation of:

retrieval-augmented generation
semantic search
vector databases
grounded answer generation
interactive AI application development

It serves as a compact but complete example of an end-to-end RAG system.