---
type: concept
title: "AI Safety"
created: 2026-06-04T10:57:30.419243+09:00
updated: 2026-12-13
tags: [concept, ai-safety, llm]
status: seed
public: true
up: "[[wiki/concepts/_index|Concept Index]]"
---

# AI Safety

AI Safety는 AI 시스템이 의도한 대로, 해를 끼치지 않는 방식으로 동작하도록 만드는 연구와 엔지니어링 전반을 말합니다. 모델 학습 단계의 정렬(alignment)부터, 배포된 서비스에서 입력과 출력을 걸러내는 가드레일, 위험한 행동을 찾아내는 평가까지 범위가 넓습니다. LLM이 도구와 외부 시스템에 연결될수록 안전성은 연구 주제를 넘어 운영 요구사항이 됩니다.

## 핵심 포인트

- **정렬(Alignment)**: RLHF 같은 방법으로 모델이 사람의 의도와 정책에 맞게 응답하도록 학습시킵니다.
- **가드레일**: 모델 앞뒤에 규칙 기반 또는 분류 모델 기반 필터를 두어 주제 이탈, 유해 응답, 민감 정보 노출을 막습니다.
- **Prompt injection**: 사용자 입력이나 검색 결과, 문서 안에 숨은 지시문이 모델 동작을 바꾸는 공격으로, 에이전트에서 특히 위험합니다.
- **Red teaming과 평가**: 공격자 관점에서 취약점을 찾고, 위험 행동을 측정하는 평가를 배포 전후로 반복합니다.
- **운영 통제**: 최소 권한, 사람 승인, 감사 로그처럼 모델 밖의 시스템 설계로 피해 범위를 줄입니다.

## 관련 노트

- [[wiki/notes/architecture/How-to-Safeguard-AI-Agents-for-Customer-Service-with-NVIDIA-NeMo-Guardrails---소개|How to Safeguard AI Agents for Customer Service with NVIDIA NeMo Guardrails - 소개]]
- [[wiki/notes/llm/Test-Time-Compute-역스케일링(Inverse-Scaling)-요약과-실무-대응-가이드|Test-Time Compute 역스케일링(Inverse Scaling) 요약과 실무 대응 가이드]]

## 참고

- NVIDIA NeMo Guardrails 문서: https://docs.nvidia.com/nemo/guardrails/
- OWASP Top 10 for LLM Applications: https://owasp.org/www-project-top-10-for-large-language-model-applications/
