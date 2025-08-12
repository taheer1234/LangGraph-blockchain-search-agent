from langgraph.graph import StateGraph
from .nodes import Nodes

REASON = "reason_node"
ACT = "act_node"

class Workflow():
    
    def __init__(self, nodes: Nodes):
        self.nodes = nodes

    def compile(self, state):
        
        node = self.nodes
        graph_builder = StateGraph(state)

        graph_builder.add_node(REASON, node.reason_node)
        graph_builder.add_node(ACT, node.act_node)

        graph_builder.add_conditional_edges(REASON, node.should_continue)
        graph_builder.add_edge(ACT, REASON)

        graph_builder.set_entry_point(REASON)

        return graph_builder.compile()