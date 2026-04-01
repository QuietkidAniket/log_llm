from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import time

print("Loading Edge-Optimized Log-Transformer...")
start_time = time.time()

# Point this to the unzipped folder
model_path = "./my_log_transformer" 
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)

print(f"Model loaded in {time.time() - start_time:.2f} seconds.\n")

# The logs you will demonstrate live
test_logs = [
    "081109 203518 143 INFO dfs.DataNode$DataXceiver: Receiving block blk_-1608999687919862906 src: /10.250.19.102:54106 dest: /10.250.19.102:50010", # Normal
    "081109 203615 148 WARN dfs.DataNode$DataXceiver: Exception in receiveBlock for block blk_123456789 timeout", # Anomaly
    "081110 102314 222 ERROR dfs.NameNode: Missing block blk_987654321 from node 10.250.14.22" # Anomaly
]

print("--- LIVE INFERENCE DEMO ---")
for log in test_logs:
    inputs = tokenizer(log, padding=True, truncation=True, return_tensors="pt")
    
    with torch.no_grad():
        outputs = model(**inputs)
        
    pred = torch.argmax(outputs.logits, dim=-1).item()
    status = "🚨 ANOMALY DETECTED" if pred == 1 else "✅ SYSTEM NORMAL"
    
    print(f"Log Input: {log}")
    print(f"Diagnosis: {status}\n")