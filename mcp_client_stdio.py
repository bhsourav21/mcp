import asyncio
import streamlit as st
from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = MultiServerMCPClient({
    "tools": {
        "command": "/Users/souravbhattacharya/Documents/learning/mcp/.venv/bin/python3.11",
        "args": ["mcp_server_stdio.py"],
        "transport": "stdio"
    }
})

tools = asyncio.run(client.get_tools())

llm = ChatOpenAI(model="gpt-4o")
agent = create_agent(llm, tools)

st.title("AI Agent (MCP Version)")
task = st.text_input("Assign me a task")

if task:
    response = asyncio.run(agent.ainvoke({"messages": task}))
    st.write(response)
    final_output = response["messages"][-1].content
    st.write(final_output)
