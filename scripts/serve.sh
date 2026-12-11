#!/bin/bash

vllm serve Qwen/Qwen2.5-1.5B-Instruct \
    --dtype bfloat16 \
    --max-model-len 1024 \
    --max-num-seqs 1 \
    --gpu-memory-utilization 0.25 \
    --enable-lora \
    --max-lora-rank 8 \
    --lora-modules customer-support-lora="${LORA_ADAPTER_PATH:-models/lora/full/adapter}" \
    --enforce-eager \
    --host 127.0.0.1 \
    --port 18000
