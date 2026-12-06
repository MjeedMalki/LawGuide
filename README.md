# LawGuide

A chatbot that answers questions about commercial law, using the law text in this repo as its knowledge base.

Instead of searching through a long legal document, you ask a question in plain language and get an answer grounded in the source text.

## How it works

The law text (commercial books law_formatted.txt) is split into chunks, embedded with Embedchain and stored in a local vector database. For each question, the most relevant chunks are retrieved and sent to an OpenAI model, which writes the answer. You can chat through a Streamlit web app (app.py) or a command-line loop (main.py).

## Tech stack

Python, Embedchain (RAG), OpenAI, Streamlit, Docker / Dev Container

## Run it

Install the dependencies with `pip install -r requirements.txt`, copy `.env.example` to `.env` and add your OpenAI API key, then start the web app with `streamlit run app.py`.

In the web app, type `/add` followed by a file path or URL to add more sources to the knowledge base.
