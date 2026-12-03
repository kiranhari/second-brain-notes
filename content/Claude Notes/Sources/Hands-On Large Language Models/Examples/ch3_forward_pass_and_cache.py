"""
Chapter 3 worked example: inspect the forward pass (model body plus LM head) directly,
then compare generation speed with and without the keys-and-values cache.
Needs a GPU with >=8GB VRAM. Requires: pip install transformers torch accelerate
shortcut: times only one run each (not %%timeit averaged), good enough to see the gap, not a benchmark.
"""
import time
from transformers import AutoModelForCausalLM, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("microsoft/Phi-3-mini-4k-instruct")
model = AutoModelForCausalLM.from_pretrained(
    "microsoft/Phi-3-mini-4k-instruct",
    device_map="cuda",
    torch_dtype="auto",
    trust_remote_code=True,
)

if __name__ == "__main__":
    prompt = "The capital of France is"
    input_ids = tokenizer(prompt, return_tensors="pt").input_ids.to("cuda")

    model_output = model.model(input_ids)
    lm_head_output = model.lm_head(model_output[0])
    token_id = lm_head_output[0, -1].argmax(-1)
    print("Next token prediction:", tokenizer.decode(token_id))
    assert tokenizer.decode(token_id).strip() != ""

    long_prompt = "Write a very long email apologizing to Sarah for the tragic gardening mishap. Explain how it happened."
    long_ids = tokenizer(long_prompt, return_tensors="pt").input_ids.to("cuda")

    start = time.time()
    model.generate(input_ids=long_ids, max_new_tokens=100, use_cache=True)
    cached_time = time.time() - start

    start = time.time()
    model.generate(input_ids=long_ids, max_new_tokens=100, use_cache=False)
    uncached_time = time.time() - start

    print(f"With kv cache: {cached_time:.1f}s, without: {uncached_time:.1f}s")
    assert cached_time < uncached_time
