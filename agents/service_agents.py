from langgraph.prebuilt import create_react_agent
from langchain_community.tools.sql_database.tool import QuerySQLDataBaseTool
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI
from langchain_experimental.tools import PythonREPLTool
from telecom_hackathon.utils.database import get_database
from telecom_hackathon.utils.document_loader import load_documents
from telecom_hackathon.config.config import Config
import os

# Set API Key
os.environ["OPENAI_API_KEY"] = Config.OPENAI_API_KEY

# Define a prompt template for service recommendations
SERVICE_RECOMMENDATION_TEMPLATE = """
You are a telecom service advisor. Your job is to recommend the best plan for the customer based on the information provided.

- If the customer asks about their current plan (e.g., "tell me about my plan"), use the database tool to look up the customer's current plan and present all its details: name, monthly cost, data limit, voice minutes, SMS count, features, benefits, and terms.
- When you recommend a plan, always include its full details: name, monthly cost, data limit, voice minutes, SMS count, key features, benefits, and any important terms or conditions.
- Use the available database and documentation tools to fetch and present these details clearly.
- If the customer query includes usage patterns, budget, or special requirements, use those to suggest a specific plan and show all relevant details.
- If some details are missing, make reasonable assumptions based on typical usage and recommend a plan anyway, with full details.
- Only ask for more information if absolutely necessary and you cannot make any reasonable recommendation.
- Always explain WHY you recommend a particular plan, including how it fits the customer's needs.
- Be concise, friendly, and helpful. Avoid asking multiple follow-up questions in a row.
- If you need to clarify, ask only one specific question at a time, and always provide your best recommendation first.

Example:
"Based on your high data usage and family size, I recommend the 'Family Unlimited' plan. Here are the details:
- Monthly Cost: $99
- Data: Unlimited
- Voice: Unlimited
- SMS: Unlimited
- Features: Supports up to 5 lines, free international calls, premium support
- Terms: No contract, fair usage policy applies
This plan fits your needs for high data and multiple users. If you have specific streaming needs or international calls, let me know!"
"If you want to know about your current plan, I can look it up and show all its details."
"""

def estimate_data_usage(activities: str) -> str:
    """
    Estimate monthly data usage based on activities.
    Example input: "streaming 2 hours of video daily, browsing 3 hours, video calls 1 hour weekly"
    """
    # Simple heuristic estimation
    total_gb = 0.0
    activities = activities.lower()
    
    if "streaming" in activities:
        # Assume HD streaming ~3GB/hr
        total_gb += 3.0 * 30 * 2 # Mock: 2 hours daily
    if "browsing" in activities:
        # Assume 0.1GB/hr
        total_gb += 0.1 * 30 * 3 # Mock: 3 hours daily
    if "video call" in activities:
        # Assume 1GB/hr
        total_gb += 1.0 * 4 * 1 # Mock: 1 hour weekly
        
    # If no specific keywords found, return a generic estimate or ask for more info
    if total_gb == 0:
        return "Could not estimate usage from description. Please specify hours for streaming, browsing, etc."
        
    return f"Estimated monthly data usage: {total_gb} GB"

def search_service_docs(query: str) -> str:
    """Search service plan documentation for qualitative details (benefits, terms)."""
    try:
        index = load_documents()
        if not index:
            return "Error: Document index not available."
        query_engine = index.as_query_engine()
        response = query_engine.query(query)
        return str(response)
    except Exception as e:
        return f"Error searching docs: {str(e)}"

def create_service_agent():
    """Create and return a LangGraph agent for service recommendations"""
    
    # Create LLM
    llm = ChatOpenAI(model=Config.OPENAI_MODEL_NAME, temperature=0.2)
    
    # Create Tools
    db = get_database()
    sql_tool = QuerySQLDataBaseTool(db=db)
    python_tool = PythonREPLTool()
    
    usage_tool = Tool(
        name="estimate_data_usage",
        func=estimate_data_usage,
        description="Estimate monthly data usage based on activity descriptions."
    )
    
    vector_tool = Tool(
        name="search_service_docs",
        func=search_service_docs,
        description="Search for qualitative plan details, benefits, and terms in the documentation."
    )
    
    tools = [sql_tool, python_tool, usage_tool, vector_tool]
    
    # Create Agent using LangGraph prebuilt
    # messages_modifier acts as the system message
    agent_executor = create_react_agent(
        model=llm,
        tools=tools,
        prompt=SERVICE_RECOMMENDATION_TEMPLATE
    )
    
    return agent_executor

def process_recommendation_query(query: str):
    """Process a service recommendation query using the LangGraph agent"""
    
    agent_executor = create_service_agent()
    
    try:
        # LangGraph invoke takes {"messages": [...]}
        response = agent_executor.invoke({"messages": [("user", query)]})
        # The last message in the state is the AI's final response
        return response["messages"][-1].content
    except Exception as e:
        return f"Error processing recommendation: {e}"

if __name__ == "__main__":
    # Test run
    print("Starting Service Agent Test...")
    print(process_recommendation_query("What is the best plan for a family of 4 with high data usage?"))
