"""
Chapter 7 worked example: a LangChain prompt-template chain, plus a windowed
conversation memory, running fully locally with no API key.
Needs: pip install langchain langchain-community transformers torch
shortcut: uses distilgpt2 (CPU-friendly, low quality) in place of the book's Phi-3,
          so the script runs with no GPU. Swap in a real instruct model for real answers.
"""
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferWindowMemory
from langchain.prompts import PromptTemplate
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

generator = pipeline("text-generation", model="distilgpt2", max_new_tokens=30)
llm = HuggingFacePipeline(pipeline=generator)

template = """Current conversation:
{chat_history}
User: {input_prompt}
Assistant:"""
prompt = PromptTemplate(template=template, input_variables=["input_prompt", "chat_history"])

memory = ConversationBufferWindowMemory(k=1, memory_key="chat_history")
chain = LLMChain(prompt=prompt, llm=llm, memory=memory)

if __name__ == "__main__":
    out1 = chain.invoke({"input_prompt": "My name is Maarten. What is 1 + 1?"})
    out2 = chain.invoke({"input_prompt": "What is 3 + 3?"})
    out3 = chain.invoke({"input_prompt": "What did I say my name was?"})

    print("Turn 1:", out1["text"])
    print("Turn 2:", out2["text"])
    print("Turn 3 (name may be dropped, since k=1 keeps only the last turn):", out3["text"])

    assert "Maarten" not in out3["chat_history"], "k=1 window should have dropped the first turn"
