---
type: concept
title: "AI Agents"
created: 2026-06-04T10:57:30.417612+09:00
updated: 2026-12-13
tags: [concept, ai-agents, llm]
status: seed
public: true
up: "[[wiki/mocs/Knowledge Base|Knowledge Base]]"
---

# AI Agents

AI Agent는 LLM이 한 번 답하고 끝나는 대신, 목표를 받아 스스로 다음 행동을 정하고 도구를 호출하며 그 결과를 보고 다시 판단하는 반복 루프로 동작하는 시스템입니다. 검색, 코드 실행, API 호출, 파일 편집 같은 외부 도구와 연결되기 때문에 할 수 있는 일이 넓어지는 만큼, 잘못된 행동이 실제 시스템에 영향을 줄 수 있습니다. 그래서 에이전트 설계에서는 모델 성능만큼 권한 관리와 실행 통제가 중요합니다.

## 핵심 포인트

- **기본 루프**: 계획 → 도구 호출 → 결과 관찰 → 다음 행동 결정을 작업이 끝날 때까지 반복합니다.
- **도구 사용**: 모델이 정해진 스키마로 함수 호출을 생성하고, 런타임이 이를 실행해 결과를 다시 컨텍스트에 넣습니다.
- **멀티 에이전트**: 기획, 분석, 구현처럼 역할을 나눈 여러 에이전트가 파이프라인으로 협업하는 구성도 많이 쓰입니다.
- **컨텍스트 관리**: 루프가 길어질수록 대화 기록과 도구 결과가 쌓이므로 요약, 메모리, 필요한 정보만 불러오는 설계가 필요합니다.
- **운영 리스크**: 최소 권한, 사람 승인 단계, 실행 로그, 실패 시 복구 경로, 외부 입력을 통한 prompt injection 방어를 함께 설계해야 합니다.

## 관련 노트

- [[wiki/notes/architecture/Paper2Code-Automating-Code-Generation-from-Scientific-Papers|Paper2Code: Automating Code Generation from Scientific Papers]]
- [[wiki/notes/architecture/How-to-Safeguard-AI-Agents-for-Customer-Service-with-NVIDIA-NeMo-Guardrails---소개|How to Safeguard AI Agents for Customer Service with NVIDIA NeMo Guardrails - 소개]]

## 참고

- Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models" (ICLR 2023): https://arxiv.org/abs/2210.03629
