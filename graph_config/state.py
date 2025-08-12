from typing import TypedDict, Union, List, Tuple
from langchain_core.agents import AgentAction, AgentFinish

class AgentState(TypedDict):
    input: str
    action: Union[AgentAction, AgentFinish, None]
    steps: List[Tuple[AgentAction, str]]
    chat_history: List