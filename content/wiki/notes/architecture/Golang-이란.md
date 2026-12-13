---
source: knowledge-base
origin: notion
title: "Golang 이란 "
area: "아키텍처와 기술 소개"
tags: ["area/architecture", "language/go"]
created: "2025-08-04T06:05:00.000Z"
last_edited: "2025-08-04T06:30:00.000Z"
status: published
public: true
notion_id: "245172a5-56d6-8068-8dd7-f3962237895e"
notion_url: "https://www.notion.so/Golang-245172a556d680688dd7f3962237895e"
type: note
updated: 2026-12-13
up: "[[wiki/mocs/아키텍처와-기술-소개|아키텍처와 기술 소개]]"
---

# Golang 이란 

## 요약

Go는 구글에서 Robert Griesemer, Rob Pike, Ken Thompson이 설계해 2009년에 공개한 오픈소스 프로그래밍 언어다. 단순한 문법, 빠른 컴파일, 정적 타입, 가비지 컬렉션을 갖추고, 고루틴과 채널로 동시성을 언어 차원에서 지원한다. Docker, Kubernetes 같은 클라우드/인프라 도구와 네트워크 서버, CLI 개발에 많이 쓰인다.

## 핵심 포인트

- 대규모 코드베이스에서 C++ 같은 언어의 복잡함과 긴 빌드 시간 문제를 줄이려는 목적에서 출발했다.
- 정적 타입 컴파일 언어이면서 가비지 컬렉션을 제공하고, 문법과 기능을 의도적으로 적게 유지한다.
- 고루틴은 런타임이 관리하는 가벼운 실행 단위이고, 채널은 고루틴끼리 값을 주고받는 통로다.
- `go fmt`, `go test`, `go vet`, 모듈 같은 표준 도구가 언어와 함께 제공되어 별도 설정 없이 일관된 개발 환경을 만든다.
- 오랫동안 제네릭이 없었지만 Go 1.18에서 타입 파라미터(제네릭)가 추가되었다.

## 지식 그래프

- [[wiki/mocs/Knowledge Base|Knowledge Base]]
- [[wiki/mocs/아키텍처와-기술-소개|아키텍처와 기술 소개]]

## 정리 내용

### Go 언어 개요
- Go(Golang)는 구글에서 Robert Griesemer, Rob Pike, Ken Thompson이 설계한 언어다. 2007년에 설계를 시작해 2009년 11월 오픈소스로 공개했고, 2012년에 Go 1.0이 나왔다.
- 구글처럼 개발자가 많고 코드베이스가 큰 환경에서, 빌드가 느리고 언어가 복잡해 생산성이 떨어지는 문제를 해결하려는 목적에서 만들어졌다.
- Go 1 이후로는 하위 호환성 약속을 두어, Go 1 기준으로 작성한 코드가 이후 버전에서도 계속 동작하는 것을 목표로 한다.

### 설계 목표
- 단순함: 키워드와 문법 요소가 적고, 같은 일을 하는 방법이 여러 가지가 되지 않도록 기능을 아낀다. 클래스 상속 대신 구조체와 인터페이스 조합을 쓴다.
- 빠른 컴파일: 의존성 구조를 단순하게 만들어 큰 프로젝트도 빠르게 빌드되도록 설계했다. 결과물은 실행 파일 하나로 나와 배포가 쉽다.
- 정적 타입: 컴파일 시점에 타입 오류를 잡는다. 대신 `:=` 같은 타입 추론으로 코드가 장황해지는 것을 줄인다.
- 가비지 컬렉션: 메모리를 직접 해제하지 않아도 되어 C/C++보다 메모리 관리 부담이 적다.
- 인터페이스는 암묵적으로 구현된다. 타입이 인터페이스의 메서드를 모두 가지면 따로 선언하지 않아도 그 인터페이스를 만족한다.
- 에러는 예외 대신 반환값으로 다루는 것이 기본 관례다.

### 고루틴과 채널
- 고루틴: 함수 호출 앞에 `go`를 붙이면 새 고루틴에서 실행된다. OS 스레드보다 훨씬 가볍고, Go 런타임이 여러 고루틴을 적은 수의 OS 스레드에 나눠 실행한다. 그래서 많은 수의 고루틴을 띄우는 것이 일반적이다.
- 채널: 고루틴 사이에서 값을 안전하게 주고받는 통로다. 버퍼 없는 채널은 보내는 쪽과 받는 쪽이 만날 때까지 기다리므로 동기화 수단으로도 쓰인다.
- `select`: 여러 채널 작업 중 준비된 것을 골라 처리한다. 타임아웃이나 취소 처리에 자주 쓴다.
- 메모리를 공유하며 락으로 보호하기보다, 채널로 데이터를 주고받으며 소통하는 방식을 권장한다. 필요하면 `sync` 패키지의 뮤텍스 등도 쓸 수 있다.

```go
package main

import "fmt"

func main() {
	ch := make(chan int)
	go func() {
		ch <- 42 // 다른 고루틴에서 값을 보낸다
	}()
	fmt.Println(<-ch) // 값을 받을 때까지 기다린다
}
```

### 표준 라이브러리와 도구
- 표준 라이브러리에 HTTP 서버/클라이언트(`net/http`), JSON 처리, 암호화, 테스트 등이 포함되어 있어 외부 라이브러리 없이도 많은 것을 만들 수 있다.
- `go fmt`(gofmt): 코드 포맷을 하나로 정해 자동으로 맞춘다. 스타일 논쟁이 줄어든다.
- `go test`: `_test.go` 파일의 테스트와 벤치마크를 실행한다.
- `go vet`: 흔한 실수를 정적으로 검사한다.
- 모듈: `go.mod` 파일로 의존성과 버전을 관리한다. `go mod tidy` 등으로 의존성을 정리한다.
- `go build`, `go run`, `go install`로 빌드와 실행을 하고, 환경 변수 `GOOS`, `GOARCH`로 다른 OS/아키텍처용 크로스 컴파일도 쉽게 할 수 있다.

### 제네릭
- 초기 Go에는 제네릭이 없어서 `interface{}`와 타입 단언, 또는 코드 생성으로 대신하는 경우가 많았다.
- Go 1.18에서 타입 파라미터가 추가되어, 여러 타입에 대해 동작하는 함수와 자료구조를 타입 안전하게 작성할 수 있게 되었다.

```go
func Map[T, U any](s []T, f func(T) U) []U {
	r := make([]U, 0, len(s))
	for _, v := range s {
		r = append(r, f(v))
	}
	return r
}
```

### 주로 쓰이는 분야
- 클라우드/인프라 도구: Docker, Kubernetes, Terraform, Prometheus 등이 Go로 작성되었다.
- 네트워크 서버: API 서버, 프록시, 마이크로서비스처럼 동시 요청을 많이 처리하는 서버에 잘 맞는다.
- CLI 도구: 실행 파일 하나로 배포되고 크로스 컴파일이 쉬워 명령줄 도구를 만들기 좋다.

## 참고

- Go 공식 사이트: https://go.dev/
- Go FAQ (설계 배경): https://go.dev/doc/faq
- Effective Go: https://go.dev/doc/effective_go
- Go 1.18 릴리스 노트 (제네릭): https://go.dev/doc/go1.18
- Go Modules Reference: https://go.dev/ref/mod
- 처음 정리할 때 참고: 삼성SDS 인사이트 리포트 (https://www.samsungsds.com/kr/insights/golang.html)

## 출처

- 원문: https://www.notion.so/Golang-245172a556d680688dd7f3962237895e
- Vault path: wiki/notes/architecture/Golang-이란.md
