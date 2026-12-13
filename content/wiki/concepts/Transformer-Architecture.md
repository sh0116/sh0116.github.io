---
type: concept
title: "Transformer Architecture"
created: 2026-05-28T11:02:39.829284
updated: 2026-12-13
tags: [concept, llm, transformer]
status: seed
public: true
up: "[[wiki/concepts/_index|Concept Index]]"
---

# Transformer Architecture

Transformer는 순환(RNN)이나 합성곱 없이 Attention만으로 시퀀스를 처리하는 신경망 구조로, 2017년 논문 "Attention Is All You Need"에서 제안되었습니다. 모든 토큰이 다른 모든 토큰을 한 번에 참조하는 Self-Attention 덕분에 학습 시 시퀀스 전체를 병렬로 처리할 수 있고, 먼 거리의 토큰 관계도 직접 다룰 수 있습니다. 원래는 번역용 Encoder-Decoder 구조였지만, 현재 대부분의 LLM은 Decoder만 쌓은 형태를 사용합니다.

## 핵심 포인트

- **Scaled Dot-Product Attention**: Query와 Key의 내적으로 토큰 간 관련도를 구하고, softmax로 정규화한 가중치로 Value를 가중합합니다.
- **Multi-Head Attention**: Attention을 여러 head로 나눠 병렬 수행해 서로 다른 관점의 관계를 동시에 학습합니다.
- **블록 구조**: 각 블록은 Attention과 Position-wise Feed-Forward 층에 residual 연결과 layer normalization을 더한 형태이며, 입력과 출력의 shape이 같아 여러 층을 그대로 쌓을 수 있습니다.
- **위치 정보**: Attention 자체는 순서를 구분하지 못하므로 positional encoding이 필요합니다. 원 논문은 sinusoidal 방식을, 최근 LLM은 RoPE 같은 방식을 많이 씁니다.
- **추론 비용**: Attention 연산량은 시퀀스 길이의 제곱에 비례하고, 자기회귀 디코딩에서는 이전 토큰의 Key/Value를 저장하는 KV cache가 메모리 병목이 됩니다.

## 관련 노트

- [[wiki/notes/llm/Transformer-(Attention-is-All-You-Need)-분석|Transformer (Attention is All You Need) 분석]]
- [[wiki/notes/architecture/Transfomer-model-최적화---KV-Cache,-PagedAttention,-vLLM|Transformer model 최적화 - KV Cache, PagedAttention, vLLM]]
- [[wiki/notes/llm/LLM-원리-이해-RoPE-Rotary-Positional-Embedding|[LLM 원리 이해] RoPE : Rotary Positional Embedding]]
- [[wiki/notes/llm/최근-LLM-아키텍처-변화-요약-(2019-2025)|최근 LLM 아키텍처 변화 요약 (2019–2025)]]
- [[wiki/notes/architecture/Neural-Networks-신경망-MLP-(Multilayer-Perceptron)|Neural Networks 신경망 : MLP (Multilayer Perceptron)]]

## 참고

- Vaswani et al., "Attention Is All You Need" (NeurIPS 2017): https://arxiv.org/abs/1706.03762
