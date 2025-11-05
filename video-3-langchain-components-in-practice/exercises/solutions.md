# Solutions for Video 3 Exercises

```python
from langchain import OpenAI, PromptTemplate, LLMChain
from langchain.indexes import SimpleVectorIndex

# Instantiate chain
llm = OpenAI(temperature=0)
prompt = PromptTemplate(input_variables=["query"], template="{query}")
chain = LLMChain(llm=llm, prompt=prompt)
print(chain.run({"query": "Define orchestration framework"}))

# Similarity search
docs = ["Doc about orchestration frameworks."]
index = SimpleVectorIndex(docs)
print(index.similarity_search("orchestration frameworks"))
```
