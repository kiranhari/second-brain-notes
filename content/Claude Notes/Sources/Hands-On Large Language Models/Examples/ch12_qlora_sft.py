"""
Chapter 12 worked example: QLoRA instruction tuning of TinyLlama.
Needs: pip install transformers peft trl bitsandbytes accelerate datasets
shortcut: trains on a tiny UltraChat slice for a few steps, a correctness check, not a real run.
Needs a CUDA GPU (bitsandbytes 4-bit quantization has no CPU path).
"""
import torch
from datasets import load_dataset
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, TrainingArguments
from trl import SFTTrainer

model_name = "TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T"
template_tokenizer = AutoTokenizer.from_pretrained("TinyLlama/TinyLlama-1.1B-Chat-v1.0")


def format_prompt(example):
    chat = example["messages"]
    return {"text": template_tokenizer.apply_chat_template(chat, tokenize=False)}


dataset = (
    load_dataset("HuggingFaceH4/ultrachat_200k", split="test_sft")
    .shuffle(seed=42)
    .select(range(200))
)
dataset = dataset.map(format_prompt)

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype="float16",
    bnb_4bit_use_double_quant=True,
)

model = AutoModelForCausalLM.from_pretrained(model_name, device_map="auto", quantization_config=bnb_config)
model.config.use_cache = False
model.config.pretraining_tp = 1

tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
tokenizer.pad_token = "<PAD>"
tokenizer.padding_side = "left"

peft_config = LoraConfig(
    lora_alpha=32,
    lora_dropout=0.1,
    r=64,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=["k_proj", "gate_proj", "v_proj", "up_proj", "q_proj", "o_proj", "down_proj"],
)
model = prepare_model_for_kbit_training(model)
model = get_peft_model(model, peft_config)

training_arguments = TrainingArguments(
    output_dir="ch12_qlora_output",
    per_device_train_batch_size=2,
    gradient_accumulation_steps=4,
    optim="paged_adamw_32bit",
    learning_rate=2e-4,
    lr_scheduler_type="cosine",
    max_steps=20,
    logging_steps=5,
    fp16=True,
    gradient_checkpointing=True,
)

if __name__ == "__main__":
    trainer = SFTTrainer(
        model=model,
        train_dataset=dataset,
        dataset_text_field="text",
        tokenizer=tokenizer,
        args=training_arguments,
        max_seq_length=512,
        peft_config=peft_config,
    )
    trainer.train()
    trainer.model.save_pretrained("ch12-tinyllama-qlora")
    assert torch.cuda.is_available()
