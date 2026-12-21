# 🕉️ samvaad-gemma4-finetuned

**Custom supervised fine-tuned LLM (Gemma 4 E4B-IT) with QLoRA (`r=16`) on curated Hindi–English satsang Q&A pairs — exported to GGUF (`Q8_0` & `Q4_K_M`) for Ollama, `llama.cpp`, and Transformers.**

Powering **[Samvaad AI](https://github.com/Cdbrain108/samvaad-ai)** — includes training scripts, quantization & serving helpers, Ollama Modelfiles, system prompts, and the full Model Card.

[![GGUF Model](https://img.shields.io/badge/Hugging%20Face-GGUF%20(Q4%20%26%20Q8)-ff6f00?style=for-the-badge&logo=huggingface)](https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4-GGUF)
[![Merged Weights](https://img.shields.io/badge/Hugging%20Face-bfloat16%20Safetensors-ffd21e?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4)
[![Live App](https://img.shields.io/badge/Live%20Demo-Samvaad%20AI-10B981?style=for-the-badge)](https://cdbrain108.github.io/samvaad-ai/)
[![License](https://img.shields.io/badge/Code-MIT-blue?style=for-the-badge)](LICENSE)

> **Independent, non-commercial educational release.** Inspired by the public satsang discourses (*Ekantik Vartalap*) of **Pujya Sant Shri Hit Premanand Govind Sharan Ji Maharaj** (Vrindavan). Not affiliated with any ashram or trust.

---

## 📦 Released Model Artifacts

| Repository | File | Format | Size | Best For |
| :--- | :--- | :---: | :---: | :--- |
| [ai-guru-samvaad-v10-4-GGUF](https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4-GGUF) | `ai-guru-v10-4-Q8_0.gguf` | `Q8_0` | **8.03 GB** (7.48 GiB) | Highest Devanagari & Sanskrit fidelity |
| [ai-guru-samvaad-v10-4-GGUF](https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4-GGUF) | `ai-guru-v10-4-Q4_K_M.gguf` | `Q4_K_M` | **5.34 GB** (4.97 GiB) | Fast CPU / laptop inference |
| [ai-guru-samvaad-v10-4](https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4) | `model.safetensors` | `bfloat16` | **9.30 GB** | GPU inference, further LoRA tuning, research |

---

## 🚀 Quick Start

### 1. Download a GGUF Release

```bash
pip install -U huggingface_hub
huggingface-cli download AnujKeshari108/ai-guru-samvaad-v10-4-GGUF ai-guru-v10-4-Q8_0.gguf --local-dir ./models
```

### 2. Run with Ollama

```bash
ollama create samvaad-q8 -f Modelfile.q8
ollama run samvaad-q8 "महाराज जी, नाम जप में मन नहीं लगता, क्या करें?"
```

*(For lower RAM usage, download `ai-guru-v10-4-Q4_K_M.gguf` and use `Modelfile.q4`.)*

### 3. Run with `llama.cpp` Server (OpenAI-Compatible API)

```bash
bash scripts/serve_llamacpp.sh models/ai-guru-v10-4-Q8_0.gguf
```

### 4. Run in Python

```bash
# GGUF (CPU / GPU via llama-cpp-python)
python scripts/infer_llamacpp.py --model models/ai-guru-v10-4-Q8_0.gguf --prompt "महाराज जी, मन बहुत अशांत रहता है, क्या करें?"

# Merged bfloat16 safetensors (GPU via transformers)
python scripts/infer_transformers.py --prompt "How can I calm my mind before exams?"
```

---

## 🏋️ Training & Quantization Pipeline

```mermaid
flowchart LR
    D["Curated Bilingual<br/>Satsang Q&A Pairs"] --> T["4-bit QLoRA SFT<br/>scripts/train_gemma4.py<br/>(r=16, α=16, lr=2e-4)"]
    B["google/gemma-4-e4b-it"] --> T
    T --> M["Merged bfloat16<br/>Safetensors (9.30 GB)"]
    M --> Q8["GGUF Q8_0 (8.03 GB)"]
    M --> Q4["GGUF Q4_K_M (5.34 GB)"]
```

- **Training script:** [`scripts/train_gemma4.py`](scripts/train_gemma4.py)
- **Hyperparameters:** [`configs/training_config.yaml`](configs/training_config.yaml)
- **GGUF conversion:** [`scripts/convert_to_gguf.sh`](scripts/convert_to_gguf.sh)
- **Full Model Card:** [`MODEL_CARD.md`](MODEL_CARD.md)

---

## 📁 Repository Layout

```text
samvaad-gemma4-finetuned/
├── README.md
├── MODEL_CARD.md                    # Complete model card & specs
├── Modelfile.q8                     # Ollama Modelfile (Q8_0)
├── Modelfile.q4                     # Ollama Modelfile (Q4_K_M)
├── configs/
│   └── training_config.yaml         # LoRA & SFT hyperparameters
├── prompts/
│   ├── hindi_system.txt             # Devanagari Hindi system prompt
│   ├── english_system.txt           # Devotional English system prompt
│   └── voice_lean_system.txt        # Low-latency voice prompt
├── scripts/
│   ├── train_gemma4.py              # Unsloth 4-bit QLoRA SFT script
│   ├── infer_llamacpp.py            # GGUF Python inference CLI
│   ├── infer_transformers.py        # Transformers bfloat16 inference CLI
│   ├── serve_llamacpp.sh            # OpenAI-compatible llama-server launcher
│   └── convert_to_gguf.sh           # Safetensors → GGUF Q8_0 / Q4_K_M
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

## ⚠️ Important Notes

- **Pair with RAG for verbatim shlokas:** Standalone weights can occasionally misquote exact verse numbers. In [Samvaad AI](https://github.com/Cdbrain108/samvaad-ai), this model is paired with a Qdrant scripture retriever so citations are verified from source text.
- **Safety:** Not a substitute for medical, psychiatric, or legal advice.
- **Licensing:** Scripts, prompts, and documentation in this repo are **MIT licensed**. The model weights on Hugging Face inherit the **Gemma Terms of Use**.
