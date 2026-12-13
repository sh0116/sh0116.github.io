---
source: knowledge-base
status: published
public: true
type: moc
title: "LLM"
created: 2026-05-30
updated: 2026-12-13
tags: [moc, wiki]
aliases: ["wiki/concepts/LLM", "wiki/mocs/LLM"]
up: "[[wiki/mocs/Knowledge Base|Knowledge Base]]"
---

# LLM

LLM(Large Language Model, 대규모 언어 모델)은 방대한 텍스트로 다음 토큰을 예측하도록 사전학습된, 매개변수 규모가 매우 큰 언어 모델입니다. 대부분 Transformer Decoder 구조를 기반으로 하며, 사전학습 뒤 instruction tuning과 사람 피드백 기반 학습(RLHF 등)을 거쳐 질의응답, 요약, 코드 작성 같은 범용 작업을 수행합니다. 실제 활용에서는 모델 자체뿐 아니라 서빙 효율, 긴 컨텍스트 처리, 추론 시간 계산량 같은 요소가 성능과 비용을 함께 좌우합니다.

LLM 관련 지식 베이스 노트입니다.

## 노트

- [[wiki/notes/llm/LLM-원리-이해-RoPE-Rotary-Positional-Embedding|[LLM 원리 이해] RoPE : Rotary Positional Embedding]]
- [[wiki/notes/llm/LLM-OpenAI-GPT-OSS-리뷰|[LLM] OpenAI GPT-OSS 리뷰]]
- [[wiki/notes/llm/vLLM-vLLM-V0-엔진-사용-중단|[vLLM] vLLM V0 엔진 사용 중단 ]]
- [[wiki/notes/llm/최근-LLM-아키텍처-변화-요약-(2019-2025)|최근 LLM 아키텍처 변화 요약 (2019–2025)]]
- [[wiki/notes/llm/MXFP4-기반-MoE-(Mixture-of-Experts)-기술-리뷰|MXFP4 기반 MoE (Mixture‑of‑Experts) 기술 리뷰]]
- [[wiki/notes/llm/Scaling-LLM-Test-Time-Compute-Optimally-can-be-More-Effective-than-Scaling-Model-Parameter|Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters 논문 리뷰]]
- [[wiki/notes/llm/Test-Time-Compute-역스케일링(Inverse-Scaling)-요약과-실무-대응-가이드|Test-Time Compute 역스케일링(Inverse Scaling) 요약과 실무 대응 가이드]]
- [[wiki/notes/llm/Transformer-(Attention-is-All-You-Need)-분석|Transformer (Attention is All You Need) 분석 ]]
- [[wiki/notes/llm/vLLM-v0.10.0-릴리스-노트|vLLM v0.10.0 릴리스 노트 ✨]]
- [[wiki/notes/llm/vLLM-v1-Engine-소개|vLLM v1 Engine 소개 🧠]]
