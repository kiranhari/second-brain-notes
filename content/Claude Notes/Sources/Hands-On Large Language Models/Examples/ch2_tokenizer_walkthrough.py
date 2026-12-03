"""
Chapter 2 worked example: load Phi-3-mini, inspect its tokenizer's input and output token IDs.
Needs a GPU with >=8GB VRAM. Requires: pip install transformers torch accelerate
shortcut: uses the same model as Chapter 1, only 20 new tokens, to keep this fast to run.
"""
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained(
    "microsoft/Phi-3-mini-4k-instruct",
    device_map="cuda",
    torch_dtype="auto",
    trust_remote_code=True,
)
tokenizer = AutoTokenizer.from_pretrained("microsoft/Phi-3-mini-4k-instruct")

if __name__ == "__main__":
    prompt = "Write an email apologizing to Sarah for the tragic gardening mishap. Explain how it happened.<|assistant|>"
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids.to("cuda")

    print("Input token IDs:", input_ids)
    print("\nInput broken into tokens:")
    for token_id in input_ids[0]:
        print(repr(tokenizer.decode(token_id)))

    generation_output = model.generate(input_ids=input_ids, max_new_tokens=20)
    print("\nFull decoded output:")
    print(tokenizer.decode(generation_output[0]))

    assert generation_output.shape[1] > input_ids.shape[1]
