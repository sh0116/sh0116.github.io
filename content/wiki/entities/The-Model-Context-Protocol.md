---
type: entity
title: "The Model Context Protocol"
created: 2026-05-28T11:02:39.828086
updated: 2026-12-13
tags: [entity, protocol, mcp, llm]
status: seed
public: true
up: "[[wiki/entities/_index|Entity Index]]"
---

# The Model Context Protocol

Model Context Protocol(MCP)은 LLM 애플리케이션을 외부 도구와 데이터 소스에 연결하는 방식을 표준화한 오픈 프로토콜입니다. 2024년 11월 [[wiki/entities/Anthropic|Anthropic]]이 공개했습니다. 도구마다 따로 통합 코드를 짜는 대신, MCP 서버를 한 번 만들어 두면 MCP를 지원하는 여러 애플리케이션에서 같은 방식으로 쓸 수 있다는 점이 핵심입니다.

## 핵심 정보

- 구성 요소는 호스트(LLM 애플리케이션), 클라이언트(호스트 안에서 서버 하나와 연결을 유지하는 커넥터), 서버(도구와 데이터를 노출하는 프로그램)입니다.
- 서버가 제공하는 기본 기능은 tools(모델이 호출하는 함수), resources(컨텍스트로 읽어 들이는 데이터), prompts(재사용 가능한 프롬프트 템플릿) 세 가지입니다.
- 메시지는 JSON-RPC 2.0 형식이며, 로컬 서버는 stdio, 원격 서버는 HTTP 기반 전송을 사용합니다.
- 사양과 여러 언어의 SDK가 오픈소스로 공개되어 있고, [[wiki/entities/Claude-Code|Claude Code]] 같은 도구가 MCP 서버를 연결해 기능을 확장합니다.

## 관련 노트

- [[wiki/notes/llm/LLM-OpenAI-GPT-OSS-리뷰|OpenAI GPT-OSS 리뷰 (외부 툴 서버 연동 언급)]]
- [[wiki/entities/Anthropic|Anthropic]]
- [[wiki/entities/Claude-Code|Claude Code]]

## 참고

- https://modelcontextprotocol.io/
