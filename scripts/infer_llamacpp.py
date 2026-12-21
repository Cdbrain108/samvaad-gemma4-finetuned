"""Standalone inference CLI for AI Guru Samvaad GGUF models using llama-cpp-python."""
import argparse
from pathlib import Path
from llama_cpp import Llama

DEFAULT_SYSTEM_PATH = Path(__file__).resolve().parent.parent / "prompts" / "hindi_system.txt"


def main():
    parser = argparse.ArgumentParser(description="Run AI Guru Samvaad GGUF inference.")
    parser.add_argument("--model", required=True, help="Path to .gguf model file")
    parser.add_argument("--prompt", required=True, help="User question")
    parser.add_argument("--system-file", default=str(DEFAULT_SYSTEM_PATH), help="Path to system prompt file")
    parser.add_argument("--max-tokens", type=int, default=400)
    parser.add_argument("--temperature", type=float, default=0.32)
    parser.add_argument("--repeat-penalty", type=float, default=1.15)
    parser.add_argument("--n-ctx", type=int, default=2048)
    parser.add_argument("--n-threads", type=int, default=4)
    args = parser.parse_args()

    system_prompt = Path(args.system_file).read_text(encoding="utf-8").strip()
    llm = Llama(
        model_path=args.model,
        n_ctx=args.n_ctx,
        n_threads=args.n_threads,
        verbose=False,
    )

    formatted = (
        f"<start_of_turn>system\n{system_prompt}<end_of_turn>\n"
        f"<start_of_turn>user\n{args.prompt}<end_of_turn>\n"
        f"<start_of_turn>model\n"
    )
    out = llm(
        formatted,
        max_tokens=args.max_tokens,
        temperature=args.temperature,
        top_p=0.92,
        top_k=40,
        repeat_penalty=args.repeat_penalty,
        stop=["<end_of_turn>", "<start_of_turn>"],
    )
    print(out["choices"][0]["text"].strip())


if __name__ == "__main__":
    main()
