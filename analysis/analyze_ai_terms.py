#!/usr/bin/env python3
"""Analyze AI-related vocabulary in 10128 JD markdown files."""
from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/workspace/job-requirements/companies")
OUT = Path("/workspace/job-requirements-analysis")
OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Canonical AI terms: (canonical_label, category, aliases...)
# Longer / more specific aliases should be listed; matching uses longest-first
# within each term so "大模型 LLM" counts once for 大模型.
# ---------------------------------------------------------------------------
TERMS: list[tuple[str, str, list[str]]] = [
    # ---- 基础模型与架构 ----
    ("大模型/LLM", "基础模型与架构", [
        "Large Language Model", "large language model", "LLMs", "LLM",
        "大语言模型", "语言模型大模型", "大模型",
    ]),
    ("多模态", "基础模型与架构", [
        "multimodal", "Multi-modal", "multi-modal", "MultiModal",
        "多模态大模型", "多模态模型", "多模态",
    ]),
    ("VLM/视觉语言模型", "基础模型与架构", [
        "Vision-Language Model", "Vision Language Model", "视觉语言模型",
        "VLM", "MLLM",
    ]),
    ("Transformer", "基础模型与架构", [
        "Transformers", "Transformer", "transformer架构", "Transformer架构",
    ]),
    ("MoE", "基础模型与架构", [
        "Mixture of Experts", "Mixture-of-Experts", "混合专家", "MoE",
    ]),
    ("扩散模型/Diffusion", "基础模型与架构", [
        "Diffusion Model", "diffusion model", "Stable Diffusion",
        "扩散模型", "Diffusion", "DiT",
    ]),
    ("生成式模型/AIGC", "基础模型与架构", [
        "Generative AI", "generative AI", "AIGC", "生成式AI", "生成式人工智能",
        "生成式模型", "生成式推荐", "生成式检索", "生成式",
    ]),
    ("世界模型", "基础模型与架构", ["World Model", "world model", "世界模型"]),
    ("基座模型/Foundation Model", "基础模型与架构", [
        "Foundation Model", "foundation model", "基座模型", "基础模型",
    ]),
    ("CNN/卷积神经网络", "基础模型与架构", [
        "Convolutional Neural Network", "卷积神经网络", "CNN",
    ]),
    ("RNN/LSTM", "基础模型与架构", ["LSTM", "GRU", "RNN"]),
    ("GAN", "基础模型与架构", ["Generative Adversarial", "生成对抗网络", "GAN"]),
    ("VAE", "基础模型与架构", ["Variational Autoencoder", "变分自编码器", "VAE"]),
    ("Attention/注意力", "基础模型与架构", [
        "Self-Attention", "self-attention", "Cross-Attention", "cross-attention",
        "Multi-Head Attention", "FlashAttention", "Flash Attention",
        "注意力机制", "自注意力",
    ]),
    ("Embedding/表征", "基础模型与架构", [
        "Word Embedding", "sentence embedding", "向量表征", "表征学习",
        "Embedding", "embedding", "向量化",
    ]),
    ("Tokenizer/分词", "基础模型与架构", ["Tokenizer", "tokenizer", "分词器", "分词"]),
    ("Position Encoding", "基础模型与架构", [
        "RoPE", "ALiBi", "positional encoding", "位置编码",
    ]),
    ("LoRA/PEFT", "基础模型与架构", [
        "Parameter-Efficient", "parameter-efficient", "QLoRA", "LoRA", "PEFT",
        "参数高效", "低秩适应",
    ]),
    ("开源模型族", "基础模型与架构", [
        "LLaMA", "Llama", "llama", "Qwen", "DeepSeek", "ChatGLM", "GLM",
        "Baichuan", "Yi-", "Mistral", "Gemma", "Phi-", "InternLM", "书生",
    ]),

    # ---- 训练与对齐 ----
    ("预训练", "训练与对齐", ["Pre-training", "Pretraining", "pre-training", "pretraining", "预训练"]),
    ("SFT/指令微调", "训练与对齐", [
        "Supervised Fine-Tuning", "Supervised Fine Tuning", "Instruction Tuning",
        "instruction tuning", "指令微调", "指令调优", "有监督微调", "SFT",
    ]),
    ("微调/Fine-tuning", "训练与对齐", [
        "Fine-tuning", "Fine Tuning", "finetuning", "fine-tuning", "微调",
    ]),
    ("RLHF", "训练与对齐", [
        "Reinforcement Learning from Human Feedback", "RLHF",
        "人类反馈强化学习",
    ]),
    ("强化学习/RL", "训练与对齐", [
        "Reinforcement Learning", "reinforcement learning", "强化学习",
    ]),
    ("PPO", "训练与对齐", ["Proximal Policy Optimization", "PPO"]),
    ("DPO", "训练与对齐", ["Direct Preference Optimization", "DPO"]),
    ("GRPO", "训练与对齐", ["Group Relative Policy Optimization", "GRPO"]),
    ("偏好对齐/Alignment", "训练与对齐", [
        "Preference Alignment", "preference alignment", "Alignment", "alignment",
        "偏好对齐", "对齐算法", "模型对齐", "人类偏好",
    ]),
    ("奖励模型/RM", "训练与对齐", [
        "Reward Model", "reward model", "奖励模型", "RM模型",
    ]),
    ("知识蒸馏", "训练与对齐", [
        "Knowledge Distillation", "knowledge distillation", "Distillation",
        "模型蒸馏", "知识蒸馏", "蒸馏训练", "推理蒸馏", "蒸馏",
    ]),
    ("Post-Training", "训练与对齐", [
        "Post-Training", "Post Training", "post-training", "后训练",
    ]),
    ("持续学习", "训练与对齐", ["Continual Learning", "持续学习", "终身学习"]),
    ("分布式训练", "训练与对齐", [
        "Distributed Training", "distributed training", "分布式训练",
        "并行训练", "大规模训练",
    ]),
    ("混合精度训练", "训练与对齐", [
        "Mixed Precision", "mixed precision", "AMP", "混合精度", "BF16", "FP16",
    ]),
    ("梯度检查点", "训练与对齐", ["Gradient Checkpointing", "激活重计算", "梯度检查点"]),
    ("数据并行/模型并行", "训练与对齐", [
        "Data Parallel", "Model Parallel", "Pipeline Parallel", "Tensor Parallel",
        "ZeRO", "FSDP", "数据并行", "模型并行", "流水线并行", "张量并行",
    ]),

    # ---- 推理与部署 ----
    ("推理优化/加速", "推理与部署", [
        "Inference Optimization", "inference optimization", "推理加速", "推理优化",
        "推理性能", "推理引擎", "模型推理",
    ]),
    ("量化", "推理与部署", [
        "Quantization", "quantization", "INT8", "INT4", "GPTQ", "AWQ",
        "模型量化", "量化压缩", "量化",
    ]),
    ("剪枝/稀疏", "推理与部署", [
        "Pruning", "pruning", "Sparsity", "sparsity", "模型剪枝", "剪枝", "稀疏化",
    ]),
    ("KV Cache", "推理与部署", ["KV-Cache", "KV Cache", "KVCache", "kv cache", "KV缓存"]),
    ("vLLM", "推理与部署", ["vLLM", "vllm"]),
    ("TensorRT/TRT-LLM", "推理与部署", [
        "TensorRT-LLM", "TensorRT", "TRT-LLM", "trtllm",
    ]),
    ("ONNX", "推理与部署", ["ONNX Runtime", "ONNX"]),
    ("Triton", "推理与部署", ["Triton Inference", "Triton Server", "Triton"]),
    ("投机解码", "推理与部署", [
        "Speculative Decoding", "speculative decoding", "投机采样", "投机解码",
    ]),
    ("批处理/Continuous Batching", "推理与部署", [
        "Continuous Batching", "continuous batching", "动态批处理", "连续批处理",
    ]),
    ("端侧/边缘部署", "推理与部署", [
        "On-device", "on-device", "Edge Deployment", "端侧部署", "端侧推理",
        "端侧", "边缘部署", "移动端部署", "端智能",
    ]),
    ("模型压缩", "推理与部署", ["Model Compression", "model compression", "模型压缩"]),
    ("Serving/模型服务", "推理与部署", [
        "Model Serving", "model serving", "LLM Serving", "模型服务", "推理服务",
        "在线推理",
    ]),

    # ---- Agent 与应用 ----
    ("Agent/智能体", "Agent与应用", [
        "AI Agent", "AI agent", "LLM Agent", "Multi-Agent", "multi-agent",
        "多智能体", "智能体", "Agentic", "agentic", "Agents", "Agent",
        "MultiAgent", "multiagent",
    ]),
    ("RAG", "Agent与应用", [
        "Retrieval-Augmented Generation", "Retrieval Augmented Generation",
        "检索增强生成", "检索增强", "RAG",
    ]),
    ("Function Calling/工具调用", "Agent与应用", [
        "Function Calling", "function calling", "Tool Calling", "tool calling",
        "工具调用", "函数调用", "Tool Use", "tool use",
        "FunctionCalling", "Tool-Calling", "ToolCalling",
    ]),
    ("MCP", "Agent与应用", [
        "Model Context Protocol", "MCP协议", "MCP Server", "MCP",
    ]),
    ("Prompt/提示工程", "Agent与应用", [
        "Prompt Engineering", "prompt engineering", "Context Engineering",
        "提示工程", "提示词工程", "Prompt", "prompt", "提示词",
    ]),
    ("CoT/思维链", "Agent与应用", [
        "Chain-of-Thought", "Chain of Thought", "思维链", "CoT",
    ]),
    ("Workflow/工作流", "Agent与应用", [
        "Agent Workflow", "AI Workflow", "智能工作流", "Agent工作流", "工作流编排",
    ]),
    ("记忆/Memory", "Agent与应用", [
        "Long-term Memory", "Agent Memory", "长期记忆", "记忆机制", "记忆管理",
    ]),
    ("规划/Planning", "Agent与应用", [
        "Task Planning", "Agent Planning", "任务规划", "自主规划", "规划能力",
    ]),
    ("知识库/向量检索", "Agent与应用", [
        "Vector Database", "vector database", "Vector Store", "向量数据库",
        "向量检索", "语义检索", "知识库", "Embedding检索",
    ]),
    ("对话系统/Chatbot", "Agent与应用", [
        "Chatbot", "chatbot", "Conversational AI", "对话系统", "对话机器人",
        "智能对话", "多轮对话",
    ]),
    ("AI应用/落地", "Agent与应用", [
        "AI应用", "大模型应用", "大模型落地", "AI落地", "场景落地", "业务落地",
    ]),

    # ---- 数据与评测 ----
    ("数据标注/合成", "数据与评测", [
        "Data Annotation", "data annotation", "Synthetic Data", "synthetic data",
        "数据标注", "数据合成", "合成数据", "指令数据", "数据构建", "数据构造",
    ]),
    ("数据清洗/治理", "数据与评测", [
        "Data Cleaning", "data cleaning", "数据清洗", "数据治理", "数据质量",
        "数据配比",
    ]),
    ("评测/Benchmark", "数据与评测", [
        "Benchmark", "benchmark", "Evaluation", "evaluation", "模型评测",
        "效果评测", "评测体系", "评测集", "评测", "评估指标",
    ]),
    ("幻觉/Hallucination", "数据与评测", [
        "Hallucination", "hallucination", "幻觉问题", "幻觉",
    ]),
    ("安全对齐/Guardrails", "数据与评测", [
        "Guardrails", "guardrails", "Content Safety", "安全对齐", "内容安全",
        "模型安全", "红队", "Red Teaming",
    ]),
    ("Ablation/消融", "数据与评测", ["Ablation", "ablation", "消融实验", "消融"]),

    # ---- 算法方向 ----
    ("推荐算法", "算法方向", [
        "Recommender System", "Recommendation System", "Recommendation Algorithm",
        "推荐系统", "推荐算法", "推荐模型", "推荐工程",
        "多路召回", "向量召回", "生成式召回", "粗排", "精排", "重排",
        "LLM4Rec", "生成式推荐",
    ]),
    ("搜索算法", "算法方向", [
        "Information Retrieval", "Search Ranking", "搜索算法", "搜索排序",
        "搜索引擎", "搜索推荐", "搜推", "Query理解", "query理解", "查询理解",
    ]),
    ("广告算法", "算法方向", [
        "Computational Advertising", "广告算法", "广告系统", "广告模型",
        "广告推荐", "广告投放", "智能出价", "CTR", "CVR",
    ]),
    ("计算机视觉/CV", "算法方向", [
        "Computer Vision", "computer vision", "计算机视觉", "视觉算法",
        "图像算法", "CV",
    ]),
    ("OCR", "算法方向", ["Optical Character Recognition", "文字识别", "OCR"]),
    ("目标检测/分割", "算法方向", [
        "Object Detection", "Semantic Segmentation", "Instance Segmentation",
        "目标检测", "图像分割", "语义分割", "实例分割",
    ]),
    ("NLP/自然语言处理", "算法方向", [
        "Natural Language Processing", "自然语言处理", "NLP",
    ]),
    ("语音/ASR/TTS", "算法方向", [
        "Speech Recognition", "Text-to-Speech", "Speech Synthesis",
        "语音识别", "语音合成", "语音算法", "语音大模型", "ASR", "TTS",
    ]),
    ("多模态生成/图像生成", "算法方向", [
        "Text-to-Image", "text-to-image", "Image Generation", "Video Generation",
        "文生图", "图生图", "文生视频", "图像生成", "视频生成", "图片生成",
    ]),
    ("数字人", "算法方向", ["Digital Human", "数字人", "虚拟人", "数字员工"]),
    ("知识图谱", "算法方向", ["Knowledge Graph", "knowledge graph", "知识图谱"]),
    ("图算法/GNN", "算法方向", [
        "Graph Neural Network", "GNN", "图神经网络", "图算法", "图模型",
    ]),
    ("机器学习/ML", "算法方向", [
        "Machine Learning", "machine learning", "机器学习", "ML",
    ]),
    ("深度学习/DL", "算法方向", [
        "Deep Learning", "deep learning", "深度学习", "DNN", "神经网络",
    ]),
    ("数据挖掘", "算法方向", ["Data Mining", "data mining", "数据挖掘"]),
    ("因果推断", "算法方向", ["Causal Inference", "因果推断", "因果推理"]),
    ("时序/预测", "算法方向", [
        "Time Series", "time series", "时序预测", "时序模型", "预测算法",
    ]),
    ("风控算法", "算法方向", ["Risk Control", "风控算法", "风险控制", "反欺诈"]),
    ("SLAM/三维", "算法方向", [
        "SLAM", "NeRF", "3D Reconstruction", "三维重建", "点云", "三维视觉",
    ]),

    # ---- 工程与基础设施 ----
    ("GPU/加速卡", "工程与基础设施", [
        "NVIDIA", "CUDA Core", "GPU集群", "GPU", "加速卡", "显卡", "算力",
    ]),
    ("CUDA", "工程与基础设施", ["CUDA", "cuDNN", "NCCL"]),
    ("训练集群/调度", "工程与基础设施", [
        "Training Cluster", "Job Scheduler", "训练集群", "任务调度", "资源调度",
        "集群调度", "弹性训练",
    ]),
    ("AI平台/MLOps", "工程与基础设施", [
        "MLOps", "LLMOps", "AI平台", "机器学习平台", "算法平台", "训练平台",
        "模型平台", "AI工程", "AI Infra", "AIInfra", "ML Infra", "LLM Infra",
    ]),
    ("Feature Store/特征", "工程与基础设施", [
        "Feature Store", "feature store", "特征平台", "特征工程", "特征存储",
    ]),
    ("Kubernetes/容器", "工程与基础设施", [
        "Kubernetes", "K8s", "k8s", "容器化", "Docker",
    ]),
    ("分布式系统", "工程与基础设施", [
        "Distributed System", "分布式系统", "分布式存储", "分布式计算",
    ]),
    ("监控/可观测", "工程与基础设施", [
        "Observability", "可观测性", "模型监控", "训练监控", "推理监控",
    ]),
    ("高性能计算/HPC", "工程与基础设施", [
        "High Performance Computing", "HPC", "高性能计算", "高性能",
    ]),
    ("异构计算", "工程与基础设施", [
        "Heterogeneous Computing", "异构计算", "NPU", "TPU", "昇腾", "昆仑芯",
    ]),
    ("存储/Checkpoint", "工程与基础设施", [
        "Checkpoint", "checkpoint", "断点续训", "模型存储", "检查点",
    ]),

    # ---- 工具与框架 ----
    ("PyTorch", "工具与框架", ["PyTorch", "pytorch"]),
    ("TensorFlow", "工具与框架", ["TensorFlow", "tensorflow", "TF2", "Keras"]),
    ("Megatron", "工具与框架", ["Megatron-LM", "Megatron", "megatron"]),
    ("DeepSpeed", "工具与框架", ["DeepSpeed", "deepspeed"]),
    ("Hugging Face/Transformers库", "工具与框架", [
        "Hugging Face", "HuggingFace", "huggingface", "transformers库",
    ]),
    ("LangChain/LlamaIndex", "工具与框架", [
        "LangChain", "langchain", "LlamaIndex", "llamaindex", "LangGraph",
    ]),
    ("JAX/Flax", "工具与框架", ["JAX", "Flax", "jax"]),
    ("MindSpore", "工具与框架", ["MindSpore", "mindspore", "昇思"]),
    ("PaddlePaddle", "工具与框架", ["PaddlePaddle", "Paddle", "飞桨"]),
    ("Ray", "工具与框架", ["Ray Train", "Ray Serve", "Ray"]),  # Ray 单独匹配时依赖词边界
    ("Spark/大数据", "工具与框架", ["Apache Spark", "Spark", "Flink", "Hive", "Hadoop"]),
    ("Python", "工具与框架", ["Python", "python"]),
    ("C++/高性能语言", "工具与框架", ["C++", "CPP", "Rust"]),
    ("OpenCV", "工具与框架", ["OpenCV", "opencv"]),
    ("scikit-learn/XGBoost", "工具与框架", [
        "scikit-learn", "sklearn", "XGBoost", "LightGBM", "CatBoost", "GBDT",
    ]),
    ("FlashAttention", "基础模型与架构", [
        "FlashAttention", "Flash Attention", "flash-attn",
    ]),
    ("MLA/GQA", "基础模型与架构", [
        "Multi-head Latent Attention", "Grouped Query Attention",
        "Grouped-Query Attention", "GQA", "MLA",
    ]),
    ("SGLang", "推理与部署", ["SGLang", "sglang"]),
]

# Words that are too broad — track but mark
BROAD_TERMS = {"AI", "人工智能", "算法", "模型"}

# Extra discovery patterns (Chinese AI compounds / English tech tokens)
DISCOVERY_CN = re.compile(
    r"(?:大模型|多模态|智能体|预训练|微调|蒸馏|量化|推理加速|向量数据库|"
    r"知识图谱|强化学习|深度学习|机器学习|计算机视觉|自然语言|"
    r"语音识别|语音合成|推荐系统|搜索算法|广告算法|生成式|"
    r"扩散模型|注意力机制|特征工程|模型压缩|模型服务|"
    r"提示工程|检索增强|函数调用|工具调用|指令微调|"
    r"偏好对齐|人类反馈|混合专家|世界模型|数字人|文生图|文生视频|"
    r"端侧部署|异构计算|算力调度|训练平台|推理引擎)"
)
DISCOVERY_EN = re.compile(
    r"\b(?:LLM|VLM|MLLM|MoE|RLHF|SFT|DPO|PPO|GRPO|RAG|AIGC|ASR|TTS|"
    r"CUDA|GPU|NPU|TPU|LoRA|QLoRA|PEFT|KV-?Cache|vLLM|TensorRT|"
    r"DeepSpeed|Megatron|PyTorch|TensorFlow|LangChain|LlamaIndex|"
    r"Transformer|Diffusion|Embedding|Tokenizer|Benchmark|"
    r"MLOps|LLMOps|Agentic|Chatbot|ONNX|Triton|FSDP|ZeRO|"
    r"FlashAttention|GroupedQuery|GQA|MLA|RoPE|ALiBi|"
    r"Speculative|Quantization|Distillation|Alignment|"
    r"Multi-?Agent|Function-?Calling|Tool-?Calling|MCP|"
    r"Prompt(?:ing|s)?|CoT|Chain-of-Thought|Foundation-?Model|"
    r"NeRF|SLAM|GNN|OCR|CNN|RNN|LSTM|GAN|VAE|DNN|"
    r"CTR|CVR|GBDT|XGBoost|LightGBM|"
    r"HuggingFace|Hugging\s*Face|OpenCV|scikit-learn|sklearn|"
    r"Kubernetes|K8s|Spark|Flink|Ray|JAX|MindSpore|PaddlePaddle|"
    r"LLaMA|Llama|Qwen|ChatGLM|Mistral|InternLM|DeepSeek)\b",
    re.I,
)


def extract_body(text: str) -> str:
    """Keep title, job name line, and 岗位职责/任职要求/加分项; drop other metadata."""
    lines = text.splitlines()
    keep: list[str] = []
    in_section = False
    for i, line in enumerate(lines):
        if i == 0 and line.startswith("#"):
            keep.append(line)
            continue
        if line.startswith("- 岗位名称："):
            keep.append(line)
            continue
        if line.startswith("## "):
            title = line[3:].strip()
            if title in ("岗位职责", "任职要求", "加分项"):
                in_section = True
                keep.append(line)
            else:
                in_section = False
            continue
        if in_section:
            # skip pure "未提供"
            if line.strip() == "未提供":
                continue
            keep.append(line)
    return "\n".join(keep)


def build_term_regexes():
    """Per canonical term: one regex of all aliases, longest first; also track alias lengths."""
    compiled = []
    for label, cat, aliases in TERMS:
        # dedupe aliases preserving order, sort by length desc for alternation
        seen = set()
        uniq = []
        for a in aliases:
            if a not in seen:
                seen.add(a)
                uniq.append(a)
        uniq.sort(key=len, reverse=True)
        parts = []
        for a in uniq:
            if re.search(r"[A-Za-z]", a) and not re.search(r"[\u4e00-\u9fff]", a):
                # English-ish: word boundary when alphanumeric edges
                esc = re.escape(a)
                # allow flexible hyphen/space for some
                parts.append(rf"(?<![A-Za-z0-9]){esc}(?![A-Za-z0-9])")
            else:
                parts.append(re.escape(a))
        rx = re.compile("|".join(parts), re.IGNORECASE)
        compiled.append((label, cat, rx, uniq))
    return compiled


def count_nonoverlapping(text: str, rx: re.Pattern) -> int:
    return sum(1 for _ in rx.finditer(text))


def main():
    files = sorted(ROOT.glob("*/*.md"))
    print(f"Scanning {len(files)} JD files...", flush=True)
    term_rx = build_term_regexes()

    tf = Counter()
    df = Counter()
    cat_of = {label: cat for label, cat, *_ in [(t[0], t[1]) for t in TERMS]}
    # also store from TERMS
    cat_of = {label: cat for label, cat, _ in TERMS}

    discovery_tf = Counter()
    discovery_df = Counter()
    broad_tf = Counter()
    broad_df = Counter()

    # broad patterns
    broad_rx = {
        "AI": re.compile(r"(?<![A-Za-z0-9])AI(?![A-Za-z0-9])", re.I),
        "人工智能": re.compile(r"人工智能"),
        "算法": re.compile(r"算法"),
        "模型": re.compile(r"模型"),
    }

    n_docs = 0
    empty_body = 0

    for i, path in enumerate(files):
        raw = path.read_text(encoding="utf-8", errors="replace")
        body = extract_body(raw)
        if not body.strip():
            empty_body += 1
            continue
        n_docs += 1
        # lowercase copy for english; keep original for chinese
        # Our regexes already use IGNORECASE for english parts

        seen_terms = set()
        for label, cat, rx, _aliases in term_rx:
            hits = count_nonoverlapping(body, rx)
            if hits:
                tf[label] += hits
                df[label] += 1
                seen_terms.add(label)

        # discovery
        found_d = set()
        for m in DISCOVERY_CN.finditer(body):
            w = m.group(0)
            discovery_tf[w] += 1
            found_d.add(w)
        for m in DISCOVERY_EN.finditer(body):
            w = m.group(0)
            # normalize case for english
            key = w if re.search(r"[\u4e00-\u9fff]", w) else w.upper() if w.isupper() or len(w) <= 5 else w
            # better: canonical case
            key = w
            discovery_tf[key] += 1
            found_d.add(key)
        for w in found_d:
            discovery_df[w] += 1

        for b, rx in broad_rx.items():
            hits = count_nonoverlapping(body, rx)
            if hits:
                broad_tf[b] += hits
                broad_df[b] += 1

        if (i + 1) % 2000 == 0:
            print(f"  ... {i+1}/{len(files)}", flush=True)

    print(f"Done. docs_with_body={n_docs}, empty={empty_body}", flush=True)

    # Build results
    rows = []
    for label, cat, _ in TERMS:
        rows.append({
            "term": label,
            "category": cat,
            "tf": tf.get(label, 0),
            "df": df.get(label, 0),
            "df_pct": round(100.0 * df.get(label, 0) / n_docs, 2) if n_docs else 0,
        })
    rows.sort(key=lambda r: (-r["df"], -r["tf"], r["term"]))

    # Find discovery terms not well covered
    covered_aliases = set()
    for label, cat, aliases in TERMS:
        for a in aliases:
            covered_aliases.add(a.lower())
            covered_aliases.add(a)

    novel = []
    for w, c in discovery_tf.most_common(200):
        if w.lower() in {a.lower() for a in covered_aliases}:
            continue
        # check if substring of a labeled term already
        novel.append({"term": w, "tf": c, "df": discovery_df[w]})

    result = {
        "corpus": {
            "total_files": len(files),
            "docs_scanned": n_docs,
            "empty_body": empty_body,
            "collected_date": "2026-12-06",
            "timezone": "America/New_York",
            "scope": "companies/*/*.md; 岗位名称+职责+任职要求+加分项; 排除 URL/采集日期等元数据",
        },
        "broad": [
            {"term": b, "tf": broad_tf[b], "df": broad_df[b]}
            for b in ["AI", "人工智能", "算法", "模型"]
        ],
        "terms": rows,
        "discovery_top": [
            {"term": w, "tf": discovery_tf[w], "df": discovery_df[w]}
            for w, _ in discovery_tf.most_common(100)
        ],
        "novel_candidates": novel[:50],
        "categories": {},
    }

    by_cat = defaultdict(list)
    for r in rows:
        if r["df"] > 0:
            by_cat[r["category"]].append(r)
    for cat, items in by_cat.items():
        items.sort(key=lambda r: (-r["df"], -r["tf"]))
        result["categories"][cat] = items

    out_json = OUT / "ai_terms_stats.json"
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    # CSV
    with (OUT / "ai_terms_freq.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["term", "category", "tf", "df", "df_pct"])
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {out_json}")
    print(f"Top 25 by DF:")
    for r in rows[:25]:
        print(f"  {r['df']:5d} df | {r['tf']:6d} tf | {r['category']} | {r['term']}")
    print("\nBroad:")
    for b in result["broad"]:
        print(f"  {b}")
    print("\nNovel candidates (sample):")
    for n in novel[:20]:
        print(f"  {n}")


if __name__ == "__main__":
    main()
