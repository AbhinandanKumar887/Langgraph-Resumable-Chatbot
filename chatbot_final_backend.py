from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
import sqlite3

load_dotenv()

import os
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Check your .env file."
    )

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    groq_api_key=api_key,
    temperature=0.7,
)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    messages = state['messages']
    response = llm.invoke(messages)
    return {"messages": [response]}

conn = sqlite3.connect(database='chatbot.db', check_same_thread=False)
# Checkpointer
checkpointer = SqliteSaver(conn=conn)

# Create table for conversation titles
conn.execute("""
CREATE TABLE IF NOT EXISTS conversation_titles (
    thread_id TEXT PRIMARY KEY,
    title TEXT NOT NULL
)
""")
conn.commit()


graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint.config['configurable']['thread_id'])

    return list(all_threads)

# Generate title using first 5 words
def generate_title(question):
    return " ".join(question.strip().split()[:5])


# Save conversation title
def save_thread_title(thread_id, question):
    title = generate_title(question)

    conn.execute(
        """
        INSERT OR IGNORE INTO conversation_titles
        (thread_id, title)
        VALUES (?, ?)
        """,
        (str(thread_id), title)
    )
    conn.commit()


# Retrieve conversation titles
def retrieve_thread_titles():
    cursor = conn.execute(
        "SELECT thread_id, title FROM conversation_titles"
    )
    return dict(cursor.fetchall())