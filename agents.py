from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser 
from tools import web_search , scrape_url
import os
from dotenv import load_dotenv

load_dotenv()
#model setup
llm=ChatOpenAI(model="meta-llama/llama-3.3-70b-instruct",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0)

#1st agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )
#2nd agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    ) 
#writer's chain
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in research)

Be detailed, factual and professional.
"""),
])

writer_chain=writer_prompt |llm |  StrOutputParser() 

#critic_chain

critic_prompt=ChatPromptTemplate.from_messages([
    
    ("system","You are very sharp and constructive research critic . Be honest and specific ."),
    ("human","""Review the research report below and evaluate it strictly. 
     
    Report:
    {report}
     
    Response  in this exact format:
     
    Score: x/10
     
    Strengths:
     - ...
     - ... 
    Areas to improve:
     - ...
     - ... 
    One line verdict:
     ... """),

]) 

critic_chain=critic_prompt | llm | StrOutputParser()
