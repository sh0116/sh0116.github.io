---
type: concept
title: "Developer Tools"
created: 2026-06-04T10:57:30.421494+09:00
updated: 2026-12-13
tags: [concept, developer-tools]
status: seed
public: true
up: "[[wiki/mocs/Knowledge Base|Knowledge Base]]"
---

# Developer Tools

Developer Tools는 코드를 작성하고, 빌드하고, 테스트하고, 배포하는 과정을 돕는 도구 전반을 말합니다. 에디터와 IDE, 버전 관리, CLI, 디버거, CI/CD 같은 전통적인 도구에 더해, 최근에는 LLM 기반 코드 자동완성과 코딩 에이전트가 개발 흐름의 일부가 되었습니다. AI 코딩 도구는 생산성을 높이는 대신 생성된 코드의 검증과 권한 관리라는 새로운 과제를 만듭니다.

## 핵심 포인트

- **에디터와 IDE**: 코드 편집, 자동완성, 리팩터링, 디버깅을 한곳에서 제공합니다.
- **CLI와 자동화**: 반복 작업을 스크립트와 명령줄 도구로 자동화하고, 셸 자동완성 같은 기능으로 작업 속도를 높입니다.
- **AI 코드 보조**: 인라인 자동완성부터 저장소 전체를 읽고 수정하는 코딩 에이전트까지 범위가 넓어지고 있습니다.
- **도구 연동 표준**: Model Context Protocol(MCP)처럼 LLM 애플리케이션이 외부 도구와 데이터에 연결되는 방식을 표준화하려는 시도가 있습니다.
- **검증과 보안**: AI가 만든 코드도 테스트, 코드 리뷰, 최소 권한 원칙 아래에서 다뤄야 합니다.

## 관련 노트

- [[wiki/notes/architecture/Paper2Code-Automating-Code-Generation-from-Scientific-Papers|Paper2Code: Automating Code Generation from Scientific Papers]]
- [[wiki/notes/kubernetes/kubectl---자동-완성-기능|kubectl - 자동 완성 기능]]
- [[wiki/notes/troubleshooting/Mac에서-Vscode-update-이슈|Mac에서 Vscode update 이슈]]

## 참고

- Model Context Protocol 공식 문서: https://modelcontextprotocol.io
