---
source: knowledge-base
origin: notion
title: "Kubernetes - 네트워크 "
area: "Kubernetes"
tags: ["area/kubernetes", "tech/kubernetes"]
created: "2025-08-04T06:05:00.000Z"
last_edited: "2025-08-04T06:27:00.000Z"
status: published
public: true
notion_id: "245172a5-56d6-8080-8be4-f391a8c89163"
notion_url: "https://www.notion.so/Kubernetes-245172a556d680808be4f391a8c89163"
type: note
updated: 2026-12-13
aliases: ["wiki/notes/kubernetes/Kubernetes---Service-란", "wiki/notes/kubernetes/Kubernetes---Kube-Proxy"]
up: "[[wiki/mocs/Kubernetes-목차|Kubernetes]]"
---

# Kubernetes - 네트워크 

## 요약

쿠버네티스 네트워크를 Service와 kube-proxy 중심으로 정리한 노트다. pod IP가 바뀌어도 안정적으로 접근할 수 있게 해 주는 Service, 서비스를 노출하는 세 가지 방법(ClusterIP, NodePort, LoadBalancer), 세션 고정(sessionAffinity), 그리고 각 노드에서 Service 트래픽을 pod로 연결해 주는 kube-proxy와 그 모드(iptables, IPVS, nftables)를 다룬다.

## 핵심 포인트

- pod IP는 바뀔 수 있으므로, Service가 고정된 IP와 이름으로 pod 묶음 앞에서 로드밸런싱을 해 준다.
- ClusterIP는 클러스터 내부 전용, NodePort는 노드 포트로 노출, LoadBalancer는 외부 로드밸런서를 통해 노출한다.
- `sessionAffinity: ClientIP`로 같은 클라이언트 IP의 요청을 같은 pod로 고정할 수 있다.
- kube-proxy는 각 노드에 DaemonSet으로 떠서 Service IP:Port로 들어온 트래픽을 백엔드 pod 중 하나로 보내도록 커널 규칙을 설정한다.
- kube-proxy 모드에는 iptables, IPVS, nftables가 있다.
- 여러 서비스를 하나의 진입점으로 묶을 때는 Ingress를 쓴다.

## 지식 그래프

- [[wiki/mocs/Knowledge Base|Knowledge Base]]
- [[wiki/mocs/Kubernetes-목차|Kubernetes]]

## 관련 노트

- [[Kubernetes---CNI-pod통신]]: pod 사이의 통신과 CNI 플러그인
- [[Kubernetes---EndPoint-란]]: Service가 트래픽을 보낼 pod 목록
- [[Kubernetes---CoreDNS]]: Service 이름으로 접근하게 해 주는 클러스터 DNS
- [[Kubernetes---Ingress-란]]: 여러 Service를 하나의 진입점으로 묶는 라우터

## 정리 내용

## 개요
- 쿠버네티스 네트워크는 크게 세 층으로 나눠 볼 수 있다.
  - pod 간 통신: 모든 pod가 고유 IP를 갖고 NAT 없이 통신한다. CNI 플러그인이 구현한다([[Kubernetes---CNI-pod통신]]).
  - Service: 바뀌는 pod IP 앞에 고정된 IP와 DNS 이름을 두고 로드밸런싱한다. 각 노드의 kube-proxy가 구현한다.
  - 외부 노출: NodePort, LoadBalancer, Ingress로 클러스터 밖에서 들어오는 트래픽을 받는다.

## Service
### Services
- 외부 클라이언트가 몇 개이든지 프론트엔드 pod로 연결한다.
- 프론트엔드는 다시 백엔드 데이터베이스로 연결한다.
- pod의 IP가 변경될 때마다 재설정하지 않도록 해야 한다.
- → 결론 : 로드밸런싱 기능
*(그림 생략: 저작권)*
- Service는 label selector로 대상 pod를 고르고, 실제 대상 pod 목록은 EndpointSlice(Endpoints)로 관리된다([[Kubernetes---EndPoint-란]]).
- 클러스터 안에서는 CoreDNS 덕분에 IP 대신 `<서비스명>.<네임스페이스>.svc.cluster.local` 같은 이름으로 접근할 수 있다([[Kubernetes---CoreDNS]]).

### 서비스를 노출하는 세가지 방법
- ClusterIP(기본형태) : pod들이 클러스터 내부의 다른 리소스들과 통신할 수 있도록 하는 가상의 클러스터 전용 IP
- NodePort : 노드의 자체 포트를 사용하여 pod로 리다이렉션
- LoadBalancer : 외부 게이트웨이를 사용하여 노드 포트로 리다이렉션

### ClusterIP
- k8s cluster 안쪽에 위치한 Service다.
- 클러스터 내부 전용이다.
- 외부와 통신하려면 NodePort나 LoadBalancer 서비스가 필요하다.

![[attachments/245172a556d68175a8f7c20d7e7e1060.png]]

### NodePort
- 실제 VM 노드의 특정 Port를 뚫는다.
- 개방된 Port를 통해 Pod에 접근 가능하다.
- 실제 분산 네트워크 환경을 구축한다고 가정할 때, VM 환경이 오토 스케일링된다면 node의 EndPoint를 관리해야 하는 문제점이 생긴다. → 로드밸런서가 해결

![[attachments/245172a556d681438e61c9989642ad36.png]]

### LoadBalancer
- 실제로는 LoadBalancer가 분산 Node들에 정의된 NodePort를 통해 로드밸런싱을 한 후, 서비스가 pod들 사이에서 로드밸런싱을 수행한다.

![[attachments/245172a556d6819bb67de824744d7a52.png]]

### 서비스 세션 고정하기✨
> [!note] 여러 POD에 세션이 모두 다르다. 따라서 한 IP에서 들어갈 POD를 고정해주는 작업이다.

- → sessionAffinity → 세션 친밀감(?) → ClientIP를 넣으면 한 POD에 배정된다.
- 기본값은 `None`이고, `ClientIP`로 바꾸면 같은 클라이언트 IP의 요청이 같은 pod로 간다.
- 고정 유지 시간은 `sessionAffinityConfig.clientIP.timeoutSeconds`로 조절한다(기본 10800초, 3시간).

```yaml
spec:
  sessionAffinity: ClientIP
```
*(그림 생략: 저작권)*
- http-go-5768858844-p99jx로 고정된 것을 확인할 수 있다.

![[attachments/245172a556d681ea8a98d6004895fddf.png]]

## kube-proxy
### Kube Proxy
*(그림 생략: 저작권)*
- 각 Node 안쪽에 Kube-proxy가 위치한 것을 볼 수 있다.

### Kube-Proxy란
- K8s에서 Service 네트워크를 담당하는 컴포넌트이다.
- 각 Node에 Proxy가 하나씩 있고, DaemonSet 형태로 Kubernetes에 존재한다.
![[attachments/245172a556d68154a2bbed32d8ab6583.png]]
*(그림 생략: 저작권)*
- 클라이언트(사용자)가 쿠버네티스 API로 정의한 서비스에 연결할 수 있도록 해주는 역할을 한다.
- 서비스의 IP와 Port로 들어온 접속을 서비스를 지원하는 POD 중 하나로 연결해 준다.
- API 서버에서 Service와 EndpointSlice 변화를 지켜보다가, 바뀔 때마다 노드의 커널 규칙을 다시 맞춘다.
- 패킷을 kube-proxy 프로세스가 직접 받아서 넘기는 것이 아니라, 커널 규칙을 설정해 두면 커널이 목적지를 pod IP로 바꿔서 보내는 방식이다.
*(그림 생략: 저작권)*
- 커널 iptables를 활용하여 연결한다.
![[attachments/245172a556d6814f87f7d9e9ea50a25c.png]]

### kube-proxy 모드
- iptables
  - 리눅스에서 오랫동안 기본으로 쓰인 모드다.
  - Service마다 iptables 규칙(NAT 체인)을 만들어 목적지를 백엔드 pod 중 하나로 바꾼다.
  - Service와 pod가 아주 많아지면 규칙 수가 늘어나 갱신과 처리 비용이 커진다.
- IPVS
  - 커널의 IPVS(L4 로드밸런서)를 사용한다.
  - 해시 테이블 기반이라 대규모 클러스터에서 iptables보다 유리했고, round robin, least connection 등 여러 분산 알고리즘을 고를 수 있다.
- nftables
  - iptables의 후속인 nftables를 사용하는 모드다.
  - iptables 모드의 성능과 확장성 문제를 개선하기 위해 추가되었고, v1.33에서 GA가 되었다.
- 참고로 Cilium처럼 eBPF 기반 CNI는 kube-proxy 없이 Service 로드밸런싱을 직접 처리하는 모드도 제공한다.

## 인그레스 Ingress 개념
- 여러 개의 서비스가 있는 실제 서비스라고 가정하자.
- 각 기능마다 로드밸런서를 각각 정의해야 하는 것인가?
- Ingress는 서비스의 종류가 아닌, 서비스를 하나로 묶는 스마트 라우터 역할을 수행한다.
- 즉 하나의 LoadBalancer에서 여러 서비스를 노출할 수 없는 한계를 해결하는 것이 Ingress이다.
- 자세한 내용은 [[Kubernetes---Ingress-란]]에 정리했다.
![[attachments/245172a556d681b982afeab5487030a8.png]]

### Reference
- https://velog.io/@hoonki/%EC%BF%A0%EB%B2%84%EB%84%A4%ED%8B%B0%EC%8A%A4-%EC%84%9C%EB%B9%84%EC%8A%A4ClusterIP-NodePort-LoadBalancer%EC%99%80-%EC%9D%B8%EA%B7%B8%EB%A0%88%EC%8A%A4
- Kubernetes 공식 문서 - Service: https://kubernetes.io/docs/concepts/services-networking/service/
- Kubernetes 공식 문서 - Virtual IPs and Service Proxies: https://kubernetes.io/docs/reference/networking/virtual-ips/

## 출처

- 원문: https://www.notion.so/Kubernetes-245172a556d680808be4f391a8c89163
- 원문(Service): https://www.notion.so/Kubernetes-Service-245172a556d680f5931af3242116e52f
- 원문(Kube-Proxy): https://www.notion.so/Kubernetes-Kube-Proxy-245172a556d6809b8200c04b44cc3481
- Vault path: wiki/notes/kubernetes/Kubernetes---네트워크.md
