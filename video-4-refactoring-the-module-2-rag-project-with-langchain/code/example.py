from langchain import OpenAI, PromptTemplate, LLMChain
from langchain.indexes import SimpleVectorIndex
from langchain.agents import Tools, initialize_agent, AgentType

def main():
    # Step 1: Setup existing retrieval and generation logic
    llm = OpenAI(temperature=0)
    prompt = PromptTemplate(input_variables=["question"], template="{question}")
    chain = LLMChain(llm=llm, prompt=prompt)
    docs = ["Legacy document content."]
    index = SimpleVectorIndex(docs)
    # Step 2: Refactored pipeline using LangChain abstractions
    result = chain.run({"question": "Explain how this works."})
    retrieved = index.similarity_search("LangChain abstraction mapping")
    print("Refactored result:", result)
    print("Retrieved docs:", retrieved)

if __name__ == "__main__":
    main()
