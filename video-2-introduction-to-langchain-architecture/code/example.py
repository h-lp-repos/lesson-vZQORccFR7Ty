from langchain import LLMChain, PromptTemplate
from langchain.llms import OpenAI

def main():
    llm = OpenAI(temperature=0.7)
    prompt = PromptTemplate(input_variables=["topic"], template="Explain the concept of {topic} in simple terms.")
    chain = LLMChain(llm=llm, prompt=prompt)
    result = chain.run({"topic": "orchestration frameworks"})
    print(result)

if __name__ == "__main__":
    main()
