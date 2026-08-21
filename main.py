import os
from embedchain import App

os.environ["OPENAI_API_KEY"] = ""


app = App()


app.add('commercial books law_formatted.txt')
try:
    while True:
        # Ask the user for a query
        user_query = input("Enter your query (or type 'exit' to quit): ")
        if user_query.lower() == 'exit':
            break

        # Process the query
        answer = app.query(user_query)
        print(f"Answer: {answer}")

except KeyboardInterrupt:
    print("Loop has been stopped manually.")

