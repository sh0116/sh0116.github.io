---
type: entity
title: "Hugging Face"
created: 2026-06-04T10:57:30.422992+09:00
updated: 2026-12-13
tags: [entity, platform, huggingface, llm]
status: seed
public: true
up: "[[wiki/entities/_index|Entity Index]]"
---

# Hugging Face

머신러닝 모델과 데이터셋을 공유하는 플랫폼(Hugging Face Hub)과 Transformers 같은 오픈소스 라이브러리를 운영하는 회사입니다. 공개 가중치 모델 대부분이 Hub를 통해 배포되기 때문에, 모델을 받아 실험하거나 서빙할 때 사실상 기본 창구 역할을 합니다.

## 핵심 정보

- Hub에는 모델, 데이터셋, Spaces(데모 앱)가 git 기반 저장소 형태로 올라가며, `조직/모델명` 형식의 ID로 참조합니다.
- 대표 오픈소스 라이브러리로 Transformers, Datasets, Tokenizers, Diffusers 등이 있습니다.
- vLLM 같은 추론 엔진은 Hub의 모델 ID와 Hugging Face 포맷 가중치를 그대로 불러올 수 있습니다.
- OpenAI의 gpt-oss처럼 대형 오픈 웨이트 모델도 Hub를 통해 공개됩니다.

## 관련 노트

- [[wiki/notes/llm/LLM-OpenAI-GPT-OSS-리뷰|OpenAI GPT-OSS 리뷰]]
- [[wiki/notes/llm/MXFP4-기반-MoE-(Mixture-of-Experts)-기술-리뷰|MXFP4 기반 MoE 기술 리뷰]]
- [[wiki/notes/llm/vLLM-v0.10.0-릴리스-노트|vLLM v0.10.0 릴리스 노트]]
- [[wiki/notes/llm/Test-Time-Compute-역스케일링(Inverse-Scaling)-요약과-실무-대응-가이드|Test-Time Compute 역스케일링 (Transformers 예제 코드 포함)]]
- [[wiki/entities/vLLM|vLLM]]

## 참고

- https://huggingface.co/
