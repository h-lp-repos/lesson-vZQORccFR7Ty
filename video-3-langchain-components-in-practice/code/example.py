from langchain import OpenAI, PromptTemplate, LLMChain
from langchain.indexes import SimpleVectorIndex
from langchain.agents import load_tools, initialize_agent, AgentType

def main():
    # Example LLM instantiation
    llm = OpenAI(temperature=0)
    prompt = PromptTemplate(input_variables=["query"], template="{query}")
    chain = LLMChain(llm=llm, prompt=prompt)
    docs = ["Document 1 about AI.", "Document 2 about LangChain."]
    index = SimpleVectorIndex(docs)
    tools = load_tools(["serpapi"], llm=llm)
    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)
    query = "What is LangChain?"
    print("Chain result:", chain.run({"query": query}))
    print("Index results:", index.similarity_search(query))
    print("Agent response:", agent.run(query))

if __name__ == "__main__":
    main()
