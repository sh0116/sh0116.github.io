---
type: entity
title: "vLLM"
created: 2026-05-31
updated: 2026-12-13
tags: [entity, tool, llm, serving]
status: seed
public: true
up: "[[wiki/entities/_index|Entity Index]]"
---

# vLLM

LLM serving과 추론 최적화 프레임워크입니다.

- UC Berkeley에서 만들어 2023년 6월 공개했다. 핵심은 KV cache를 블록 단위로 관리하는 [[wiki/concepts/PagedAttention|PagedAttention]]이다.
- 공개 당시 HuggingFace Transformers보다 최대 24배, TGI보다 최대 3.5배 높은 처리량을 냈고, OpenAI API 호환 서버를 제공했다. LMSYS(Vicuna, Chatbot Arena)가 백엔드로 써서 서빙 GPU를 절반으로 줄였다.
- 근거: [vLLM 블로그 (2023-06-20)](https://blog.vllm.ai/2023/06/20/vllm.html)

## Related

- [[wiki/concepts/PagedAttention|PagedAttention]]
- [[wiki/concepts/KV-Cache|KV Cache]]
- [[wiki/concepts/Quantization|Quantization]]
- [[wiki/notes/llm/vLLM-v1-Engine-소개|vLLM v1 Engine 소개]]
- [[wiki/mocs/트러블슈팅|트러블슈팅]]
