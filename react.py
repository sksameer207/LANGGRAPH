
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
load_dotenv()

@tool
def cesius_to_fareheat(num:float)->float:
    """takes a num value,which is in celsius 
        returns the value in farenheit """
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
        
@tool
def weathersearch()->float:
    "this function get weather temperature of particular city"
    pass


        
tools=[cesius_to_fareheat,weathersearch]
llm=ChatOpenAI(model="",temperature=0).bind_tools(tools)






