---
source: knowledge-base
origin: notion
title: "Transformer (Attention is All You Need) 분석 "
area: "LLM"
tags: ["area/llm", "concept/ai", "concept/transformer"]
created: "2025-08-04T06:05:00.000Z"
last_edited: "2025-08-04T06:29:00.000Z"
status: published
public: true
notion_id: "245172a5-56d6-80ab-84a0-ea2242c3b1ab"
notion_url: "https://www.notion.so/Transformer-Attention-is-All-You-Need-245172a556d680ab84a0ea2242c3b1ab"
type: note
updated: 2026-12-13
aliases: ["wiki/notes/architecture/Transformer-모델---Self-Attention"]
up: "[[wiki/mocs/LLM-목차|LLM]]"
---

# Transformer (Attention is All You Need) 분석 

## 요약

RNN/Seq2Seq 구조의 한계(긴 거리 정보 손실, 병렬 처리 불가)에서 출발해, 2017년 논문 "Attention Is All You Need"가 제안한 Transformer의 Encoder 구조와 Scaled Dot-Product Attention, Multi-Head Attention을 정리한 노트입니다.

## 핵심 포인트

- 기존 Seq2Seq는 입력 시퀀스를 하나의 벡터로 압축해 정보가 손실되고, RNN은 이전 시점 결과에 의존해 병렬 연산이 어렵다.
- Transformer는 RNN 없이 Attention만으로 Encoder/Decoder를 구성해 이 한계를 넘었다.
- Encoder Block은 Multi-Head Attention과 Position-wise Feed-Forward 층으로 이루어지며, 입력과 출력의 shape이 같아 여러 층을 쌓을 수 있다 (논문은 N = 6).
- Attention 가중치는 Query와 Key의 내적을 scale한 뒤 softmax로 구하고, Value는 그 가중치로 가중합되는 실제 내용이다.
- 같은 문장 안 토큰 간 Attention은 Self-Attention, 서로 다른 시퀀스 간 Attention은 Cross-Attention이다.
- Multi-Head는 여러 Attention을 병렬로 수행해 다양한 관점의 관계를 동시에 학습한다.

## 지식 그래프

- [[wiki/mocs/Knowledge Base|Knowledge Base]]
- [[wiki/mocs/LLM-목차|LLM]]

## 정리 내용

## 배경: RNN에서 Attention으로
### 개요
2017년 NIPS에서 '[Attention Is All You Need](https://namu.wiki/w/Attention%20Is%20All%20You%20Need)’ 라는 논문으로 Transformer 모델이 나왔다.
병렬 처리가 안되던 RNN의 한계를 극복한 알고리즘으로 자연어처리에서 좋은 결과를 보여줬다.
### 내용
#### ASIS
17년도에 나온 Attentions Is All You Need 논문에서는 Attention만으로 구현된 모델을 소개한다. RNN 기법을 사용하지 않고 인코더, 디코더 구조로만 설계하고 번역 성능에서 RNN보다 뛰어난 성과를 냈습니다.
기존의 seq2seq 모델도 인코더와 디코더는 있었습니다.
입력  seq 를 하나의 백터로 압축하고 디코더는 이 백터를 기반으로 출력 seq 를 만들었습니다. 
이 과정에서 입력 seq의 정보가 손실되는 점이 문제였습니다.
RNN 구조를 사용하면 먼 단어일 수록 흐려진다는 단점들이 있었습니다. 
![[attachments/245172a556d6815db5ccef3b450cfaf5.png]]

![[attachments/245172a556d6816e8d4dee38e2d21153.png]]
또한 병렬 처리가 안된다..
RNN모델은 이전Tn-1에 결과값을 현재Tn 연산에 사용하는 점 때문이다. 
따라서 n의 차이가 크면 흐려지고, 이전 결과값을 재귀적으로 받기 때문에 병렬 연산이 불가능하다.
*(그림 생략: 저작권)*
#### TOBE
이런 구조를 바꾼게 바로 2017년 NIPS에서 '[Attention Is All You Need](https://namu.wiki/w/Attention%20Is%20All%20You%20Need)’ 라는 논문이다. 
![[attachments/245172a556d681b4a443c07367a584f2.png]]

## Transformer (Attention is All You Need)
### Transformer Encoder / Decoder
트랜스포머는 크게 Encoder / Decoder로 나뉜다. 
Encoder 는 문장(Sentence)을 받아 Vector(Context)로 반환하고
Decoder는 Vector(Context)를 받아 문장(Senetence)로 반환한다.

![[attachments/245172a556d681199201d510923e675d.png]]
#### Encoder 방식
![[attachments/245172a556d6814b92a1cb956cb8c669.png]]
Encoder 는 N개의 Encoder Block 으로 구성되어 있다.  (논문에서는 N = 6으로 사용했다. )
Encoder Block의 Input/output 형태는 동일하다. 어떤 Matrix 를 Input으로 받는다고 했을 때, output 역시 해당 Matrix와 같은 형태(Shape)를 갖고있다. → Shape이 바뀌지 않는다 (입력과 출력의 shape이 같다).
각 Encoder 모델은 연결되어 있다. N-1 EB 와 N EB가 연결되어 있다. 각 Input / Output Matrix Shape도 같기 때문에 전체 Encoder를 통과해도 Shape은 항상 일정하다. 그래서 같은 구조의 Block을 여러 겹 그대로 쌓을 수 있다.
Encoder Block을 여러 겹으로 쌓는 것인가? 
Encoder Block은 Input으로 들어오는 문장을 Vector화 하여 Context로 만든다, Context로 만들어진 문장은 추상화되어 더 넓은 관점으로 높은 차원에서 고려될 수 있는 정보로 바뀌고 이 과정을 반복하면 매우 높은 차원의(추상화된 정보) Context가 생성되고 더 많은 관점에서 피처들을 뽑아낼 수 있다.

문장 → 높은 차원의 Context → 보다 더 높은 차원의 Context → …. → Output

일단 이 정도로만 하고 넘어가면 될 것 같다. 
### Encoder Block
![[attachments/245172a556d681a09f14e22739ee84bc.png]]
Encoder Block은 크게 Multi-Head Attention Layer, Position-wise Feed-Forward Layer로 구성된다.
![[attachments/245172a556d681a89c68ef0fb74bb57f.png]]
Multi-Head Attention은 Attention을 여러 개 수행하는 layer이다. 
Multi-Head Attention을 이해하기 위해서는 Scaled Dot-Product Attention에 대해 먼저 알아야만 한다. Attention이라는 것은 넓은 범위의 전체 data에서 특정한 부분에 집중한다는 의미이다. 
Scaled Dot-Product Attention 자체를 줄여서 Attention 이라고 한다.
> The animal didn’t cross the street, because it was too tired.
위 문장에서 ‘it’은 무엇을 지칭하는 것일까? 
사람이라면 직관적으로 ‘animal’과 연결지을 수 있지만, 컴퓨터는 ‘it’이 ‘animal’을 가리키는지, ‘street’를 가리키는지 알지 못한다.
Attention은 이러한 문제를 해결하기 위해 두 token 사이의 연관 정도를 계산해내는 방법론이다. 
위의 경우에는 같은 문장 내의 두 token 사이의 Attention을 계산하는 것이므로, Self-Attention이라고 부른다. 반면, 
서로 다른 두 문장에 각각 존재하는 두 token 사이의 Attention을 계산하는 것을 Cross-Attention이라고 부른다.

#### Attention 모델의 기본 구조
Q, K, V
Attention 계산에는 Query, Key, Value라는 3가지 vector가 사용된다. 각 vector의 역할을 정리하면 다음과 같다.
1. Query: 입력 시퀸스에서 관련 부분을 찾으려고하는 현재의 상태 벡터 (소스)
1. Key: 관계의 연관도를 찾기 위해 Query와 비교하는데 사용되는 벡터 (타겟)
1. Value: 각 Key 위치가 실제로 전달하는 정보(내용)를 담은 벡터. 가중치는 Query와 Key의 유사도로 정해지고, Value는 그 가중치로 가중합되는 대상이다. (벨류)
#### Scaled Dot-Product Attention 상세
![[attachments/245172a556d681b5ab1cf1788b329dfc.png]]
1. Input에는 Position Encoding + Embeding된 데이터가 들어온다.
1. Linear에서는 1번 Input Matrix에 대해 차원 축소와 출력 Matrix의 모양과 맞춰주는 역할을 한다. 
1. MatMUL에서는 Query와 Key 행렬의 내적을 통해 Attention Score Matrix 를 만든다. 
  1. Attention Score Matrix 의 의미는 Key와 Query간의 유사도를 행렬로 나타내는 것이다.
1. 이후에 Scale과 SoftMax를 통해서 각 유사도의 값의 합(항목별)이 1이 되도록 SoftMax해준다.
![[attachments/245172a556d681bd8c44cfa2f0176215.png]]
![[attachments/245172a556d6819cae03d8c348f15841.png]]
마지막에 이렇게 구한 Attention 가중치 행렬을 Value Matrix와 곱해(행렬곱) Value의 가중합을 구한다. 
조금 주요 부분을 리즈너블하게 설명을 하자면
![[attachments/245172a556d681c88c80f0db574e4455.png]]
1. Matmul에서 Query와 Key 간의 유사도를 계산한다, 각 단어(토큰) 간의 유사도를 계산해서 관련 있는 부분은 더 많은 정보를, 유사도가 적은 단어(토큰)은 적은 정보를 가져간다. 
  1. 각 토큰이 전체 토큰에서 어떤 역할을 하고 어떤 토큰과 연관이 강한지 표현
1. 마지막에 Attention 가중치 행렬과 Value를 곱해, 각 토큰의 출력이 Value들의 가중합이 되도록 한다.
  1. 각 Token에 해당 Token의 전체 Token의 유사도 값을 담는다. 
  1. N번째 토큰의 경우, N번째 토큰이 전체 토큰에서 각각 어떤 중요도(Attention) 를 갖는지 나타낸다. 
  1. 1번 Matrix 현재 토큰이 전체 토큰에서 어떤 역할을 하는지에 대한 데이터를 Matrix로써, 중요한 데이터를 많이 남기고 중요하지 않은 데이터를 적게 남게한다. 
  1. 해당 토큰에 연관된(중요한) 토큰을 집중하게 한다.
1. 이걸 Multi Head 방식으로 여러 겹 쌓는 이유는 위 그림처럼 다양한 관점에서 더 복잡한 관계성을 파악할 수 있는 장점이 있기 때문이다.

## 참고

- Vaswani et al., "Attention Is All You Need" (2017): https://arxiv.org/abs/1706.03762
- [https://www.blossominkyung.com/deeplearning/transformer-mha](https://www.blossominkyung.com/deeplearning/transformer-mha)
- [https://tech.scatterlab.co.kr/vllm-implementation-details/](https://tech.scatterlab.co.kr/vllm-implementation-details/)
- [https://cpm0722.github.io/pytorch-implementation/transformer](https://cpm0722.github.io/pytorch-implementation/transformer)
- [https://namu.wiki/w/트랜스포머(인공신경망)](https://namu.wiki/w/%ED%8A%B8%EB%9E%9C%EC%8A%A4%ED%8F%AC%EB%A8%B8(%EC%9D%B8%EA%B3%B5%EC%8B%A0%EA%B2%BD%EB%A7%9D))
- [https://chonchony.tistory.com/entry/순환신경망-RNN의-문제점-기울기-소실-기울기-폭주-Gradient-Vanishing-Exploding](https://chonchony.tistory.com/entry/%EC%88%9C%ED%99%98%EC%8B%A0%EA%B2%BD%EB%A7%9D-RNN%EC%9D%98-%EB%AC%B8%EC%A0%9C%EC%A0%90-%EA%B8%B0%EC%9A%B8%EA%B8%B0-%EC%86%8C%EC%8B%A4-%EA%B8%B0%EC%9A%B8%EA%B8%B0-%ED%8F%AD%EC%A3%BC-Gradient-Vanishing-Exploding)
- [https://calmmimiforest.tistory.com/110](https://calmmimiforest.tistory.com/110)
- 병합 전 원문(Self-Attention 노트): https://www.notion.so/Transformer-Self-Attention-245172a556d6807b9422cdb0ad78e9e5

## 출처

- 원문: https://www.notion.so/Transformer-Attention-is-All-You-Need-245172a556d680ab84a0ea2242c3b1ab
- Vault path: wiki/notes/llm/Transformer-(Attention-is-All-You-Need)-분석.md
