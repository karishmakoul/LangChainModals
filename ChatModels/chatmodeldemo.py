from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
chatModel = ChatOpenAI(model="gpt-4", temperature=0.9)
result = chatModel.invoke("What is the capital of France?")
print(result.content)

