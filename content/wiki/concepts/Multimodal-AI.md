---
type: concept
title: "Multimodal AI"
created: 2026-06-04T10:57:30.421040+09:00
updated: 2026-12-13
tags: [concept, multimodal-ai]
status: seed
public: true
up: "[[wiki/concepts/_index|Concept Index]]"
---

# Multimodal AI

Multimodal AI는 텍스트, 이미지, 오디오, 영상처럼 서로 다른 형태(modality)의 데이터를 함께 이해하거나 생성하는 AI를 말합니다. 대표적으로 이미지를 보고 질문에 답하는 비전-언어 모델(VLM), 텍스트로 이미지를 만드는 생성 모델, 음성을 인식하고 합성하는 모델이 있습니다. 핵심 과제는 서로 다른 형태의 정보를 하나의 표현 공간에서 연결하는 것입니다.

## 핵심 포인트

- **공유 표현 학습**: CLIP처럼 이미지와 텍스트 쌍을 대조 학습해 같은 의미가 가까운 임베딩을 갖도록 만듭니다.
- **VLM 구조**: 이미지 인코더가 만든 특징을 projection 층으로 LLM의 토큰 공간에 맞춰 넣고, LLM이 텍스트와 함께 처리하는 방식이 널리 쓰입니다.
- **생성 모델**: 텍스트 조건으로 이미지, 오디오, 영상을 생성하며 diffusion 계열 모델이 많이 쓰입니다.
- **서빙 부담**: 이미지나 영상은 많은 토큰으로 변환되므로 컨텍스트 길이, 메모리, 지연 시간이 텍스트보다 크게 늘어납니다.
- **평가의 어려움**: 데모에서 보이는 능력과 실제 추론 정확도는 다를 수 있어, 환각과 세부 인식 오류를 따로 확인해야 합니다.

## 참고

- Radford et al., "Learning Transferable Visual Models From Natural Language Supervision" (CLIP, 2021): https://arxiv.org/abs/2103.00020
