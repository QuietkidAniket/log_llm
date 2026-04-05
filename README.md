# Lightweight Edge-Optimized Log-Transformer for System Anomaly Detection

## 1. Abstract
The rapid expansion of distributed systems necessitates real-time, highly accurate log anomaly detection. While recent literature (e.g., the LogLLM framework) proposes utilizing massive, multi-billion parameter Large Language Models (LLMs) such as LLaMA-3 for this task, such architectures introduce severe VRAM overhead and unacceptable inference latency for edge-node deployment. This project proposes a compute-efficient alternative: a Lightweight Log-Transformer. By leveraging an encoder-only architecture natively suited for sequence classification, this model achieves robust anomaly detection while reducing the parameter footprint by over 99%, enabling millisecond inference on standard commercial hardware.
aniketkundu12072004@Anikets-MacBook-Air log_llm % source env/bin/activate
(env) aniketkundu12072004@Anikets-MacBook-Air log_llm % clear
  1 # Lightweight Edge-Optimized Log-Transformer for System Anomaly Detection
  2
  3 ## 1. Abstract
  4 The rapid expansion of distributed systems necessitates real-time, highly accurate log anomaly d    etection. While recent literature (e.g., the LogLLM framework) proposes utilizing massive, multi    -billion parameter Large Language Models (LLMs) such as LLaMA-3 for this task, such architecture    s introduce severe VRAM overhead and unacceptable inference latency for edge-node deployment. Th    is project proposes a compute-efficient alternative: a Lightweight Log-Transformer. By leveragin    g an enaniketkundu12072004@Anikets-MacBook-Air log_llm % source env/bin/activate
(env) aniketkundu12072004@Anikets-MacBook-Air log_llm % clear
  1 # Lightweight Edge-Optimized Log-Transformer for System Anomaly Detection
  2
  3 ## 1. Abstract
  4 The rapid expansion of distributed systems necessitates real-time, highly accurate log anomaly d    etection. While recent literature (e.g., the LogLLM framework) proposes utilizing massive, multi    -billion parameter Large Language Models (LLMs) such as LLaMA-3 for this task, such architecture    s introduce severe VRAM overhead and unacceptable inference latency for edge-node deployment. Th    is project proposes a compute-efficient alternative: a Lightweight Log-Transformer. By leveragin    g an encoder-only architecture natively suited for sequence classification, this model achieves     robust anomaly detection while reducing the parameter footprint by over 99%, enabling millisecon    d inference on standard commercial hardware.
  5 aniketkundu12072004@Anikets-MacBook-Air log_llm % source env/bin/activate
  6 (env) aniketkundu12072004@Anikets-MacBook-Air log_llm % clear
  7   1 # Lightweight Edge-Optimized Log-Transformer for System Anomaly Detection
  8   2
  9   3 ## 1. Abstract
 10   4 The rapid expansion of distributed systems necessitates real-time, highly accurate log anoma    ly d    etection. While recent literature (e.g., the LogLLM framework) proposes utilizing massiv    e, multi    -billion parameter Large Language Models (LLMs) such as LLaMA-3 for this task, such     architecture    s introduce severe VRAM overhead and unacceptable inference latency for edge-nod    e deployment. Th    is project proposes a compute-efficient alternative: a Lightweight Log-Trans    former. By leveragin    g an encoder-only architecture natively suited for sequence classificati    on, this model achieves     robust anomaly detection while reducing the parameter footprint by o    ver 99%, enabling millisecon    d inference on standard commercial hardware.
 11   5
 12   6 ## 2. Architectural Paradigm Shift
 13   7 The original LogLLM framework relies on a causal, decoder-only architecture combined with a     BERT     feature extractor and a linear projector, operating under 4-bit quantization to fit wit    hin memo    ry constraints.
 14   8
 15   9 This project argues that generative, auto-regressive models are fundamentally over-engineere    d fo    r binary classification tasks. Instead, this implementation utilizes **DistilBERT**, a d    istilled     version of the BERT (Bidirectional Encoder Representations from Transformers) archi    tecture.
 16  10 * **Bidirectional Context:** Unlike causal models that only attend to previous tokens, the e    ncod    er-only architecture attends to the entire log sequence simultaneously, capturing comple    x depend    encies between system components and error codes.
 17  11 * **Native Classification:** The architecture terminates in a sequence classification head,     elim    inating the need for complex linear projectors or next-token generation logic.
 18  12 * **Compute Efficiency:aniketkundu12072004@Anikets-MacBook-Air log_llm % source env/bin/acti    vate
README.md                                                                         10,511         Top
coder-only architecture natively suited for sequence classification, this model achieves     robust anomaly detection while reducing the parameter footprint by over 99%, enabling millisecon    d inference on standard commercial hardware.
  5
  6 ## 2. Architectural Paradigm Shift
  7 The original LogLLM framework relies on a causal, decoder-only architecture combined with a BERT     feature extractor and a linear projector, operating under 4-bit quantization to fit within memo    ry constraints.
  8
  9 This project argues that generative, auto-regressive models are fundamentally over-engineered fo    r binary classification tasks. Instead, this implementation utilizes **DistilBERT**, a distilled     version of the BERT (Bidirectional Encoder Representations from Transformers) architecture.
 10 * **Bidirectional Context:** Unlike causal models that only attend to previous tokens, the encod    er-only architecture attends to the entire log sequence simultaneously, capturing complex depend    encies between system components and error codes.
 11 * **Native Classification:** The architecture terminates in a sequence classification head, elim    inating the need for complex linear projectors or next-token generation logic.
 12 * **Compute Efficiency:aniketkundu12072004@Anikets-MacBook-Air log_llm % source env/bin/activate
(env) aniketkundu12072004@Anikets-MacBook-Air log_llm % clear
  1 # Lightweight Edge-Optimized Log-Transformer for System Anomaly Detection
  2
  3 ## 1. Abstract
  4 The rapid expansion of distributed systems necessitates real-time, highly accurate log anomaly d    etection. While recent literature (e.g., the LogLLM framework) proposes utilizing massive, multi    -billion parameter Large Language Models (LLMs) such as LLaMA-3 for this task, such architecture    s introduce severe VRAM overhead and unacceptable inference latency for edge-node deployment. Th    is project proposes a compute-efficient alternative: a Lightweight Log-Transformer. By leveragin    g an encoder-only architecture natively suited for sequence classification, this model achieves     robust anomaly detection while reducing the parameter footprint by over 99%, enabling millisecon    d inference on standard commercial hardware.
  5 aniketkundu12072004@Anikets-MacBook-Air log_llm % source env/bin/activate
  6 (env) aniketkundu12072004@Anikets-MacBook-Air log_llm % clear
  7   1 # Lightweight Edge-Optimized Log-Transformer for System Anomaly Detection
  8   2
  9   3 ## 1. Abstract
 10   4 The rapid expansion of distributed systems necessitates real-time, highly accurate log anoma    ly d    etection. While recent literature (e.g., the LogLLM framework) proposes utilizing massiv    e, multi    -billion parameter Large Language Models (LLMs) such as LLaMA-3 for this task, such     architecture    s introduce severe VRAM overhead and unacceptable inference latency for edge-nod    e deployment. Th    is project proposes a compute-efficient alternative: a Lightweight Log-Trans    former. By leveragin    g an encoder-only architecture natively suited for sequence classificati    on, this model achieves     robust anomaly detection while reducing the parameter footprint by o    ver 99%, enabling millisecon    d inference on standard commercial hardware.
 11   5
 12   6 ## 2. Architectural Paradigm Shift
 13   7 The original LogLLM framework relies on a causal, decoder-only architecture combined with a     BERT     feature extractor and a linear projector, operating under 4-bit quantization to fit wit    hin memo    ry constraints.
 14   8
 15   9 This project argues that generative, auto-regressive models are fundamentally over-engineere    d fo    r binary classification tasks. Instead, this implementation utilizes **DistilBERT**, a d    istilled     version of the BERT (Bidirectional Encoder Representations from Transformers) archi    tecture.
 16  10 * **Bidirectional Context:** Unlike causal models that only attend to previous tokens, the e    ncod    er-only architecture attends to the entire log sequence simultaneously, capturing comple    x depend    encies between system components and error codes.
 17  11 * **Native Classification:** The architecture terminates in a sequence classification head,     elim    inating the need for complex linear projectors or next-token generation logic.
 18  12 * **Compute Efficiency:* Operating at roughly 66 million parameters, the model processes log    s n    atively without requiring quantization, drastically improving inference throughput.
 INSERT  README.md           markdown  utf-8[!EOL][unix]  874 words 31% ㏑:18/57☰℅:28  ☲ [32]tra…
-- INSERT --* Operating at roughly 66 million parameters, the model processes logs n    atively without requiring quantization, drastically improving inference throughput.
 13
 14 ## 3. Model Architecture
 15
 16
 17 The model processes raw, unstructured log strings through a sub-word tokenizer, mapping them to     dense vector embeddings. These embeddings pass through six transformer encoder layers, utilizing     multi-head self-attention to weigh the contextual importance of each token (e.g., associating a    n IP address with a subsequent "timeout" flag). The final hidden state of the `[CLS]` token is p    assed through a linear classifier to output a binary logit representing the system state.
 18
 19 <img src="architecture_diagram.png" alt="Alt text here" width="500"/>
 20
 21 ## 4. Dataset and Methodology
    @
 NORMAL  README.md             markdown  utf-8[!EOL][unix]  492 words 15% ㏑:5/32☰℅:1  ☲ [7]trai…
"README.md" [noeol] 32L, 3805B
## 2. Architectural Paradigm Shift
The original LogLLM framework relies on a causal, decoder-only architecture combined with a BERT feature extractor and a linear projector, operating under 4-bit quantization to fit within memory constraints. 

This project argues that generative, auto-regressive models are fundamentally over-engineered for binary classification tasks. Instead, this implementation utilizes **DistilBERT**, a distilled version of the BERT (Bidirectional Encoder Representations from Transformers) architecture. 
* **Bidirectional Context:** Unlike causal models that only attend to previous tokens, the encoder-only architecture attends to the entire log sequence simultaneously, capturing complex dependencies between system components and error codes.
* **Native Classification:** The architecture terminates in a sequence classification head, eliminating the need for complex linear projectors or next-token generation logic.
* **Compute Efficiency:** Operating at roughly 66 million parameters, the model processes logs natively without requiring quantization, drastically improving inference throughput.

## 3. Model Architecture


The model processes raw, unstructured log strings through a sub-word tokenizer, mapping them to dense vector embeddings. These embeddings pass through six transformer encoder layers, utilizing multi-head self-attention to weigh the contextual importance of each token (e.g., associating an IP address with a subsequent "timeout" flag). The final hidden state of the `[CLS]` token is passed through a linear classifier to output a binary logit representing the system state.

<img src="architecture_diagram.png" alt="Alt text here" width="500"/>

## 4. Dataset and Methodology
The model was fine-tuned using real-world system logs from the **HDFS (Hadoop Distributed File System)** dataset. 

* **Preprocessing:** Logs were extracted and tokenized with a maximum sequence length of 128 to accommodate standard system messages while preserving memory.
* **Labeling Heuristics:** For this rapid-deployment iteration, a heuristic-based binary labeling system was utilized to flag anomalous conditions (0 = Normal, 1 = Anomaly). 
* **Training Hardware:** Fine-tuning was executed utilizing mixed-precision (FP16) training on an NVIDIA T4 GPU, achieving convergence in a fraction of the time required by standard LLMs.

## 5. Live Inference Demonstration
The deployed model requires minimal dependencies and can be executed entirely locally. Below is the standard inference script utilized for real-time log monitoring:

## 6. Conclusion
This implementation successfully demonstrates that effective log anomaly detection does not mandate massive computational resources. By aligning the model architecture strictly with the nature of the task—choosing an encoder for classification rather than a decoder for generation—we achieve a highly optimized, deployable monitoring solution suitable for modern, resource-constrained distributed systems.
