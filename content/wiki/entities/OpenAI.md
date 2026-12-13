---
type: entity
title: "OpenAI"
created: 2026-07-13T09:20:26.102276+09:00
updated: 2026-12-13
tags: [entity, vendor, openai, llm]
status: seed
public: true
up: "[[wiki/mocs/Knowledge Base|Knowledge Base]]"
---

# OpenAI

GPT 계열 언어 모델과 ChatGPT를 만든 AI 연구·제품 회사입니다. 주로 API와 서비스 형태로 모델을 제공해 왔지만, 2025년에는 오픈 웨이트 모델인 gpt-oss를 공개했습니다. 이 블로그에서는 gpt-oss의 구조(MoE, MXFP4)와 실제 서빙 관점의 정리가 중심입니다.

## 핵심 정보

- 2015년에 설립되었고, GPT 시리즈와 대화형 서비스 ChatGPT로 잘 알려져 있습니다.
- gpt-oss(gpt-oss-120b, gpt-oss-20b)는 Apache 2.0 라이선스로 공개된 오픈 웨이트 모델로, GPT-2 이후 OpenAI가 처음 내놓은 오픈 웨이트 언어 모델입니다.
- gpt-oss는 Mixture-of-Experts 구조를 쓰고, 전문가(expert) 가중치를 MXFP4 4비트 형식으로 양자화해 배포합니다.
- 공개된 가중치는 Hugging Face 등을 통해 내려받아 vLLM 같은 추론 엔진으로 직접 서빙할 수 있습니다.

## 관련 노트

- [[wiki/notes/llm/LLM-OpenAI-GPT-OSS-리뷰|OpenAI GPT-OSS 리뷰]]
- [[wiki/notes/architecture/MXFP4-MoE와-GPT-OSS-정리|MXFP4 MoE와 GPT-OSS 정리]]
- [[wiki/notes/llm/MXFP4-기반-MoE-(Mixture-of-Experts)-기술-리뷰|MXFP4 기반 MoE 기술 리뷰]]
- [[wiki/notes/architecture/Paper2Code-Automating-Code-Generation-from-Scientific-Papers|Paper2Code (OpenAI API 사용 예시 포함)]]
- [[wiki/concepts/GPT-OSS|GPT-OSS]]

## 참고

- https://openai.com/
