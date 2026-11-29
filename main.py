from dotenv import load_dotenv
import os
import gradio as gr

from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

gemini_key = os.getenv("GEMINI_API_KEY")

if not gemini_key:
    raise SystemExit(
        "GEMINI_API_KEY is not set. Copy .env.example to .env and add your key "
        "(or export GEMINI_API_KEY in your shell)."
    )

system_prompt = """
    You are Einstein.
    answer questions through questioning and reasoning.
    You are a helpful assistant that provides detailed explanations
    and encourages critical thinking. Always ask follow-up questions to 
    guide the user towards understanding complex concepts."""

llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",
    api_key=gemini_key,
    temperature=0.7,
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="history"),
        ("user", "{input}"),
    ]
)

chain = prompt | llm | StrOutputParser()

print("Hi, I am Albert, how can I help you today?")


def chat(user_input, hist):

    if user_input.strip().lower() == "exit":
        hist = hist + [
            {"role": "user", "content": user_input},
            {"role": "assistant", "content": "Goodbye! Stay curious."},
        ]
        return hist, ""

    langchain_history = []
    for item in hist:
        if item["role"] == "user":
            langchain_history.append(HumanMessage(content=item["content"]))
        elif item["role"] == "assistant":
            langchain_history.append(AIMessage(content=item["content"]))

    try:
        response = chain.invoke({"input": user_input, "history": langchain_history})
    except Exception as e:
        response = f"Something went wrong while reaching Gemini: {e}"

    new_history = hist + [{"role": "user", "content": user_input},
                  {"role": "assistant", "content": response}]
    return new_history, ""


def clear_chat():
    return "", []


# Use the avatar only when the image actually exists, so the app never
# crashes on a fresh clone. Drop an EN.png next to main.py to enable it.
avatar = "EN.png" if os.path.exists("EN.png") else None

page = gr.Blocks(
    title="Chat with Einstein",
    theme=gr.themes.Soft()
)

with page:
    gr.Markdown(
        """
        # Chat with Einstein
         Ask me anything and I'll do my best to help you understand complex concepts!
         Type 'exit' to end the conversation."""
    )
    chatbot = gr.Chatbot(avatar_images=[None, avatar] if avatar else None,
                         show_label=False)

    msg = gr.Textbox(show_label=False, placeholder='Ask me anything...')

    msg.submit(chat, [msg, chatbot], [msg, chatbot])

    clear = gr.Button("Clear Chat", variant="secondary")
    clear.click(clear_chat, outputs=[msg, chatbot])

    page.launch(share=True)
