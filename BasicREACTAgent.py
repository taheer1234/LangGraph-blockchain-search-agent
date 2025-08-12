from agent_config.model import model
from agent_config.tools import tools
from agent_config.prompt import prompt
from langchain.agents import create_react_agent
from graph_config.graph_builder import Workflow
from graph_config.state import AgentState
from graph_config.nodes import Nodes

chat_history = []

agent = create_react_agent(llm=model, prompt=prompt, tools=tools)

nodes = Nodes(agent=agent)

graph = Workflow(nodes=nodes)

graph = graph.compile(AgentState)

while True:
    query = input("What blockchain/cryptocurrency related info would you like to know? ")
    if query.lower() == "exit":
        break
    response = graph.invoke({"input": query, "action": None, "steps": [], "chat_history": chat_history})
    print("\nAI: ", response["action"].return_values["output"], "\n")