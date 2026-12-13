---
type: concept
title: "Benchmarks and Evals"
created: 2026-06-04T10:57:30.418784+09:00
updated: 2026-12-13
tags: [concept, benchmarks-evals, llm]
status: seed
public: true
up: "[[wiki/concepts/_index|Concept Index]]"
---

# Benchmarks and Evals

Benchmark는 정해진 문제 집합과 채점 방식으로 모델 능력을 비교하는 공개 테스트이고, Eval은 이를 포함해 특정 서비스나 업무에서 모델이 얼마나 잘 동작하는지 측정하는 평가 체계 전반을 말합니다. 공개 벤치마크 점수는 모델 간 비교에 유용하지만, 실제 업무 성능을 그대로 보장하지는 않습니다. 그래서 실무에서는 자기 도메인의 데이터로 만든 평가 세트를 함께 운영하는 경우가 많습니다.

## 핵심 포인트

- **공개 벤치마크**: 지식, 수학, 코딩, 추론 등 영역별 표준 문제로 모델을 비교합니다.
- **오염(contamination)**: 벤치마크 문제가 학습 데이터에 섞이면 점수가 실제 능력보다 높게 나올 수 있습니다.
- **채점 방식**: 정답 일치, 단위 테스트 통과 같은 자동 채점과, 사람 평가나 LLM-as-a-judge 같은 판정 방식이 있으며 각각 편향이 있습니다.
- **도메인 eval**: 실제 사용 사례에서 뽑은 입력과 기대 결과로 평가 세트를 만들어 회귀 테스트처럼 반복 실행합니다.
- **비용과 조건**: 같은 모델이라도 프롬프트, 추론 길이, 샘플링 설정에 따라 점수가 달라지므로 평가 조건을 함께 기록해야 합니다.

## 관련 노트

- [[wiki/notes/llm/Test-Time-Compute-역스케일링(Inverse-Scaling)-요약과-실무-대응-가이드|Test-Time Compute 역스케일링(Inverse Scaling) 요약과 실무 대응 가이드]]
- [[wiki/notes/llm/Scaling-LLM-Test-Time-Compute-Optimally-can-be-More-Effective-than-Scaling-Model-Parameter|Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters 논문 리뷰]]

## 참고

- Liang et al., "Holistic Evaluation of Language Models" (HELM): https://arxiv.org/abs/2211.09110
