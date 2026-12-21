# Model Card — AI Guru Samvaad (`v10.4`)

## 1. Model Summary

| Field | Value |
| :--- | :--- |
| **Model Name** | AI Guru Samvaad `v10.4` |
| **Base Model** | `google/gemma-4-e4b-it` (`unsloth/gemma-4-e4b-it-bnb-4bit`) |
| **Architecture** | `Gemma4ForConditionalGeneration` |
| **Safetensors Repo** | [AnujKeshari108/ai-guru-samvaad-v10-4](https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4) (`9.30 GB`) |
| **GGUF Repo** | [AnujKeshari108/ai-guru-samvaad-v10-4-GGUF](https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4-GGUF) (`Q8_0`: `8.03 GB` / `Q4_K_M`: `5.34 GB`) |
| **Languages** | Devanagari Hindi (primary), Devotional English, Sanskrit citations |
| **Context Length** | Training `4096` · Recommended inference `2048–4096` |
| **License** | Weights: **Gemma Terms of Use** · Code/Docs: **MIT** |

---

## 2. Intended Use & Persona

- **Domain:** Devotional satsang Q&A, inner calm, selfless duty (*Nishkam Karma*), *Naam Jap*, and classical scripture reflection.
- **Tone:** Warm, fatherly, calm, and compassionate — inspired by *Ekantik Vartalap* discourses.
- **Out-of-Scope:** Not a substitute for medical, psychiatric, legal, or financial counsel. Guardrailed away from writing source code or answering secular technical/math tasks.

---

## 3. Training Details

- **Method:** 4-bit QLoRA Supervised Fine-Tuning (SFT) using Unsloth + TRL `SFTTrainer`, then merged to `bfloat16` safetensors and quantized with `llama.cpp`.
- **LoRA Config:** `r = 16`, `lora_alpha = 16`, `lora_dropout = 0`, `bias = "none"` across `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`.
- **Optimization:** `learning_rate = 2e-4`, cosine schedule, `warmup_ratio = 0.05`, `optim = adamw_8bit`, `weight_decay = 0.01`, `per_device_train_batch_size = 2`, `gradient_accumulation_steps = 4`, `max_seq_length = 4096`.
- **Dataset:** Curated bilingual satsang Q&A pairs built from public discourse transcripts via a 4-agent CrewAI pipeline (`segmenter → question_refiner → discourse_extractor → critic`).

See [`configs/training_config.yaml`](configs/training_config.yaml) and [`scripts/train_gemma4.py`](scripts/train_gemma4.py).

---

## 4. Recommended Generation Parameters

| Parameter | Default | Range | Purpose |
| :--- | :---: | :---: | :--- |
| `temperature` | `0.32` | `0.30 – 0.40` | Consistent, calm spiritual tone |
| `repeat_penalty` | `1.15` | `1.12 – 1.22` | Prevents greeting/refrain repetition |
| `top_p` | `0.92` | `0.90 – 0.95` | Balanced phrasing |
| `top_k` | `40` | `20 – 50` | Avoids off-tone token drift |
| `max_tokens` | `400` | `120 – 1100` | Voice (`120–150`), Chat (`400`), Deep (`1100`) |
| **Stop tokens** | `["<end_of_turn>", "<start_of_turn>"]` | — | Clean turn termination |

---

## 5. Prompt Template

```text
<start_of_turn>system
{SYSTEM_PROMPT}<end_of_turn>
<start_of_turn>user
{USER_QUERY}<end_of_turn>
<start_of_turn>model
```

System prompts are available in [`prompts/`](prompts/).

---

## 6. Limitations & Recommendations

- **Citation accuracy:** Standalone generation can occasionally alter exact Sanskrit phrasing or verse numbers. Pair with a retrieval-augmented generation (RAG) layer when verbatim scripture citations are required.
- **Cultural sensitivity:** Responses reflect devotional Vaishnava philosophy and should be presented transparently as an independent AI educational tool.
