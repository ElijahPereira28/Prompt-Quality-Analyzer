from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template= """
Evaluate the users prompt carefully below.
Seperate the prompt into its three key aspects: Role, Context and Task.
Provide a score on 10 for the overall quality of the prompt.
Suggest specific improvements for each aspect to make the prompt clearer, more effective, and more actionable.
Finally provide an example of how the user could rewrite the prompt as an ideal version.
Be concise and professional in the feedback

Here is the conversation history: {context}

User Prompt: {question}

AI Analysis:
Role:
Context:
Task:
Score (0-10):
Suggestions:
Example of improved prompt:
"""

model= OllamaLLM(model="llama3")
prompt= ChatPromptTemplate.from_template(template)
chain= prompt | model #creates a chain of the two operations

def handle_conversation():
    context= ""
    print("""\nWelcome to the AI Prompt Mentor! Type 'exit' to quit.
Type your prompt below to see how effective it would be for an AI chatbot.
          """)

    while True:
        user_input= input("You: ")

        if user_input.lower() == "exit":
            break

        result= chain.invoke({"context": context, "question": user_input})

        BLUE = '\033[94m'  #ANSI code for blue
        ENDC = '\033[0m'   #code to reset the color
        print(f"{BLUE}Bot: {result}{ENDC}")

        context += f"\nUser: {user_input}\nAI: {result}"

if __name__ == "__main__":
    handle_conversation()