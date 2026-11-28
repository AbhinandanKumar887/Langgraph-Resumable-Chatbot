LangGraph Resumable AI Chatbot
A persistent conversational AI chatbot built using LangGraph,
LangChain, Groq API, Streamlit, and SQLite.

Unlike a basic chatbot that loses its conversation context when the
application restarts, this project uses LangGraph checkpointing to save
conversation states and resume previous conversations using unique
thread IDs.
Features
- Conversational AI: Interact with an LLM through a Streamlit
  interface.
- Resumable Conversations: Continue previous conversations without
  losing context.
- Persistent Chat History: Store conversation states using SQLite.
- Thread Management: Create and manage multiple independent
  conversations.
- Conversation Titles: Display meaningful conversation titles
  instead of UUIDs.
- State Checkpointing: Use LangGraph's SQLite checkpointer to
  persist graph states.
- Groq Integration: Connect to Groq-hosted language models through
  LangChain.
- New Chat: Start a fresh conversation whenever required.
Tech Stack
  Technology   Purpose
  Python       Core programming language
LangGraph    Conversation workflow and state management
LangChain    LLM integration
Groq API     LLM inference
Streamlit    Frontend interface
SQLite       Persistent conversation storage
Project Architecture
User
  |
  v
Streamlit Frontend
  |
  v
LangGraph Backend
  |
  v
Chat Node
  |
  v
Groq LLM
  |
  v
Response
  |
  v
SQLite Checkpointer
  |
  v
Persistent Conversation State
Project Structure
langgraph-resumable-chatbot/
│
├── chatbot_final_backend.py
├── chatbot_final_frontend.py
├── requirements.txt
├── .env                 # Create locally; do not commit
├── .gitignore
└── README.md
The SQLite database is created locally when the application runs. Do not
commit it if it contains private conversation data.
Installation and Setup
1. Clone the repository
git clone https://github.com/AbhinandanKumar887/langgraph-resumable-chatbot.git
2. Navigate to the project directory
cd langgraph-resumable-chatbot
3. Create and activate a virtual environment
python -m venv myenv
On Windows PowerShell:
myenv\Scripts\Activate.ps1
4. Install dependencies
pip install -r requirements.txt
5. Configure the Groq API key
Create a .env file in the project root:
GROQ_API_KEY=your_groq_api_key
Get an API key from Groq Console.

Never commit your .env file or expose your API key publicly.
6. Run the application
streamlit run chatbot_final_frontend.py
How Resumable Conversations Work
This project uses LangGraph checkpointing to preserve conversation
states.

Each conversation is associated with a unique thread_id. When a user
returns to an existing conversation, the application retrieves its saved
state using the same thread ID.

SQLite stores the checkpoints, allowing conversations to be resumed
across application sessions, provided the database file is retained.

Conceptually, a LangGraph call uses a configuration like this:
config = {
    "configurable": {
        "thread_id": thread_id
    }
}

response = chatbot.invoke(
    {"messages": messages},
    config=config
)
The exact state input and invocation method may differ depending on how
the graph and frontend are implemented.
Future Improvements
- Add user authentication.
- Support multiple LLM providers.
- Implement streaming responses.
- Add conversation export functionality.
- Deploy the application online.
- Improve conversation search and organization.
Author
Abhinandan Kumar
- GitHub: AbhinandanKumar887
