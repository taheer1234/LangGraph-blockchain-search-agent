from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

model = ChatGroq(model="qwen/qwen3-32b", temperature=0.6, reasoning_effort="none")