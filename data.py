"""Open LLM Models Directory — curated registry.

A catalog of open-weight large language models (downloadable weights) — base,
instruct/chat, reasoning, code, multimodal, and mixture-of-experts families.
Entries are public models catalogued with links — no weights are vendored here.

Each entry records: model/family name, organization, category, parameter sizes
released, max context window, license, modality, and links (usually the Hugging
Face collection or org page). Numbers reflect public model cards / announcements
at time of writing and may evolve — verify against the source. Curation is
best-effort and community-correctable via PRs; if a spec is uncertain, it is
omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    general = "general"
    reasoning = "reasoning"
    code = "code"
    multimodal = "multimodal"
    moe = "moe"
    small = "small"

    @property
    def label(self) -> str:
        return {
            "general": "General Chat / Instruct",
            "reasoning": "Reasoning",
            "code": "Code",
            "multimodal": "Multimodal (Vision/Audio)",
            "moe": "Mixture-of-Experts",
            "small": "Small / On-Device",
        }[self.value]


@dataclass(frozen=True)
class Model:
    name: str
    org: str
    category: Category
    sizes: str                # released parameter sizes, e.g. "8B, 70B, 405B"
    max_context: str          # e.g. "128K", "1M" (string to allow units)
    license: str
    modality: str = "text"    # text | text+vision | text+audio | text+vision+audio
    repo: str = ""            # HF collection/org or GitHub
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public open-weight LLMs (links only; no weights vendored).
# ---------------------------------------------------------------------------
MODELS: list[Model] = [
    # --- General chat / instruct ---
    Model("Llama 3.1", "Meta", Category.general, "8B, 70B, 405B", "128K", "Llama 3.1 Community",
          repo="https://huggingface.co/collections/meta-llama/llama-31",
          note="Widely-used open family; 405B is among the largest open dense models.",
          tags=("llama", "dense")),
    Model("Llama 3.3 70B", "Meta", Category.general, "70B", "128K", "Llama 3.3 Community",
          repo="https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct",
          note="70B tuned to rival the earlier 405B on many tasks.", tags=("llama",)),
    Model("Qwen2.5", "Alibaba", Category.general, "0.5B–72B", "128K", "Apache-2.0 (most sizes)",
          repo="https://huggingface.co/collections/Qwen/qwen25",
          note="Broad size range; strong multilingual + instruction following.",
          tags=("qwen", "multilingual")),
    Model("Mistral Small 3", "Mistral AI", Category.general, "24B", "32K", "Apache-2.0",
          repo="https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501",
          note="Efficient 24B competitive with larger models.", tags=("mistral",)),
    Model("Gemma 2", "Google", Category.general, "2B, 9B, 27B", "8K", "Gemma",
          repo="https://huggingface.co/collections/google/gemma-2",
          note="Strong small/mid open models from Google DeepMind.", tags=("gemma",)),
    Model("Command R+", "Cohere", Category.general, "104B", "128K", "CC-BY-NC-4.0",
          repo="https://huggingface.co/CohereForAI/c4ai-command-r-plus",
          note="RAG/tool-use focused; non-commercial weights.", tags=("rag", "tools")),
    Model("Yi 1.5", "01.AI", Category.general, "6B, 9B, 34B", "4K–32K", "Apache-2.0",
          repo="https://huggingface.co/collections/01-ai/yi-15",
          note="Bilingual (EN/ZH) general models.", tags=("yi", "bilingual")),
    Model("Falcon 2", "TII", Category.general, "11B", "8K", "Apache-2.0 (TII Falcon 2)",
          repo="https://huggingface.co/tiiuae/falcon-11B",
          note="UAE TII open model; 11B with a vision-language variant.", tags=("falcon",)),
    Model("OLMo 2", "Allen AI (AI2)", Category.general, "7B, 13B", "4K", "Apache-2.0",
          repo="https://huggingface.co/collections/allenai/olmo-2",
          note="Fully open: weights, data, and training code.", tags=("fully-open", "reproducible")),

    # --- Reasoning ---
    Model("DeepSeek-R1", "DeepSeek", Category.reasoning, "671B (MoE) + distills 1.5B–70B", "128K", "MIT",
          repo="https://huggingface.co/deepseek-ai/DeepSeek-R1",
          note="Open reasoning model with RL training; permissive MIT license + distilled variants.",
          tags=("reasoning", "rl", "distill")),
    Model("QwQ 32B", "Alibaba", Category.reasoning, "32B", "32K", "Apache-2.0",
          repo="https://huggingface.co/Qwen/QwQ-32B",
          note="Dense reasoning model competitive with much larger ones.", tags=("reasoning",)),

    # --- Code ---
    Model("Qwen2.5-Coder", "Alibaba", Category.code, "0.5B–32B", "128K", "Apache-2.0 (most sizes)",
          repo="https://huggingface.co/collections/Qwen/qwen25-coder",
          note="Strong open code models across sizes; FIM support.", tags=("code", "fim")),
    Model("DeepSeek-Coder-V2", "DeepSeek", Category.code, "16B, 236B (MoE)", "128K", "DeepSeek License",
          repo="https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Instruct",
          note="MoE code model rivaling closed models on coding benchmarks.", tags=("code", "moe")),
    Model("Codestral", "Mistral AI", Category.code, "22B", "32K", "Mistral Non-Production",
          repo="https://huggingface.co/mistralai/Codestral-22B-v0.1",
          note="Code model with FIM; non-production license.", tags=("code", "fim")),
    Model("StarCoder2", "BigCode", Category.code, "3B, 7B, 15B", "16K", "BigCode OpenRAIL-M",
          repo="https://huggingface.co/bigcode/starcoder2-15b",
          note="Trained on The Stack v2; permissive responsible-AI license.", tags=("code", "the-stack")),

    # --- Multimodal ---
    Model("Llama 3.2 Vision", "Meta", Category.multimodal, "11B, 90B", "128K", "Llama 3.2 Community",
          modality="text+vision",
          repo="https://huggingface.co/collections/meta-llama/llama-32",
          note="Vision-language variants of Llama 3.2.", tags=("vision",)),
    Model("Qwen2.5-VL", "Alibaba", Category.multimodal, "3B, 7B, 72B", "32K+", "Apache-2.0 / Qwen",
          modality="text+vision",
          repo="https://huggingface.co/collections/Qwen/qwen25-vl",
          note="Strong open vision-language models incl. document/video.", tags=("vision", "document")),
    Model("Pixtral", "Mistral AI", Category.multimodal, "12B", "128K", "Apache-2.0",
          modality="text+vision",
          repo="https://huggingface.co/mistralai/Pixtral-12B-2409",
          note="Apache-2.0 vision-language model.", tags=("vision",)),
    Model("Molmo", "Allen AI (AI2)", Category.multimodal, "1B, 7B, 72B", "4K", "Apache-2.0",
          modality="text+vision",
          repo="https://huggingface.co/collections/allenai/molmo",
          note="Open VLMs with strong pointing/grounding.", tags=("vision", "grounding")),
    Model("Qwen2-Audio", "Alibaba", Category.multimodal, "7B", "8K", "Apache-2.0",
          modality="text+audio",
          repo="https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct",
          note="Audio-understanding chat model.", tags=("audio",)),

    # --- Mixture-of-Experts ---
    Model("Mixtral 8x7B", "Mistral AI", Category.moe, "47B (8x7B, ~13B active)", "32K", "Apache-2.0",
          repo="https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1",
          note="Popular sparse MoE; strong quality at lower active params.", tags=("moe",)),
    Model("Mixtral 8x22B", "Mistral AI", Category.moe, "141B (8x22B, ~39B active)", "64K", "Apache-2.0",
          repo="https://huggingface.co/mistralai/Mixtral-8x22B-Instruct-v0.1",
          note="Larger Apache-2.0 MoE.", tags=("moe",)),
    Model("DeepSeek-V3", "DeepSeek", Category.moe, "671B (37B active)", "128K", "DeepSeek License",
          repo="https://huggingface.co/deepseek-ai/DeepSeek-V3",
          note="Large MoE rivaling closed frontier models; efficient inference.", tags=("moe", "frontier")),
    Model("Qwen2.5-Max / Qwen MoE", "Alibaba", Category.moe, "A14B (57B-A14B)", "32K", "Apache-2.0",
          repo="https://huggingface.co/Qwen/Qwen2-57B-A14B-Instruct",
          note="Sparse MoE with ~14B active parameters.", tags=("moe",)),
    Model("Grok-1", "xAI", Category.moe, "314B (MoE)", "8K", "Apache-2.0",
          repo="https://github.com/xai-org/grok-1",
          note="xAI released base weights of the 314B MoE.", tags=("moe", "base")),
    Model("DBRX", "Databricks", Category.moe, "132B (36B active)", "32K", "Databricks Open Model",
          repo="https://huggingface.co/databricks/dbrx-instruct",
          note="Fine-grained MoE (16 experts, 4 active).", tags=("moe",)),

    # --- Small / on-device ---
    Model("Phi-4", "Microsoft", Category.small, "14B", "16K", "MIT",
          repo="https://huggingface.co/microsoft/phi-4",
          note="Data-quality-focused small model; strong reasoning for size.", tags=("phi", "synthetic-data")),
    Model("Phi-3.5-mini", "Microsoft", Category.small, "3.8B", "128K", "MIT",
          repo="https://huggingface.co/microsoft/Phi-3.5-mini-instruct",
          note="Long-context small model.", tags=("phi", "long-context")),
    Model("Gemma 2 2B", "Google", Category.small, "2B", "8K", "Gemma",
          repo="https://huggingface.co/google/gemma-2-2b-it",
          note="Capable 2B for on-device/edge.", tags=("gemma", "edge")),
    Model("SmolLM2", "Hugging Face", Category.small, "135M, 360M, 1.7B", "8K", "Apache-2.0",
          repo="https://huggingface.co/collections/HuggingFaceTB/smollm2",
          note="Tiny fully-open models for edge.", tags=("tiny", "edge", "fully-open")),
    Model("Qwen2.5 0.5B/1.5B", "Alibaba", Category.small, "0.5B, 1.5B", "32K", "Apache-2.0",
          repo="https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct",
          note="Strong sub-2B instruct models.", tags=("tiny", "qwen")),
    Model("Llama 3.2 1B/3B", "Meta", Category.small, "1B, 3B", "128K", "Llama 3.2 Community",
          repo="https://huggingface.co/collections/meta-llama/llama-32",
          note="Edge-oriented small Llamas with long context.", tags=("edge", "llama")),
]
