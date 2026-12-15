<center>


<h1 align="center"> :cherries:  Awesome LLM-Driven Kernel Generation  </h1>

<h2 align="center">🔥 <a href="https://arxiv.org/abs/2601.15727">Paper</a> 🔥</h2>

![Selected milestones in LLM-driven kernel generation across four research tracks](./img/kernel-landscape.svg)

</center>

**December 2026 literature update (2026-12-15).** This fork keeps the survey's four
tracks and adds selected work across CUDA, ROCm, Ascend, TPU and Trainium. The
timeline shows representative historical milestones plus the additions below.
Training contributions and reusable corpora from the same paper may appear in
both tracks; they are not separate papers. The Benchmarks track also includes
verification studies, which are identified separately from task suites.
Reported speedups are not comparable across different workloads, shapes,
devices, baselines, or correctness thresholds.

[Original survey figure](./img/1_img.png) · [Timeline and affiliation sources](./data/kernel-landscape.tsv) · [Organization mark sources](./data/organizations.tsv)
· [How to regenerate](./LANDSCAPE.md)

The integration of Large Language Models (LLMs) and agentic systems marks a pivotal shift in high-performance computing, transforming kernel engineering from a labor-intensive, expert-dependent process into a scalable, automated workflow. To provide a systematic perspective on this rapidly evolving field, we summarize the related literature below. Note that the works are organized according to the taxonomy proposed in the survey. We categorized these researches into four main streams:


# 📌 Table of Content (ToC)

- [LLM4Kernel](#LLM4Kernel)
- [Agent4Kernel](#Agent4Kernel)
- [Datasets](#Datasets)
- [Benchmarks](#Benchmarks)



# LLM4Kernel

<center>

![LLMs for Kernel](./img/3_1.png)

</center>

Applying LLMs to kernel synthesis presents universal challenges in correctness and performance-sensitive structuring across diverse programming abstractions. Addressing these complexities, this section reviews the two principal post-training methodologies that dominate current research: supervised fine-tuning and reinforcement learning. 

## SFT

<!-- BEGIN additions:sft -->
- **2026-11** — [KernelMosaic SFT](https://arxiv.org/abs/2611.14604). Fine-tunes a small model on verified CUDA solutions and optimization traces; compare benchmark levels separately.
- **2026-09** — [AMDKernelVault training](https://arxiv.org/abs/2609.12471). Specializes Qwen3-8B with SFT and execution-aware RL on AMD HIP/Triton examples.
<!-- END additions:sft -->

\[06/2025] KernelLLM: Making Kernel Development More Accessible [\[link\]](https://huggingface.co/facebook/KernelLLM)

\[10/2025] ConCuR: Conciseness Makes State-of-the-Art Kernel Generation [\[paper\]](https://arxiv.org/abs/2510.07356)

\[03/2026] InCoder-32B: Code Foundation Model for Industrial Scenarios [\[paper\]](https://arxiv.org/pdf/2603.16790) | [\[code\]](https://github.com/CSJianYang/Industrial-Coder) ![GitHub stars](https://img.shields.io/github/stars/CSJianYang/Industrial-Coder?style=social&cacheSeconds=86400) 

\[04/2026] InCoder-32B-Thinking: Industrial Code World Model for Thinking [\[paper\]](https://arxiv.org/pdf/2604.03144) | [\[code\]](https://github.com/CSJianYang/Industrial-Coder) ![GitHub stars](https://img.shields.io/github/stars/CSJianYang/Industrial-Coder?style=social&cacheSeconds=86400)

\[06/2026] From Tokens to Regions: CUDA-Sensitive Instruction Tuning for GPU Kernel Generation [\[paper\]](https://arxiv.org/abs/2606.16231)

## RL

<!-- BEGIN additions:rl -->
- **2026-11** — [DRTriton v3](https://arxiv.org/abs/2603.21465v3). Large-scale synthetic training data with correctness and timing rewards. First posted in March; the chart marks the November revision.
- **2026-10** — [Ascend Triton RL](https://arxiv.org/abs/2610.23950). Compaction-aware segment-level RL for long tool trajectories on Ascend.
<!-- END additions:rl -->

\[07/2025] AutoTriton: Automatic Triton Programming with Reinforcement Learning in LLMs [\[paper\]](https://arxiv.org/abs/2507.05687) | [\[code\]](https://github.com/AI9Stars/AutoTriton) ![GitHub stars](https://img.shields.io/github/stars/AI9Stars/AutoTriton?style=social&cacheSeconds=86400)

\[07/2025] CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning [\[paper\]](https://arxiv.org/abs/2507.14111) | [\[code\]](https://github.com/deepreinforce-ai/CUDA-L1) ![GitHub stars](https://img.shields.io/github/stars/deepreinforce-ai/CUDA-L1?style=social&cacheSeconds=86400)

\[07/2025] Kevin: Multi-Turn RL for Generating CUDA Kernels [\[paper\]](https://arxiv.org/abs/2507.11948)

\[09/2025] Mastering Sparse CUDA Generation through Pretrained Models and Deep Reinforcement Learning [\[paper\]](https://openreview.net/forum?id=VdLEaGPYWT) | [\[code\]](https://github.com/Wangyaoyuu/SparseRL) ![GitHub stars](https://img.shields.io/github/stars/Wangyaoyuu/SparseRL?style=social&cacheSeconds=86400)

\[10/2025] TritonRL: Training LLMs to Think and Code Triton Without Cheating [\[paper\]](https://arxiv.org/abs/2510.17891)

\[11/2025] QiMeng-Kernel: Macro-Thinking Micro-Coding Paradigm for LLM-Based High-Performance GPU Kernel Generation [\[paper\]](https://arxiv.org/abs/2511.20100) | [\[code\]](https://github.com/QiMeng-IPRC/QiMeng-Kernel) ![GitHub stars](https://img.shields.io/github/stars/QiMeng-IPRC/QiMeng-Kernel?style=social&cacheSeconds=86400)

\[12/2025] CUDA-L2: Surpassing cuBLAS Performance for Matrix Multiplication through Reinforcement Learning [\[paper\]](https://arxiv.org/abs/2512.02551) | [\[code\]](https://github.com/deepreinforce-ai/CUDA-L2) ![GitHub stars](https://img.shields.io/github/stars/deepreinforce-ai/CUDA-L2?style=social&cacheSeconds=86400)

\[01/2026] AscendKernelGen: A Systematic Study of LLM-Based Kernel Generation for Neural Processing Units [\[paper\]](https://arxiv.org/abs/2601.07160) | [\[code\]](https://github.com/weich97/NPUKernelBench) ![GitHub stars](https://img.shields.io/github/stars/weich97/NPUKernelBench?style=social&cacheSeconds=86400)

\[02/2026] Dr. Kernel: Reinforcement Learning Done Right for Triton Kernel Generations [\[paper\]](https://arxiv.org/pdf/2602.05885) | [\[code\]](https://github.com/hkust-nlp/KernelGYM) ![GitHub stars](https://img.shields.io/github/stars/hkust-nlp/KernelGYM?style=social&cacheSeconds=86400) 

\[02/2026] Improving HPC Code Generation Capability of LLMs via Online Reinforcement Learning with Real-Machine Benchmark Rewards [\[paper\]](https://arxiv.org/pdf/2602.12049)

\[02/2026] CUDA Agent: Large-Scale Agentic RL for High-Performance CUDA Kernel Generation [\[paper\]](https://arxiv.org/pdf/2602.24286) | [\[code\]](https://github.com/BytedTsinghua-SIA/CUDA-Agent) ![GitHub stars](https://img.shields.io/github/stars/BytedTsinghua-SIA/CUDA-Agent?style=social&cacheSeconds=86400)
 
\[03/2026] Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization [\[paper\]](https://arxiv.org/abs/2603.28342)

\[06/2026] MusaCoder: Native GPU Kernel Generation with Full-Stack Training on Moore Threads GPU [\[paper\]](https://arxiv.org/abs/2606.04847)

# Agent4Kernel

<center>

![LLM Agents for Kernel](./img/3_2.png)

</center>

While foundational LLMs are often limited to static, one-pass inference, agentic systems introduce an autonomous, closed-loop paradigm characterized by iterative planning, tool use, and feedback-driven refinement. This shift enables scalable, long-horizon optimization beyond the reach of manual or single-pass methods. To systematically evaluate this landscape, we categorize agent-driven advancements into four structural dimensions: learning mechanisms, external memory management, hardware profiling integration, and multi-agent orchestration.

## **Learning Mechanisms**

<!-- BEGIN additions:learning-mechanisms -->
- **2026-11** — [VibeSys megakernels](https://syfi.cs.washington.edu/blog/2026-11-30-megakernels/). Builds correct megakernels before phase-guided optimization on B300, MI350X, and Trainium2; some task/platform pairs regress.
- **2026-09** — [KernelZero](https://arxiv.org/abs/2609.33074). Co-evolves task proposal and kernel coding to generate training examples matched to current capabilities.
<!-- END additions:learning-mechanisms -->

\[02/2025] Automating GPU Kernel Generation with Deepseek-r1 and Inference Time Scaling [\[blog\]](https://developer.nvidia.com/blog/automating-gpu-kernel-generation-with-deepseek-r1-and-inference-time-scaling/)

\[06/2025] GPU Kernel Scientist: An LLM-Driven Framework for Iterative Kernel Optimization [\[paper\]](https://arxiv.org/html/2506.20807v2)

\[09/2025] Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization [\[paper\]](https://arxiv.org/abs/2509.14279) | [\[code\]](https://github.com/SakanaAI/robust-kbench) ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/robust-kbench?style=social&cacheSeconds=86400)

\[10/2025] The FM Agent [\[paper\]](https://arxiv.org/abs/2510.26144) | [\[code\]](https://github.com/baidubce/FM-Agent) ![GitHub stars](https://img.shields.io/github/stars/baidubce/FM-Agent?style=social&cacheSeconds=86400)

\[10/2025] EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models [\[paper\]](https://arxiv.org/abs/2510.03760)

\[10/2025] KernelGen [\[link\]](https://kernelgen.flagos.io/login)\[12/2025] 

\[11/2025] AUTOCOMP: A POWERFUL AND PORTABLE CODE OPTIMIZER FOR TENSOR ACCELERATORS [\[paper\]](https://arxiv.org/pdf/2505.18574) | [\[code\]](https://github.com/ucb-bar/autocomp) ![GitHub stars](https://img.shields.io/github/stars/ucb-bar/autocomp?style=social&cacheSeconds=86400)

\[11/2025] AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization [\[paper\]](https://arxiv.org/pdf/2511.15915) | [\[code\]](https://github.com/zhang677/AccelOpt) ![GitHub stars](https://img.shields.io/github/stars/zhang677/AccelOpt?style=social&cacheSeconds=86400)

\[12/2025] PEAK: A Performance Engineering AI-Assistant for GPU Kernels Powered by Natural Language Transformations [\[paper\]](https://arxiv.org/abs/2512.19018)

\[12/2025] cuPilot: A Strategy-Coordinated Multi-agent Framework for CUDA Kernel Evolution [\[paper\]](https://arxiv.org/pdf/2512.16465)

\[12/2025] GPU Kernel Optimization Beyond Full Builds: An LLM Framework with Minimal Executable Programs [\[paper\]](https://arxiv.org/abs/2512.22147)

\[12/2025] Agentic Operator Generation for ML ASICs [\[paper\]](https://arxiv.org/pdf/2512.10977)

\[01/2026] DiffBench Meets DiffAgent: End-to-End LLM-Driven Diffusion Acceleration Code Generation [\[paper\]](https://arxiv.org/abs/2601.03178)

\[01/2026] MaxCode: A Max-Reward Reinforcement Learning Framework for Automated Code Optimization [\[paper\]](https://arxiv.org/abs/2601.05475)

\[01/2026] AscendCraft: Automatic Ascend NPU Kernel Generation via DSL-Guided Transcompilation [\[paper\]](https://arxiv.org/pdf/2601.22760)

\[02/2026] K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model [\[paper\]](https://arxiv.org/pdf/2602.19128) | [\[code\]](https://github.com/caoshiyi/K-Search) ![GitHub stars](https://img.shields.io/github/stars/caoshiyi/K-Search?style=social&cacheSeconds=86400) 

\[03/2026] AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search [\[paper\]](https://arxiv.org/pdf/2603.21331) | [\[code\]](https://github.com/RightNow-AI/autokernel) ![GitHub stars](https://img.shields.io/github/stars/RightNow-AI/autokernel?style=social&cacheSeconds=86400)

\[03/2026] KERNELFOUNDRY: HARDWARE-AWARE EVOLUTIONARY GPU KERNEL OPTIMIZATION [\[paper\]](https://arxiv.org/pdf/2603.12440)

\[03/2026] AVO: Agentic Variation Operators for Autonomous Evolutionary Search [\[paper\]](https://arxiv.org/pdf/2603.24517)

\[03/2026] AKO: Agentic Kernel Optimization (a harness for existing coding agents) [\[project\]](https://tongminglaic.github.io/AKO/) | [\[code\]](https://github.com/TongmingLAIC/AKO4ALL) ![GitHub stars](https://img.shields.io/github/stars/TongmingLAIC/AKO4ALL?style=social&cacheSeconds=86400)

\[04/2026] CuTeGen: An LLM-Based Agentic Framework for Generation and Optimization of High-Performance GPU Kernels using CuTe [\[paper\]](https://arxiv.org/abs/2604.01489)

\[04/2026] AdaExplore: Failure-Driven Adaptation and DiversityPreserving Search for Efficient Kernel Generation [\[paper\]](https://arxiv.org/pdf/2604.16625) | [\[code\]](https://github.com/StigLidu/AdaExplore) ![GitHub stars](https://img.shields.io/github/stars/StigLidu/AdaExplore?style=social&cacheSeconds=86400)

\[04/2026] FACT: Compositional Kernel Synthesis with a Three-Stage Agentic Workflow [\[paper\]](https://arxiv.org/pdf/2604.26666)

\[05/2026] CuBridge: An LLM-Based Framework for Understanding and Reconstructing High-Performance Attention Kernels [\[paper\]](https://arxiv.org/pdf/2605.05023)

\[05/2026] Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation [\[paper\]](https://arxiv.org/abs/2605.26720)

\[07/2026] NKI-Agent: Domain-Specific Fine-Tuning and Agentic Tool Use for Neuron Kernel Generation [\[paper\]](https://arxiv.org/abs/2607.04395)


## **External Memory / Experience / Skill Management**

<!-- BEGIN additions:external-memory-experience-skill-management -->
- **2026-11** — [CompoundingKernel](https://arxiv.org/abs/2611.19230). Reuses prior search experience across problems; SOL-ExecBench ranks are a dated snapshot, not a current ranking.
<!-- END additions:external-memory-experience-skill-management -->

\[02/2025] The AI CUDA Engineer: Agentic CUDA Kernel Discovery, Optimization and Composition [\[link\]](https://medium.com/@nimritakoul01/the-ai-cuda-engineer-99616536cd50)

\[10/2025] From Large to Small: Transferring CUDA Optimization Expertise via Reasoning Graph [\[paper\] ](https://arxiv.org/pdf/2510.19873)

\[12/2025] KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta [\[paper\]](https://arxiv.org/abs/2512.23236) 

\[02/2026] KERNELBLASTER: CONTINUAL CROSS-TASK CUDA OPTIMIZATION VIA MEMORY-AUGMENTED IN-CONTEXT REINFORCEMENT [\[paper\]](https://arxiv.org/pdf/2602.14293) | [\[code\]](https://github.com/NVlabs/KernelBlaster) ![GitHub stars](https://img.shields.io/github/stars/NVlabs/KernelBlaster?style=social&cacheSeconds=86400)

\[03/2026] Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis [\[paper\]](https://arxiv.org/abs/2603.10846) | [\[project\]](https://evokernel.zhuo.li/)

\[03/2026; revised 12/2026] KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms (earlier version: KernelSkill) [\[v3\]](https://arxiv.org/abs/2603.10085v3) | [\[code\]](https://github.com/0satan0/KernelMem/) ![GitHub stars](https://img.shields.io/github/stars/0satan0/KernelMem?style=social&cacheSeconds=86400)

\[04/2026] ARGUS: Agentic GPU Optimization Guided by Data-Flow Invariants [\[paper\]](https://arxiv.org/pdf/2604.18616)

\[05/2026] Kernel Design Agents [\[code\]](https://github.com/mit-han-lab/kernel-design-agents) ![GitHub stars](https://img.shields.io/github/stars/mit-han-lab/kernel-design-agents?style=social&cacheSeconds=86400)

\[06/2026] daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization [\[paper\]](https://arxiv.org/abs/2606.16497)


## **Hardware Profiling Integration**

<!-- BEGIN additions:hardware-profiling-integration -->
- **2026-12** — [QiMeng-KernelAgent](https://arxiv.org/abs/2612.18369). Connects model-level plans to kernel actions with PlanDSL and analytic performance feedback; evaluated on A800 and H100.
- **2026-11** — [Warpline](https://arxiv.org/abs/2611.04331). Aligns warp-level binary traces with profiler counters to expose bottlenecks to coding agents.
- **2026-09** — [KernelOPT](https://arxiv.org/abs/2609.30059). Targets compiler-generated Triton subkernels and checks dispatch-level and model-level gains; v3 in November.
<!-- END additions:hardware-profiling-integration -->

\[03/2025] **IntelliKit**: LLM-ready profiling and analysis toolkit for AMD GPUs [\[code\]](https://github.com/AMDResearch/intellikit) ![GitHub stars](https://img.shields.io/github/stars/AMDResearch/intellikit?style=social&cacheSeconds=86400)

\[04/2025] QiMeng-GEMM: Automatically Generating High-Performance Matrix Multiplication Code by Exploiting Large Language Models [\[paper\]](https://ojs.aaai.org/index.php/AAAI/article/view/34461)

\[05/2025] QiMeng-TensorOp: Automatically Generating High-Performance Tensor Operators with Hardware Primitives [\[paper\]](https://arxiv.org/abs/2505.06302)

\[06/2025] CUDA-LLM: LLMs Can Write Efficient CUDA Kernels [\[paper\] ](https://arxiv.org/abs/2506.09092)

\[06/2025] IntelliPerf: Profiling-guided LLM framework for iterative GPU kernel optimization on AMD GPUs [\[blog\]](https://github.com/AMDResearch/intelliperf/blob/main/docs/IntelliPerf.md) | [\[code\]](https://github.com/AMDResearch/intelliperf) ![GitHub stars](https://img.shields.io/github/stars/AMDResearch/intelliperf?style=social&cacheSeconds=86400)

\[07/2025] QiMeng-Attention: SOTA Attention Operator is generated by SOTA Attention Algorithm [\[paper\]](https://aclanthology.org/2025.findings-acl.446/)

\[08/2025] SwizzlePerf: Hardware-Aware LLMs for GPU Kernel Performance Optimization [\[paper\]](https://arxiv.org/abs/2508.20258)

\[10/2025] Integrating Performance Tools in Model Reasoning for GPU Kernel Optimization [\[paper\] ](https://arxiv.org/abs/2510.17158)

\[11/2025] KernelBand: Boosting LLM-based Kernel Optimization with a Hierarchical and Hardware-aware Multi-armed Bandit [\[paper\]](https://arxiv.org/abs/2511.18868)

\[11/2025] PRAGMA: A Profiling-Reasoned Multi-Agent Framework for Automatic Kernel Optimization [\[paper\]](https://arxiv.org/abs/2511.06345)

\[12/2025] TritonForge: Profiling-Guided Framework for Automated Triton Kernel Optimization [\[paper\] ](https://arxiv.org/abs/2512.09196)

\[04/2026] cuda-kernel-optimizer [\[code\]](https://github.com/KernelFlow-ops/cuda-optimized-skill) ![GitHub stars](https://img.shields.io/github/stars/KernelFlow-ops/cuda-optimized-skill?style=social&cacheSeconds=86400)

\[05/2026] KEET: Explaining Performance of GPU Kernels Using LLM Agents [\[paper\]](https://arxiv.org/pdf/2605.04467)

\[06/2026] Optimizing CUDA like a Human: Micro-Profiling Tools as Expert Surrogates for LLM-Based GPU Kernel Optimization [\[paper\]](https://arxiv.org/abs/2606.26453)


## **Multi-Agent Orchestration**

<!-- BEGIN additions:multi-agent-orchestration -->
- **2026-09** — [MaxKernel](https://arxiv.org/abs/2609.04523). Google's TPU agent uses Pallas and compiler/hardware feedback; not a CUDA speed comparison.
- **2026-08** — [KernelArc](https://arxiv.org/abs/2608.17071). Parallel strategy agents share conclusions and use a deterministic benchmark guard.
<!-- END additions:multi-agent-orchestration -->

\[06/2025] AKG: Ai-powered automatic kernel generator [\[paper\]](https://arxiv.org/abs/2512.23424) | [\[code\] ](https://github.com/mindspore-ai/akg/tree/master/akg_agents) ![GitHub stars](https://img.shields.io/github/stars/mindspore-ai/akg?style=social&cacheSeconds=86400) 

\[07/2025] Geak: Introducing Triton Kernel AI Agent & Evaluation Benchmarks [\[blog\]](https://rocm.blogs.amd.com/software-tools-optimization/triton-kernel-ai/README.html) | \[[paper\] ](https://arxiv.org/pdf/2507.23194)| [\[code\]](https://github.com/AMD-AGI/GEAK-agent) ![GitHub stars](https://img.shields.io/github/stars/AMD-AGI/GEAK-agent?style=social&cacheSeconds=86400) 

\[09/2025] Astra: A Multi-Agent System for GPU Kernel Performance Optimization [\[paper\]](https://arxiv.org/abs/2509.07506) | [\[code\]](https://github.com/Anjiang-Wei/Astra) ![GitHub stars](https://img.shields.io/github/stars/Anjiang-Wei/Astra?style=social&cacheSeconds=86400)

\[10/2025] STARK: Strategic Team of Agents for Refining Kernels [\[paper\]](https://arxiv.org/pdf/2510.16996)

\[10/2025] CudaForge: An Agent Framework with Hardware Feedback for CUDA Kernel Optimization [\[paper\] ](https://arxiv.org/abs/2511.01884)| [\[code\]](https://github.com/OptimAI-Lab/CudaForge) ![GitHub stars](https://img.shields.io/github/stars/OptimAI-Lab/CudaForge?style=social&cacheSeconds=86400)

\[11/2025] KForge: Program Synthesis for Diverse AI Hardware Accelerators [\[paper\]](https://arxiv.org/abs/2511.13274)

\[11/2025] KernelFalcon: Autonomous GPU Kernel Generation via Deep Agents [\[blog\]](https://pytorch.org/blog/kernelfalcon-autonomous-gpu-kernel-generation-via-deep-agents/)

\[01/2026] A Two-Stage GPU Kernel Tuner Combining Semantic Refactoring and Search-Based Optimization [\[paper\]](https://arxiv.org/pdf/2601.12698)

\[04/2026] Optimas: An Intelligent Analytics-Informed Generative AI Framework for Performance Optimization [\[paper\]](https://arxiv.org/pdf/2604.23892)

\[06/2026] EGG: An Expert-Guided Agent Framework for Kernel Generation [\[paper\]](https://arxiv.org/abs/2606.26758)


# Datasets
High-quality data in this domain is defined not merely by volume, but by its ability to bridge the semantic gap between high-level algorithms and low-level hardware optimizations. In this section, we survey the data landscape and organize resources. The dates listed in the table correspond to the initial release of each github repository. It is important to note that these libraries are under active development, with continuous updates and optimizations following their inception.

## Structured Datasets 

<!-- BEGIN additions:structured-datasets -->
- **2026-11** — [KernelMosaic corpus](https://arxiv.org/abs/2611.14604). CUDA tasks paired with verified solutions and step-by-step generation, repair, and optimization traces.
- **2026-09** — [AMDKernelVault corpus](https://aclanthology.org/2026.findings-emnlp.1493/). ROCm-validated HIP and Triton implementations for AMD CDNA; separate from the paper's training contribution.
<!-- END additions:structured-datasets -->

\[02/2024] **The Stack v2** (HPC Subset) [\[paper\]](https://arxiv.org/abs/2402.19173) | [\[dataset\]](https://huggingface.co/datasets/bigcode/the-stack-v2)

\[06/2024] **HPC-Instruct** A Dataset for HPC Code Optimization [\[paper\]](https://arxiv.org/abs/2406.11921) | [\[dataset\]](https://huggingface.co/datasets/hpcgroup/hpc-instruct)

\[05/2025] **KernelBook** Torch-Triton Aligned Corpus [\[dataset\]](https://huggingface.co/datasets/GPUMODE/KernelBook) | [\[repo\]](https://github.com/gpu-mode/triton-index)

\[02/2025] **KernelBench Samples** Optimization Tasks & Performance Traces [\[dataset\]](https://huggingface.co/datasets/ScalingIntelligence/kernelbench-samples)

## Source Code Repositories

### **Operator and Kernel Libraries**

\[12/2017] **CUTLASS** — CUDA C++ Template Library [\[code\]](https://github.com/NVIDIA/cutlass) ![GitHub stars](https://img.shields.io/github/stars/NVIDIA/cutlass?style=social&cacheSeconds=86400)

\[05/2022] **FlashAttention** — Fast and Memory-Efficient Exact Attention [\[paper\]](https://arxiv.org/abs/2205.14135) | [\[code\]](https://github.com/Dao-AILab/flash-attention) ![GitHub stars](https://img.shields.io/github/stars/Dao-AILab/flash-attention?style=social&cacheSeconds=86400)

\[11/2023] **FlagAttention** — Memory Efficient Attention Operators Implemented in Triton [\[code\]](https://github.com/flagos-ai/FlagAttention) ![GitHub stars](https://img.shields.io/github/stars/flagos-ai/FlagAttention?style=social&cacheSeconds=86400)

\[02/2024] **AoTriton** — AOT-compiled Triton Kernels for AMD ROCm [\[code\]](https://github.com/ROCm/aotriton) ![GitHub stars](https://img.shields.io/github/stars/ROCm/aotriton?style=social&cacheSeconds=86400)  

\[11/2021] **xFormers** — Hackable and Optimized Transformer Building Blocks [\[code\]](https://github.com/facebookresearch/xformers) ![GitHub stars](https://img.shields.io/github/stars/facebookresearch/xformers?style=social&cacheSeconds=86400)  

\[08/2024] **Liger-Kernel** — Efficient Training Kernels for LLMs [\[code\]](https://github.com/linkedin/Liger-Kernel) ![GitHub stars](https://img.shields.io/github/stars/linkedin/Liger-Kernel?style=social&cacheSeconds=86400)

\[04/2024] **FlagGems** — Triton-based Operator Library  [\[code\]](https://github.com/FlagOpen/FlagGems) ![GitHub stars](https://img.shields.io/github/stars/FlagOpen/FlagGems?style=social&cacheSeconds=86400)  

\[09/2022] **Bitsandbytes** — 8-bit Quantization Wrappers for LLMs [\[code\]](https://github.com/bitsandbytes-foundation/bitsandbytes) ![GitHub stars](https://img.shields.io/github/stars/bitsandbytes-foundation/bitsandbytes?style=social&cacheSeconds=86400)  

\[09/2024] **Gemlite** — Triton Kernels for Efficient Low-Bit Matrix Multiplication [\[code\]](https://github.com/dropbox/gemlite) ![GitHub stars](https://img.shields.io/github/stars/dropbox/gemlite?style=social&cacheSeconds=86400)

\[11/2024] **AITER** — AMD operator and kernel library for high-performance AI workloads [\[code\]](https://github.com/ROCm/aiter) ![GitHub stars](https://img.shields.io/github/stars/ROCm/aiter?style=social&cacheSeconds=86400)

\[01/2025] **FlashInfer** — Kernel Library for LLM Serving [\[code\]](https://github.com/flashinfer-ai/flashinfer) ![GitHub stars](https://img.shields.io/github/stars/flashinfer-ai/flashinfer?style=social&cacheSeconds=86400)

\[05/2021] **FBGEMM** — Low-precision High-performance Matrix Multiplication [\[code\]](https://github.com/pytorch/FBGEMM) ![GitHub stars](https://img.shields.io/github/stars/pytorch/FBGEMM?style=social&cacheSeconds=86400)  

\[09/2022] **Transformer Engine** — FP8 Acceleration Library for Transformer Models [\[code\]](https://github.com/NVIDIA/TransformerEngine) ![GitHub stars](https://img.shields.io/github/stars/NVIDIA/TransformerEngine?style=social&cacheSeconds=86400)  

\[09/2025] **DeepGEMM** — clean and efficient FP8 GEMM kernels with fine-grained scaling [\[code\]](https://github.com/deepseek-ai/DeepGEMM) ![GitHub stars](https://img.shields.io/github/stars/deepseek-ai/DeepGEMM?style=social&cacheSeconds=86400)

\[01/2026] **HPC-ops** — High Performance LLM Inference Operator Library [\[code\]](https://github.com/Tencent/hpc-ops) ![GitHub stars](https://img.shields.io/github/stars/Tencent/hpc-ops?style=social&cacheSeconds=86400)

\[04/2026] **Tile Kernels** — A kernel library written in tilelang [\[code\]](https://github.com/deepseek-ai/TileKernels) ![GitHub stars](https://img.shields.io/github/stars/deepseek-ai/TileKernels?style=social&cacheSeconds=86400)

### **Frameworks and System Integration Code**

\[10/2016] **PyTorch (ATen)** — Foundational Tensor Library for C++ and Python [[code\]](https://github.com/pytorch/pytorch) ![GitHub stars](https://img.shields.io/github/stars/pytorch/pytorch?style=social&cacheSeconds=86400)  

\[06/2023] **vLLM** — Easy, Fast, and Cheap LLM Serving [\[paper\]](https://arxiv.org/abs/2309.06180) | [\[code\]](https://github.com/vllm-project/vllm) ![GitHub stars](https://img.shields.io/github/stars/vllm-project/vllm?style=social&cacheSeconds=86400)

\[12/2023] **SGLang** — Structured Generation Language for LLMs [\[code\]](https://github.com/sgl-project/sglang) ![GitHub stars](https://img.shields.io/github/stars/sgl-project/sglang?style=social&cacheSeconds=86400)

\[03/2023] **llama.cpp** — C/C++ Inference Port of LLaMA Models [\[code\]](https://github.com/ggerganov/llama.cpp) ![GitHub stars](https://img.shields.io/github/stars/ggerganov/llama.cpp?style=social&cacheSeconds=86400)  

\[03/2025] **IntelliKit** — LLM-ready profiling and analysis toolkit for AMD GPUs [\[code\]](https://github.com/AMDResearch/intellikit) ![GitHub stars](https://img.shields.io/github/stars/AMDResearch/intellikit?style=social&cacheSeconds=86400)

\[08/2023] **TensorRT-LLM** — TensorRT for LLM Inference [\[code\]](https://github.com/NVIDIA/TensorRT-LLM) ![GitHub stars](https://img.shields.io/github/stars/NVIDIA/TensorRT-LLM?style=social&cacheSeconds=86400)

\[10/2019] **DeepSpeed** — System for Large Scale Model Training [\[paper\]](https://arxiv.org/abs/1910.02054) | [\[code\]](https://github.com/deepspeedai/DeepSpeed) ![GitHub stars](https://img.shields.io/github/stars/deepspeedai/DeepSpeed?style=social&cacheSeconds=86400)

### **Domain-Specific Languages and Emerging Abstractions**

\[07/2019] **Triton** — Open-Source GPU Programming Language [\[paper\]](https://dl.acm.org/doi/10.1145/3315508.3329973) | [\[code\]](https://github.com/triton-lang/triton) ![GitHub stars](https://img.shields.io/github/stars/triton-lang/triton?style=social&cacheSeconds=86400)

\[03/2024] **ThunderKittens** — Tile primitives for CUDA [\[paper\]](https://hazyresearch.stanford.edu/blog/2024-05-12-tk) | [\[code\]](https://github.com/HazyResearch/ThunderKittens) ![GitHub stars](https://img.shields.io/github/stars/HazyResearch/ThunderKittens?style=social&cacheSeconds=86400)

\[04/2024] **TileLang** — Intermediate Language for Tile-based Optimization [\[code\]](https://github.com/tile-ai/tilelang) ![GitHub stars](https://img.shields.io/github/stars/tile-ai/tilelang?style=social&cacheSeconds=86400)

\[06/2024] **tt-metal** — Bare Metal Programming on Tenstorrent [\[code\]](https://github.com/tenstorrent/tt-metal) ![GitHub stars](https://img.shields.io/github/stars/tenstorrent/tt-metal?style=social&cacheSeconds=86400)

\[12/2025] **cuTile** — NVIDIA DSL for Tile-centric Programming [\[docs\]](https://docs.nvidia.com/cuda/cutile-python/)

## Knowledge Bases

### **Documentation & Guides**

\[06/2007] **CUDA C++ Programming Guide** (Initial Release v1.0) [\[docs\]](https://docs.nvidia.com/cuda/cuda-c-programming-guide/)

\[06/2007] **PTX ISA Reference** (Initial Release v1.0) [\[docs\]](https://docs.nvidia.com/cuda/parallel-thread-execution/)

\[05/2020] **NVIDIA Tuning Guides** (Ampere Architecture Launch) [\[docs\]](https://docs.nvidia.com/cuda/ampere-tuning-guide/index.html)

### **Community Indices & Tutorials**

\[01/2024] **GPU-MODE Resource Stream** [\[list\]](https://github.com/gpu-mode/resource-stream)

\[01/2024] **Triton Index** [\[list\]](https://github.com/gpu-mode/triton-index)

\[06/2016] **Awesome-CUDA** [\[list\]](https://github.com/Erkaman/Awesome-CUDA)

\[12/2023] **Awesome-GPU-Engineering** [\[list\]](https://github.com/goabiaryan/awesome-gpu-engineering)

\[05/2023] **LeetCUDA** CUDA Programming Exercises [\[code\]](https://github.com/xlite-dev/LeetCUDA) ![GitHub stars](https://img.shields.io/github/stars/xlite-dev/LeetCUDA?style=social&cacheSeconds=86400)

\[01/2023] **Triton-Puzzles** Puzzles for learning Triton [\[code\]](https://github.com/srush/Triton-Puzzles) ![GitHub stars](https://img.shields.io/github/stars/srush/Triton-Puzzles?style=social&cacheSeconds=86400)

\[01/2011] **Colfax Research** — technical hub dedicated to High-Performance Computing (HPC) and AI [\[link\]](https://research.colfax-intl.com/)

\[09/2018] **Nsight Compute** — GPU Kernel Profiling Guide [\[docs\]](https://docs.nvidia.com/nsight-compute/)

\[07/2024] **CUDA Course** [\[docs\]](https://github.com/Infatoshi/cuda-course)

\[actively maintained] **HGPU** - High performance computing on graphics processing units [\[link\]](https://hgpu.org/)



# Benchmarks

<!-- BEGIN additions:benchmarks -->
- **2026-12** — [KACoBench](https://arxiv.org/abs/2612.05286). Allows changing both algorithm and kernel; tests quality as well as inference performance.
- **2026-12** — [Correct but Unsafe](https://arxiv.org/abs/2612.06798). Defensive evaluation study: distinguishes numerical test success from memory and thread safety.
- **2026-12** — [Beyond Speedups](https://arxiv.org/abs/2612.15895). Evaluation perspective: separate baseline strength, semantic correctness and coverage across shapes.
- **2026-11** — [Omokage](https://arxiv.org/abs/2611.39217). Studies agent optimization trajectories on serial-C-to-CUDA HPC porting tasks; v2 in December.
- **2026-11** — [LARK](https://arxiv.org/abs/2611.02028). Verification method rather than a task corpus: checks functional and memory equivalence against references under exact arithmetic.
- **2026-08** — [RealisticTritonBench](https://arxiv.org/abs/2608.12004). Tests kernels mined from deployed AI frameworks rather than toy operators alone.
- **2026-07** — [KernelGenBench](https://arxiv.org/abs/2607.27231). Common Triton evaluation across operator sources and multiple accelerator families; v3 in September.
- **2026-07** — [Atrex-Bench](https://arxiv.org/abs/2607.14541). Uses real production inference traces rather than uniformly sampling tensor shapes.
- **2026-05** — [JAXBench](https://arxiv.org/abs/2607.20466). Autonomous TPU kernel optimization benchmark with JAX/Pallas workloads. Month follows the arXiv v1 date.
<!-- END additions:benchmarks -->
This section surveys the landscape of kernel generation benchmarking, providing a structured analysis of key evaluation frameworks.

\[01/2024] Can Large Language Models Write Parallel Code? [\[paper\]](https://arxiv.org/abs/2401.12554) | [\[code\]](https://github.com/parallelcodefoundry/ParEval) ![GitHub stars](https://img.shields.io/github/stars/parallelcodefoundry/ParEval?style=social&cacheSeconds=86400)

\[02/2025] KernelBench: Can LLMs Write Efficient GPU Kernels? [\[blog\]](https://scalingintelligence.stanford.edu/blogs/kernelbench/)｜[\[paper\]](https://arxiv.org/abs/2502.10517)｜[\[code\]](https://github.com/ScalingIntelligence/KernelBench) ![GitHub stars](https://img.shields.io/github/stars/ScalingIntelligence/KernelBench?style=social&cacheSeconds=86400)

\[02/2025] TRITONBENCH: Benchmarking Large Language Model Capabilities for Generating Triton Operators [\[paper\]](https://arxiv.org/pdf/2502.14752)｜[\[code\]](https://github.com/thunlp/TritonBench) ![GitHub stars](https://img.shields.io/github/stars/thunlp/TritonBench?style=social&cacheSeconds=86400)

\[07/2025] MultiKernelBench: A Multi-Platform Benchmark for Kernel Generation [\[paper\]](https://www.arxiv.org/pdf/2507.17773)｜[\[code\]](https://github.com/wzzll123/MultiKernelBench) ![GitHub stars](https://img.shields.io/github/stars/wzzll123/MultiKernelBench?style=social&cacheSeconds=86400)

\[07/2025] Geak: Introducing Triton Kernel AI Agent & Evaluation Benchmarks [\[blog\]](https://rocm.blogs.amd.com/software-tools-optimization/triton-kernel-ai/README.html) | [\[paper\] ](https://arxiv.org/pdf/2507.23194)| [\[code\]](https://github.com/AMD-AGI/GEAK-agent) ![GitHub stars](https://img.shields.io/github/stars/AMD-AGI/GEAK-agent?style=social&cacheSeconds=86400)

\[09/2025] Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization [\[paper\]](https://arxiv.org/abs/2509.14279) | [\[code\]](https://github.com/SakanaAI/robust-kbench) ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/robust-kbench?style=social&cacheSeconds=86400)

\[09/2025] BackendBench [\[code\]](https://github.com/meta-pytorch/BackendBench) ![GitHub stars](https://img.shields.io/github/stars/meta-pytorch/BackendBench?style=social&cacheSeconds=86400)

\[10/2025] TritonGym: A Benchmark for Agentic LLM Workflows in Triton GPU Code Generation [\[paper\]](https://openreview.net/forum?id=oaKd1fVgWc)

\[10/2025] From Large to Small: Transferring CUDA Optimization Expertise via Reasoning Graph [\[paper\]](https://arxiv.org/abs/2510.19873)

\[01/2026] FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems [\[paper\]](https://arxiv.org/abs/2601.00227) | [\[blog\]](https://flashinfer.ai/2025/10/21/flashinfer-bench.html) | [\[Competition\]](https://mlsys26.flashinfer.ai/) | [\[code\]](https://github.com/flashinfer-ai/flashinfer-bench) ![GitHub stars](https://img.shields.io/github/stars/flashinfer-ai/flashinfer-bench?style=social&cacheSeconds=86400)

\[02/2026] ISO-Bench: Can Coding Agents Optimize Real-World Inference Workloads? [\[paper\]](https://arxiv.org/pdf/2602.19594) | [\[code\]](https://github.com/Lossfunk/ISO-Bench) ![GitHub stars](https://img.shields.io/github/stars/Lossfunk/ISO-Bench?style=social&cacheSeconds=86400) | [\[project\]](https://ayushnangia.github.io/iso-bench-website/)

\[03/2026] ComputeEval [\[code\]](https://github.com/NVIDIA/compute-eval) ![GitHub stars](https://img.shields.io/github/stars/NVIDIA/compute-eval?style=social&cacheSeconds=86400)

\[03/2026] KernelArena [\[code\]](https://github.com/wafer-ai/kernel-arena) ![GitHub stars](https://img.shields.io/github/stars/wafer-ai/kernel-arena?style=social&cacheSeconds=86400) | [\[project\]](https://www.kernelarena.ai/)

\[03/2026] KernelCraft: Benchmarking for Agentic Close-to-Metal Kernel Generation on Emerging Hardware [\[paper\]](https://arxiv.org/abs/2603.08721)

\[03/2026] SOL-ExecBench: Speed-of-Light Benchmarking for Real-World GPU Kernels Against Hardware Limits [\[paper\]](https://arxiv.org/abs/2603.19173) | [\[project\]](https://research.nvidia.com/benchmarks/sol-execbench)

\[03/2026] CelloAI Benchmarks: Toward Repeatable Evaluation of AI Assistants? [\[paper\]](https://arxiv.org/pdf/2603.01051)

\[03/2026] Making LLMs Optimize Multi-Scenario CUDA Kernels Like Experts [\[paper\]](https://arxiv.org/abs/2603.07169)

\[03/2026] KernelBench-v3 [\[code\]](https://github.com/Infatoshi/KernelBench-v3) ![GitHub stars](https://img.shields.io/github/stars/Infatoshi/KernelBench-v3?style=social&cacheSeconds=86400)

\[03/2026] Standard Kernel Rubric: Evaluating Kernel Generation Systems [\[blog\]](https://standardkernel.com/blog/standard-kernel-rubric/)

\[04/2026] CANN Bench [\[code\]](https://gitcode.com/cann/cann-bench)

\[05/2026] KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels [\[paper\]](https://arxiv.org/pdf/2605.04956) | [\[code\]](https://github.com/BonnieW05/KernelBenchX) ![GitHub stars](https://img.shields.io/github/stars/BonnieW05/KernelBenchX?style=social&cacheSeconds=86400)



***

# Contributing
Given the rapid pace of research in LLM-driven kernel generation, we may have inadvertently overlooked some key papers. Contributions to this repository are highly encouraged! Please feel free to submit a pull request or open an issue to share additions or feedback.


# Citation

An early  long preprint of this work was released on TechRxiv, which reflects an initial and exploratory stage of the survey. The current arXiv manuscript is a substantially improved and condensed revision, incorporating many additional recent works and a more focused and carefully refined presentation. If you find this work useful, please feel free to cite it as:

```bibtex
@misc{yu2026automatedkernelgenerationera,
      title={Towards Automated Kernel Generation in the Era of LLMs}, 
      author={Yang Yu and Peiyu Zang and Chi Hsu Tsai and Haiming Wu and Yixin Shen and Jialing Zhang and Haoyu Wang and Zhiyou Xiao and Jingze Shi and Yuyu Luo and Wentao Zhang and Chunlei Men and Guang Liu and Yonghua Lin},
      year={2026},
      eprint={2601.15727},
      archivePrefix={arXiv},
      primaryClass={cs.LG},
      url={https://arxiv.org/abs/2601.15727}, 
}
