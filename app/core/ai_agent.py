from dotenv import load_dotenv
import os

from app.config.settings import settings
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ChatMessage
from  langchain_core.messages.ai import AIMessage

load_dotenv()

def get_response_from_AI(llm_id, query, messages, allow_search, system_prompt):

    llm = ChatGroq(model=llm_id, groq_api_key=os.getenv("GROQ_API_KEY"))
    tools = [TavilySearchResults(max_results=5)] if allow_search else []
    agent = create_agent(model=llm, tools=tools, system_prompt=system_prompt)

    response = agent.invoke({"messages":[
        SystemMessage(content=system_prompt),
        HumanMessage(content=query)
    ]})
    messages= response.get("messages", [])

    ai_messages = [msg.content for msg in messages if isinstance(msg, AIMessage)]

    return ai_messages[-1] if ai_messages else "No response from AI"


