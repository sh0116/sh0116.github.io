---
type: concept
title: "Formal Methods"
created: 2026-06-04T10:57:30.420590+09:00
updated: 2026-12-13
tags: [concept, formal-methods]
status: seed
public: true
up: "[[wiki/concepts/_index|Concept Index]]"
---

# Formal Methods

Formal Methods(형식 기법)는 소프트웨어나 하드웨어의 동작을 수학적으로 명세하고, 그 명세를 만족하는지 기계적으로 검증하는 기법입니다. 테스트가 일부 입력에서 버그가 없음을 확인한다면, 형식 검증은 명세가 다루는 모든 경우에 대해 성질이 성립함을 증명하는 것을 목표로 합니다. 최근에는 LLM이 증명이나 명세를 생성하고, 증명 보조기가 그 결과를 검사하는 방식으로 두 분야를 결합하려는 연구가 이어지고 있습니다.

## 핵심 포인트

- **명세(Specification)**: 시스템이 지켜야 할 성질을 논리식이나 형식 언어로 정확하게 적습니다.
- **모델 검사(Model Checking)**: 시스템의 가능한 상태를 탐색해 명세 위반이 있는지 자동으로 찾습니다.
- **정리 증명(Theorem Proving)**: Lean, Coq(Rocq), Isabelle 같은 증명 보조기로 증명을 작성하고, 각 단계가 올바른지 기계가 검사합니다.
- **LLM과의 결합**: LLM의 출력은 틀릴 수 있지만, 증명 보조기는 잘못된 증명을 통과시키지 않으므로 생성과 검증을 분리할 수 있습니다.
- **비용**: 명세 작성과 증명에 드는 노력이 크기 때문에 주로 안전이 중요한 시스템이나 핵심 알고리즘에 적용됩니다.

## 참고

- Lean 공식 사이트: https://lean-lang.org
