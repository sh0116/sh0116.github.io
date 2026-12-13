---
type: concept
title: "Inference Infrastructure"
created: 2026-06-04T10:57:30.419695+09:00
updated: 2026-12-13
tags: [concept, inference-infra, llm, vllm]
status: seed
public: true
up: "[[wiki/mocs/Knowledge Base|Knowledge Base]]"
---

# Inference Infrastructure

Inference Infrastructure는 학습이 끝난 모델을 실제 서비스에서 요청을 받아 응답하도록 운영하는 서빙 시스템과 하드웨어 전반을 말합니다. LLM 서빙에서는 GPU 메모리, 지연 시간(latency), 처리량(throughput), 비용이 서로 맞물리기 때문에 모델 품질만큼 서빙 효율이 중요합니다. vLLM 같은 서빙 엔진은 KV cache 관리, 배치 스케줄링, 양자화 커널로 이 문제를 다룹니다.

## 핵심 포인트

- **KV cache 메모리 관리**: 디코딩 중 쌓이는 Key/Value를 PagedAttention처럼 블록 단위로 관리해 메모리 낭비를 줄이고 동시 처리 요청 수를 늘립니다.
- **Continuous batching**: 요청을 고정 배치로 묶지 않고, 끝난 요청 자리에 새 요청을 바로 넣어 GPU 활용률을 높입니다.
- **Prefill과 Decode**: 프롬프트를 한 번에 처리하는 prefill과 토큰을 하나씩 생성하는 decode는 병목이 달라 스케줄링을 따로 고려합니다.
- **양자화**: MXFP4, FP8 같은 저정밀 포맷으로 가중치 메모리와 대역폭을 줄이며, 런타임과 커널 지원 여부가 실제 적용을 좌우합니다.
- **병렬화와 운영**: 큰 모델은 tensor/pipeline parallelism으로 여러 GPU에 나누고, GPU 상태 모니터링과 버전별 호환성 문제 대응이 운영의 일부가 됩니다.

## 관련 노트

- [[wiki/notes/architecture/Transfomer-model-최적화---KV-Cache,-PagedAttention,-vLLM|Transformer model 최적화 - KV Cache, PagedAttention, vLLM]]
- [[wiki/notes/llm/vLLM-v1-Engine-소개|vLLM v1 Engine 소개]]
- [[wiki/notes/llm/vLLM-vLLM-V0-엔진-사용-중단|[vLLM] vLLM V0 엔진 사용 중단]]
- [[wiki/notes/llm/vLLM-v0.10.0-릴리스-노트|vLLM v0.10.0 릴리스 노트]]
- [[wiki/notes/llm/MXFP4-기반-MoE-(Mixture-of-Experts)-기술-리뷰|MXFP4 기반 MoE (Mixture-of-Experts) 기술 리뷰]]
- [[wiki/notes/architecture/MXFP4-MoE와-GPT-OSS-정리|MXFP4 MoE와 GPT-OSS 정리]]
- [[wiki/notes/troubleshooting/vLLM-Issue-TypeError-can-t-multiply-sequence-by-non-int-of-type-str|[vLLM Issue] TypeError: can't multiply sequence by non-int of type 'str']]
- [[wiki/notes/troubleshooting/vLLM-Issue-ValueError-The-output_size-of-gate-s-and-up-s-weight-192-is-not-divisible-by-we|[vLLM Issue] ValueError: output_size is not divisible by weight quantization block_n]]
- [[wiki/notes/troubleshooting/NVIDIA-DCGM-Issue-Error-starting-nv-hostengine-DCGM-initialization-error|[NVIDIA DCGM Issue] Error starting nv-hostengine]]

## 참고

- Kwon et al., "Efficient Memory Management for Large Language Model Serving with PagedAttention" (SOSP 2023): https://arxiv.org/abs/2309.06180
- vLLM 공식 문서: https://docs.vllm.ai
