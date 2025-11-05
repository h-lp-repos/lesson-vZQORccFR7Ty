# Solutions for Video 4 Exercises

1. Refactoring steps:
   - Identify retrieval and generation functions.
   - Map retrieval to Index abstraction.
   - Map generation to LLMChain with a PromptTemplate.
   - Combine components into a unified Chain or Agent pipeline.
   - Test and measure performance.

2. Sample snippet:

```python
from langchain import LLMChain, PromptTemplate
# Before: manual function
# After: LLMChain abstraction
prompt = PromptTemplate(input_variables=["question"], template="{question}")
chain = LLMChain(llm=OpenAI(temperature=0), prompt=prompt)
response = chain.run({"question": "How to refactor?"})
print(response)
```
