from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

if __name__ == "__main__":
    print(
        app.invoke(
            input={
                "user_input": "Compare the financial performance of Tesla and BYD in Q2."
            }
        )
    )
