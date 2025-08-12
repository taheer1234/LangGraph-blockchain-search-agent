from .state import AgentState, AgentFinish
from langgraph.graph import END
from agent_config.tools import tools
from langchain_core.runnables import Runnable

REASON = "reason_node"
ACT = "act_node"

class Nodes():

    def __init__(self, agent: Runnable):
        self.agent = agent

    def reason_node(self, state: AgentState):
        while True:
            try:
                new_action = self.agent.invoke({"input": state["input"], "chat_history": state["chat_history"], "intermediate_steps": []})
                print("\nREASON NODE: ", new_action, "\n")
                return {"action": new_action, "chat_history": state["chat_history"] + [new_action]}
            except:
                pass
        

    def act_node(self, state: AgentState):
        tool_name = state["action"].tool
        tool_input = state["action"].tool_input

        tool_func = None
        for tool in tools:
            if tool.name == tool_name:
                tool_func = tool
                break
        
        if tool_func:
            if isinstance(tool_input, dict):
                response = tool_func.invoke(**tool_input)
            else:
                response = tool_func.invoke(tool_input)
        else:
            print("No such tool!")
        
        print("\nACT NODE: ", response, "\n")
        return {"steps": state["steps"] + [tuple([state["action"], response])], "chat_history": state["chat_history"] + [response]}

    def should_continue(self, state: AgentState):
        print("\nINSIDE SHOULD CONTINUE NODE\n")
        if isinstance(state["action"], AgentFinish):
            while True:
                try:
                    return END
                except:
                    pass
        return ACT