# Project Overview: Lightweight Edge-Optimized Log-Transformer

# 1. Problem Statement & Motivation
Modern distributed systems (like Hadoop or cloud microservices) generate millions of logs per minute. Real-time anomaly detection is critical to preventing cascading system failures. 

Recent academic literature, such as the LogLLM framework, proposes using massive Large Language Models (LLMs)—like LLaMA-3 with 8 billion parameters—to read these logs and detect errors. 

**The Flaw in Existing Solutions:**
Using a massive, autoregressive LLM for log analysis is fundamentally an over-engineered approach. Generative models are built to predict the *next word* in a sequence. Deploying them for a binary "Normal vs. Anomaly" classification task requires complex prompting, heavy quantization (like 4-bit compression just to fit in memory), and large cloud GPU clusters. It introduces severe inference latency, making real-time, edge-node deployment impossible.

# 2. Proposed Architecture & Justification
To solve this, I designed a **Lightweight Edge-Optimized Log-Transformer**. I discarded the generative decoder architecture entirely and utilized an encoder-only model: **DistilBERT**.

## Architecture:
<p>
<img src = "architecture_diagram.png" width=600px>
</p>

* **Task Alignment:** Log anomaly detection is fundamentally a *Sequence Classification* problem, not a text generation problem. DistilBERT terminates in a native linear classification head, outputting a precise binary logit rather than generating text.
* **Bidirectional Context:** Causal models (like LLaMA) only attend to previous tokens. DistilBERT utilizes bidirectional self-attention, meaning it looks at the entire log string simultaneously. It can mathematically map the contextual relationship between a specific Node ID at the beginning of a log and a "timeout" flag at the very end.
* **Compute Efficiency:** DistilBERT operates at roughly 66 million parameters. By distilling the original BERT architecture, it retains 97% of the language understanding capabilities while being 60% faster, eliminating the need for complex quantization.

# 3. Data Pipeline & Mathematical Translation
The model was trained on the HDFS (Hadoop Distributed File System) log dataset. 

**The Translation Process:**
Raw system logs are unstructured strings filled with camelCase variables, IP addresses, and unique IDs. To process this, the architecture uses a sub-word tokenizer.
* **Why Sub-word Tokenization?** Instead of saving every unique IP address as a new word (which would crash the vocabulary size), it breaks complex strings down into smaller roots (e.g., `DataNode` becomes `data` and `##node`). 
* **High-Dimensional Mapping:** These tokens are converted into numerical IDs and mapped into a 768-dimensional continuous vector space. This allows the neural network to calculate the mathematical distance between a "safe" log pattern and a "failing" log pattern.

# 4. Training Methodology
The model was fine-tuned using a commercial-grade NVIDIA T4 GPU.

**Optimization Choices:**
* **Mixed-Precision Training (FP16):** I utilized 16-bit floating-point precision during training. **Reason:** This halves the VRAM requirement and doubles the training throughput without degrading the gradient calculations or final model convergence.
* **Advanced Metrics:** Instead of relying purely on Accuracy (which is easily skewed by imbalanced log data, where 95% of logs are normal), the training loop explicitly optimized and tracked Precision, Recall, and F1-Score to ensure the model was genuinely identifying minority anomalies without false positives.

# 5. Final Deployment & Efficiency Gains
The final phase of the project proved the viability of edge deployment.

**The Final Justification (The Mic Drop):**
The original LogLLM architecture requires approximately 4.2 Gigabytes of memory just to hold its compressed weights. My Edge Log-Transformer requires only ~260 Megabytes of disk space and VRAM. 

This is a **93%+ reduction in footprint**. 

**Conclusion:**
By strictly aligning the neural architecture to the specific nature of the problem, this project achieves high-fidelity anomaly detection that trains in minutes and performs inference in milliseconds. The drastically reduced footprint means this model does not require a cloud connection; it can be deployed completely offline, directly onto the network switches or lightweight edge servers that are generating the logs.
