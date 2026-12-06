# LawGuide

A chatbot that answers questions about commercial law, using the law text in this repo as its knowledge base.

Instead of searching through a long legal document, you ask a question in plain language and get an answer grounded in the source text.

## How it works

1. The law text (commercial books law_formatted.txt) is loaded and split into chunks.
2. 2. Embedchain embeds the chunks and stores them in a local vector database.
   3. 3. For each question, the most relevant chunks are retrieved and sent to an OpenAI model to write the answer.
      4. 4. A Streamlit chat interface (app.py) or a command-line loop (main.py) handles the conversation.
        
         5. ## Tech stack
        
         6. Python, Embedchain (RAG), OpenAI, Streamlit, Docker / Dev Container
        
         7. ## Run it
        
         8. 1. Install the dependencies: pip install -r requirements.txt
            2. 2. Copy .env.example to .env and add your OpenAI API key.
               3. 3. Start the web app: streamlit run app.py
                 
                  4. In the web app, type /add followed by a file path or URL to add more sources to the knowledge base.
                  5. 
