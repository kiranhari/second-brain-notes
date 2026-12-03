"""
Chapter 6 worked example: plain instruction, zero-shot chain-of-thought,
one-shot in-context learning, and a temperature comparison, on one small local model.
Needs: pip install transformers torch accelerate
shortcut: uses a tiny CPU-friendly model (distilgpt2) so the script runs with no GPU.
          Swap in microsoft/Phi-3-mini-4k-instruct, as the book does, for real answer quality.
"""
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

model_id = "distilgpt2"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id)
generator = pipeline("text-generation", model=model, tokenizer=tokenizer, max_new_tokens=40)

plain_prompt = "The cafeteria had 23 apples. If they used 20 to make lunch and bought 6 more, how many apples do they have?"
cot_prompt = plain_prompt + " Let's think step-by-step."
one_shot_prompt = (
    "A 'Gigamuru' is a type of Japanese musical instrument. An example sentence using the word Gigamuru is: "
    "I have a Gigamuru that my uncle gave me as a gift.\n"
    "To 'screeg' something is to swing a sword at it. An example sentence using the word screeg is:"
)

if __name__ == "__main__":
    plain_out = generator(plain_prompt, do_sample=False)[0]["generated_text"]
    cot_out = generator(cot_prompt, do_sample=False)[0]["generated_text"]
    one_shot_out = generator(one_shot_prompt, do_sample=False)[0]["generated_text"]
    low_temp = generator(plain_prompt, do_sample=True, temperature=0.2)[0]["generated_text"]
    high_temp = generator(plain_prompt, do_sample=True, temperature=1.2)[0]["generated_text"]

    print("Plain instruction:", plain_out)
    print("Zero-shot chain-of-thought:", cot_out)
    print("One-shot in-context learning:", one_shot_out)
    print("Low temperature:", low_temp)
    print("High temperature:", high_temp)

    assert all(len(o) > 0 for o in (plain_out, cot_out, one_shot_out, low_temp, high_temp))
