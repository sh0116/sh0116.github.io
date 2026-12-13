---
type: concept
title: "PagedAttention"
created: 2026-05-31
updated: 2026-12-13
tags: [concept, llm, transformer]
status: seed
public: true
up: "[[wiki/concepts/_index|Concept Index]]"
---

# PagedAttention

KV cache를 페이지 단위로 관리해 LLM serving의 메모리 효율을 높이는 vLLM 핵심 기법입니다.

## 어떻게 동작하나

- OS의 가상 메모리·페이징을 빌린다. 시퀀스의 KV cache를 고정 토큰 수의 블록으로 나누고, 연속되지 않은 메모리에 둔다. 블록 테이블이 논리 블록을 물리 블록에 매핑하고, 물리 블록은 토큰이 생길 때 필요한 만큼만 할당한다.
- 기존 시스템은 단편화와 과다 예약으로 KV cache 메모리의 60~80%를 낭비했다. PagedAttention에서는 마지막 블록에서만 낭비가 생겨 4% 미만이다. 남는 메모리로 더 많은 시퀀스를 배치해 처리량이 오른다.
- 여러 시퀀스가 같은 물리 블록을 공유할 수 있다(참조 카운트 + Copy-on-Write). 병렬 샘플링·빔 서치의 메모리를 최대 55% 줄인다.
- 근거: [vLLM 블로그 (2023-06-20)](https://blog.vllm.ai/2023/06/20/vllm.html)

## Related

- [[wiki/entities/vLLM|vLLM]]
- [[wiki/concepts/KV-Cache|KV Cache]]
- [[wiki/notes/architecture/Transfomer-model-최적화---KV-Cache,-PagedAttention,-vLLM|Transformer model 최적화 - KV Cache, PagedAttention, vLLM]]
