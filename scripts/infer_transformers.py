"""Standalone inference CLI for merged bfloat16 safetensors via transformers."""
import argparse
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

DEFAULT_MODEL_ID = "AnujKeshari108/ai-guru-samvaad-v10-4"
DEFAULT_SYSTEM_PATH = Path(__file__).resolve().parent.parent / "prompts" / "english_system.txt"


def main():
    parser = argparse.ArgumentParser(description="Run AI Guru Samvaad with Hugging Face transformers.")
    parser.add_argument("--model", default=DEFAULT_MODEL_ID)
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--system-file", default=str(DEFAULT_SYSTEM_PATH))
    parser.add_argument("--max-new-tokens", type=int, default=350)
    parser.add_argument("--temperature", type=float, default=0.32)
    args = parser.parse_args()

    system_prompt = Path(args.system_file).read_text(encoding="utf-8").strip()
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        torch_dtype=torch.bfloat16,
        device_map="auto",
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.prompt},
    ]
    inputs = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors="pt"
    ).to(model.device)

    out = model.generate(
        inputs,
        max_new_tokens=args.max_new_tokens,
        temperature=args.temperature,
        top_p=0.92,
        repetition_penalty=1.15,
        do_sample=True,
    )
    print(tokenizer.decode(out[0][inputs.shape[-1]:], skip_special_tokens=True))


if __name__ == "__main__":
    main()
