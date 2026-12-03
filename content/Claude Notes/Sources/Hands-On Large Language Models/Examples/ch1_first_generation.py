"""
Chapter 1 worked example: load Phi-3-mini and generate text with a pipeline.
Needs a GPU with >=8GB VRAM (or a free Google Colab T4). Requires: pip install transformers torch accelerate
shortcut: do_sample=False always picks the greedy next token, so output is deterministic; Chapter 6 covers sampling.
"""
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

model = AutoModelForCausalLM.from_pretrained(
    "microsoft/Phi-3-mini-4k-instruct",
    device_map="cuda",
    torch_dtype="auto",
    trust_remote_code=True,
)
tokenizer = AutoTokenizer.from_pretrained("microsoft/Phi-3-mini-4k-instruct")

generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    return_full_text=False,
    max_new_tokens=500,
    do_sample=False,
)

if __name__ == "__main__":
    messages = [{"role": "user", "content": "Create a funny joke about chickens."}]
    output = generator(messages)
    print(output[0]["generated_text"])
    assert isinstance(output[0]["generated_text"], str) and len(output[0]["generated_text"]) > 0
