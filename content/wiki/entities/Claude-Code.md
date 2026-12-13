---
type: entity
title: "Claude Code"
created: 2026-05-28T11:02:39.828167
updated: 2026-12-13
tags: [entity, tool, anthropic, ai-coding]
status: seed
public: true
up: "[[wiki/entities/_index|Entity Index]]"
---

# Claude Code

[[wiki/entities/Anthropic|Anthropic]]이 만든 에이전트형 코딩 도구입니다. 터미널에서 실행하며 IDE와도 연동됩니다. 자연어로 작업을 지시하면 코드베이스를 읽고, 파일을 수정하고, 명령을 실행하는 과정을 여러 단계에 걸쳐 스스로 진행합니다.

## 핵심 정보

- 터미널 CLI가 기본이고, VS Code와 JetBrains 계열 IDE에서도 사용할 수 있습니다.
- 파일 편집이나 셸 명령 실행처럼 영향이 있는 작업은 권한 설정에 따라 사용자 확인을 거칩니다.
- 프로젝트 루트의 `CLAUDE.md` 파일에 코드 규칙이나 작업 맥락을 적어 두면 세션마다 이를 참고합니다.
- [[wiki/entities/The-Model-Context-Protocol|MCP]] 서버를 연결해 외부 도구와 데이터 소스로 기능을 확장할 수 있습니다.

## 관련 노트

- [[wiki/notes/architecture/Paper2Code-Automating-Code-Generation-from-Scientific-Papers|Paper2Code (LLM 에이전트 기반 코드 생성)]]
- [[wiki/entities/Anthropic|Anthropic]]
- [[wiki/entities/The-Model-Context-Protocol|The Model Context Protocol]]
- [[wiki/entities/Visual-Studio-Code|Visual Studio Code]]

## 참고

- https://github.com/anthropics/claude-code
