---
source: knowledge-base
origin: notion
title: "Kubernetes - CNI pod통신 "
area: "Kubernetes"
tags: ["area/kubernetes", "tech/kubernetes"]
created: "2025-08-04T06:05:00.000Z"
last_edited: "2025-08-04T06:27:00.000Z"
status: published
public: true
notion_id: "245172a5-56d6-8015-a6a8-fac6e4eca7f6"
notion_url: "https://www.notion.so/Kubernetes-CNI-pod-245172a556d68015a6a8fac6e4eca7f6"
type: note
updated: 2026-12-13
up: "[[wiki/mocs/Kubernetes-목차|Kubernetes]]"
---

# Kubernetes - CNI pod통신 

## 요약

CNI(Container Network Interface)가 무엇인지, 쿠버네티스 네트워크 모델이 pod에 무엇을 요구하는지, 그리고 같은 노드와 다른 노드에 있는 pod가 실제로 어떻게 통신하는지 정리한 노트다. 대표적인 CNI 플러그인(Calico, Cilium, Flannel, AWS VPC CNI)의 특징도 함께 정리했다.

## 핵심 포인트

- CNI는 컨테이너 네트워크를 설정하는 표준 스펙과 그 스펙을 구현한 플러그인들로 이루어진다.
- 쿠버네티스는 pod 네트워크를 직접 구현하지 않고, 컨테이너 런타임이 CNI 플러그인을 호출해 pod 네트워크를 구성한다.
- 모든 pod는 고유한 IP를 받고, 노드가 달라도 NAT 없이 서로 통신할 수 있어야 한다.
- 같은 노드에서는 veth pair와 브리지(또는 라우팅)로, 다른 노드 사이에서는 오버레이(VXLAN 등)나 라우팅(BGP 등)으로 트래픽을 전달한다.
- Weave Net은 Weaveworks가 2024년에 문을 닫으면서 더 이상 유지보수되지 않는다.

## 지식 그래프

- [[wiki/mocs/Knowledge Base|Knowledge Base]]
- [[wiki/mocs/Kubernetes-목차|Kubernetes]]
- 관련 노트: [[Kubernetes---네트워크]]

## 정리 내용

## CNI란
- CNI(Container Network Interface)는 CNCF 프로젝트로, 컨테이너의 네트워크 인터페이스를 설정하는 방법을 정한 스펙과 라이브러리다.
- 실제 네트워크 구성은 스펙을 구현한 CNI 플러그인(실행 파일)이 담당한다.
- 동작 흐름
  - kubelet이 pod 생성을 요청하면 컨테이너 런타임(containerd, CRI-O 등)이 pod의 네트워크 네임스페이스를 만든다.
  - 런타임은 노드의 CNI 설정(보통 `/etc/cni/net.d`)을 읽고, 플러그인 바이너리(보통 `/opt/cni/bin`)를 호출한다.
  - 플러그인은 pod에 인터페이스를 붙이고 IP를 할당(IPAM)하고 라우트를 설정한다. pod가 삭제되면 같은 방식으로 정리한다.
- 쿠버네티스에는 기본 CNI가 포함되어 있지 않다. kubeadm으로 클러스터를 만들면 CNI 플러그인을 따로 설치해야 하고, 설치 전에는 노드가 NotReady 상태로 남는다.

## 쿠버네티스 네트워크 모델
- 모든 pod는 클러스터 안에서 고유한 IP를 하나씩 받는다.
- pod는 다른 노드에 있는 pod와도 NAT 없이 pod IP 그대로 통신할 수 있어야 한다.
- 노드의 에이전트(kubelet 등)는 그 노드의 모든 pod와 통신할 수 있어야 한다.
- 같은 pod 안의 컨테이너들은 네트워크 네임스페이스를 공유하므로 `localhost`로 서로 통신한다.
- 쿠버네티스는 이 요구사항만 정하고, 실제 구현은 CNI 플러그인에 맡긴다.

## pod 간 통신 방식
### 같은 노드의 pod 간 통신
- pod마다 veth pair가 만들어진다. 한쪽 끝은 pod 안의 `eth0`, 다른 쪽 끝은 노드(호스트) 네임스페이스에 있다.
- 호스트 쪽 veth는 리눅스 브리지(예: `cni0`)에 연결되거나, 플러그인에 따라 브리지 없이 호스트 라우팅 테이블로 연결된다.
- 같은 노드의 pod끼리는 이 브리지나 호스트 라우팅을 거쳐 바로 통신한다.

### 다른 노드의 pod 간 통신
- 보통 노드마다 pod용 IP 대역(pod CIDR)이 나뉘어 있고, 목적지 pod IP가 어느 노드에 있는지 알아야 패킷을 보낼 수 있다.
- 오버레이 방식
  - pod 패킷을 노드 IP 기반 패킷으로 한 번 더 감싸서(캡슐화) 보낸다. VXLAN, IP-in-IP 등이 있다.
  - 밑단 네트워크가 pod IP를 몰라도 동작해서 구성이 쉽지만, 캡슐화 오버헤드가 있다.
- 라우팅 방식
  - 각 노드의 pod CIDR을 라우팅 정보로 교환해서 캡슐화 없이 pod IP로 바로 전달한다. BGP가 대표적이다.
  - 오버헤드가 적지만, 밑단 네트워크가 이 라우팅을 허용해야 한다.
- 클라우드 네이티브 방식
  - pod에 클라우드 VPC의 실제 IP를 직접 할당해서, VPC 네트워크가 pod IP를 그대로 라우팅한다(AWS VPC CNI 등).

## CNI 플러그인
- pod끼리 통신을 하려면 CNI 플러그인이 필요하다.
- ACI, AOS, AWS VPC CNI, CNI-Genie, GCE, Weave Net, Calico 등이 있다.

### 대표 플러그인
- Calico
  - BGP 기반 라우팅을 기본으로 하고, 필요하면 IP-in-IP나 VXLAN 오버레이도 쓸 수 있다.
  - NetworkPolicy를 지원해서 pod 간 트래픽 제어에 많이 쓰인다.
- Cilium
  - 리눅스 커널의 eBPF로 패킷 처리를 구현한다.
  - L3/L4뿐 아니라 L7 수준 정책, 관측(Hubble)을 지원하고, kube-proxy를 대체하는 모드도 있다.
- Flannel
  - 구성이 단순한 오버레이 네트워크로, 기본 백엔드는 VXLAN이다.
  - 자체적으로 NetworkPolicy를 지원하지 않아서 정책이 필요하면 다른 도구와 함께 쓴다.
- AWS VPC CNI
  - EKS 기본 CNI로, 노드의 ENI에 붙은 VPC IP를 pod에 직접 할당한다.
  - 오버레이가 없어 VPC 안에서 pod IP로 바로 통신할 수 있지만, 노드당 pod 수가 ENI/IP 한도의 영향을 받는다.

#### Weave Net 사용
- 실습 당시에는 Weave Net을 설치해서 사용했다.
- Weave Net을 만든 Weaveworks가 2024년에 문을 닫으면서 Weave Net은 더 이상 유지보수되지 않는다. 새로 구성한다면 Calico, Cilium, Flannel 같은 다른 플러그인을 쓰는 것이 좋다.
![[attachments/245172a556d6817d8553c2b289ced6cb.png]]

## 참고
- Kubernetes 공식 문서 - Cluster Networking: https://kubernetes.io/docs/concepts/cluster-administration/networking/
- Kubernetes 공식 문서 - Services, Load Balancing, and Networking: https://kubernetes.io/docs/concepts/services-networking/
- CNI GitHub: https://github.com/containernetworking/cni

## 출처

- 원문: https://www.notion.so/Kubernetes-CNI-pod-245172a556d68015a6a8fac6e4eca7f6
- Vault path: wiki/notes/kubernetes/Kubernetes---CNI-pod통신.md
