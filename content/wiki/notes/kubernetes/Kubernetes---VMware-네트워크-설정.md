---
source: knowledge-base
origin: notion
title: "Kubernetes - 실습 환경 구성 (VMware)"
area: "Kubernetes"
tags: ["area/kubernetes", "tech/kubernetes"]
created: "2025-08-04T06:05:00.000Z"
last_edited: "2025-08-04T06:27:00.000Z"
status: published
public: true
notion_id: "245172a5-56d6-805b-bcf2-f47454883dfc"
notion_url: "https://www.notion.so/Kubernetes-VMware-245172a556d6805bbcf2f47454883dfc"
type: note
updated: 2026-12-13
aliases: ["wiki/notes/kubernetes/kubernetes---windows-환경설정", "wiki/notes/kubernetes/Kubernetes---Local(VM)에서-Worker-Node-추가"]
up: "[[wiki/mocs/Kubernetes-목차|Kubernetes]]"
---

# Kubernetes - 실습 환경 구성 (VMware)

## 요약

Windows PC에서 VMware로 쿠버네티스 실습 클러스터를 만드는 과정을 정리한 노트다. VM 3대를 준비하고 hostname을 설정한 뒤, VMware NAT 네트워크와 netplan으로 각 노드에 고정 IP를 주고, 마지막으로 기존 Worker Node를 복제해서 새 Worker Node를 클러스터에 추가하는 순서로 구성했다.

## 핵심 포인트

- 같은 OS의 VM 3대(Master 1, Worker 2)를 만들고, 각 VM에 서로 다른 hostname을 설정한다.
- VMware에서 NAT용 VMnet을 만들고 모든 노드를 그 네트워크에 연결한다.
- Ubuntu는 `/etc/netplan`의 YAML로 고정 IP를 설정하고 `sudo netplan apply`로 적용한다.
- 새 Worker Node는 기존 Worker 스냅샷을 복제한 뒤 IP를 바꾸고, `kubeadm reset` 후 Master에서 만든 join 명령으로 추가한다.

## 지식 그래프

- [[wiki/mocs/Knowledge Base|Knowledge Base]]
- [[wiki/mocs/Kubernetes-목차|Kubernetes]]

## 정리 내용

## 1. VM 준비
### Windows 로컬에서 쿠버네티스 환경 구축 방법
- VMware를 사용하여 구축했다.

### Master Node와 Worker Node 구축
- VMware에 동일한 OS 3개를 만든다.
![[attachments/245172a556d681beaa9dc0b840c04165.png]]

### 접속 방법
- 나의 경우는 VMware로 켜 놓고 로컬 터미널(파워쉘)에서 ssh로 접속해서 사용 중이다.
- (Windows 11의 경우 터미널 구성이 잘 되어 있어서 VMware 콘솔보다 편함)
![[attachments/245172a556d6816bb0c1d3524bcd0bb9.png]]

### 각 OS Hostname설정
- 아래는 master노드에 master0라는 호스트네임을 설정하는 방법이다.
- 각 워커노드도 똑같이 설정한다.
```bash
sudo hostnamectl set-hostname master0
sudo vim /etc/hosts
	# 기존 호스트 이름에서 바꾼 호스트 이름으로 적용 후 저장
```
![[attachments/245172a556d681c6a49dfeaf6288c522.png]]

## 2. 네트워크 설정 (고정 IP)
### vmware 고정 IP설정
- Ubuntu, CentOS 등 여러 OS와 버전마다 방법이 다르다. 아래는 Ubuntu(netplan) 기준이다.

### VMWARE 네트워크 NAT설정
![[attachments/245172a556d681b88545efc70d5bd5ae.png]]

![[attachments/245172a556d68160ac17c1f4cbce1e27.png]]
![[attachments/245172a556d6811a8cb1cef0abc1a808.png]]

### 각 Node들 Setting
![[attachments/245172a556d68106aa9afb255bbeaae4.png]]

- NAT설정한 VMnet을 연결한다.
![[attachments/245172a556d681dfa420c7a3ae295f17.png]]

### NetPlan 구성
- /etc/netplan 폴더에 있는 yaml을 고쳐준다.
```bash
# Let NetworkManager manage all devices on this system
network:
  ethernets:
          ens33:
                  dhcp4: no
                  dhcp6: no
                  addresses:
                  - 192.168.75.151/24
                  gateway4: 192.168.75.2
                  nameservers:
                           addresses: [8.8.8.8]
  version: 2
```
- addresses 부분은 본인이 원하는 고정 IP다.
- gateway는 위에서 얻었던 IP값을 가져오면 된다.
- dhcp는 IP 동적할당으로 생각하면 된다 → 따라서 no 옵션
- nameservers는 DNS서버다. 8.8.8.8은 google public DNS 서버다.

> [!note] `gateway4`는 최신 netplan에서 deprecated 되었다. 적용 시 경고가 나오면 `gateway4` 대신 아래처럼 `routes`로 기본 게이트웨이를 지정하면 된다.
> ```yaml
> routes:
>   - to: default
>     via: 192.168.75.2
> ```

### Netplan 적용
```bash
sudo netplan apply
```

## 3. 클러스터 구성 - Worker Node 추가
#### Master Node와 기존에 이미 Worker Node가 있는 경우입니다
VMware Pro 환경
1. 기존 WorkerNode의 스냅샷을 복사해서 열어준다
![[attachments/245172a556d681a69129daf4668b3021.png]]
1. Workstation에서 스냅샷을 열어준다
![[attachments/245172a556d68171a83bc28a243243c1.png]]
1. 기존 Node들을 종료하고 새로운 Node를 실행한다.
1. 네트워크 설정이 있었다면 바꿔준다.
  1. 고정 IP를 할당해서 바꿔줘야 했다. (위의 NetPlan 구성 참고)
  ![[attachments/245172a556d681f6a430f6fd5b4f3d4c.png]]
1. kubeadm 초기화
```bash
kubeadm reset
```
1. Master Node로 돌아가서 token을 생성한다.
```bash
kubeadm token create -h #도움말
kubeadm token create --print-join-command #토큰 명령어
--> 결과값을 새로 생성한 Node에 복붙해주면 된다
```
```shell
root@master0:~# kubeadm token create --print-join-command
kubeadm join <MASTER_IP>:6443 --token <TOKEN> --discovery-token-ca-cert-hash sha256:<HASH>
```

> [!note] VM을 복제하면 hostname도 그대로 복사된다. 노드 이름이 겹치지 않도록 새 노드의 hostname을 위의 "각 OS Hostname설정"처럼 바꿔 준 뒤 join 하는 것이 좋다. kubeadm 문서에서도 노드마다 MAC 주소와 product_uuid가 달라야 한다고 안내한다.

## 출처

- 원문: https://www.notion.so/Kubernetes-VMware-245172a556d6805bbcf2f47454883dfc
- 원문(windows 환경설정): https://www.notion.so/kubernetes-windows-245172a556d6807caa01e85b9f194d36
- 원문(Worker Node 추가): https://www.notion.so/Kubernetes-Local-VM-Worker-Node-245172a556d6807ba34bd310079ee4bc
- Vault path: wiki/notes/kubernetes/Kubernetes---VMware-네트워크-설정.md
