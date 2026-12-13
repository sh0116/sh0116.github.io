---
source: knowledge-base
origin: notion
title: "Kubernetes - Storage "
area: "Kubernetes"
tags: ["area/kubernetes", "tech/kubernetes"]
created: "2025-08-04T06:05:00.000Z"
last_edited: "2025-08-04T06:27:00.000Z"
status: published
public: true
notion_id: "245172a5-56d6-8085-a3b6-c209275e551f"
notion_url: "https://www.notion.so/Kubernetes-Storage-245172a556d68085a3b6c209275e551f"
type: note
updated: 2026-12-13
aliases: ["wiki/notes/kubernetes/Kubernetes---rook-ceph"]
up: "[[wiki/mocs/Kubernetes-목차|Kubernetes]]"
---

# Kubernetes - Storage 

## 요약

쿠버네티스에서 컨테이너가 데이터를 저장하고 공유하는 방법인 볼륨(Volume)을 정리한 노트다. 볼륨의 종류(임시, 로컬, 네트워크), emptyDir로 pod 안의 컨테이너끼리 파일을 공유하는 방법, 그리고 온프레미스에서 Ceph 스토리지를 쿠버네티스에 올려 쓰게 해 주는 Rook-Ceph을 다룬다.

## 핵심 포인트

- 볼륨은 독립 오브젝트가 아니라 pod 스펙에 정의되는 pod의 구성 요소다.
- emptyDir 같은 임시 볼륨은 pod와 수명을 같이 한다. 컨테이너가 재시작되어도 데이터는 남고, pod가 삭제되면 사라진다.
- 로컬 볼륨은 노드에 묶이고, 네트워크 볼륨은 클러스터 밖 스토리지를 사용한다.
- Ceph은 블록, 오브젝트, 파일 스토리지를 모두 제공하는 분산 스토리지이고, Rook은 이를 쿠버네티스 위에서 설치하고 운영하게 해 주는 오퍼레이터다.

## 지식 그래프

- [[wiki/mocs/Knowledge Base|Knowledge Base]]
- [[wiki/mocs/Kubernetes-목차|Kubernetes]]

## 관련 노트

- [[Kubernetes---PV-&-PVC]]: pod와 수명을 분리한 영구 스토리지(PersistentVolume, PersistentVolumeClaim)

## 정리 내용

## 쿠버네티스 Storage 개념
#### 볼륨(Volume)
- 컨테이너가 외부 스토리지에 액세스하고 공유하는 방법이다.
- POD의 컨테이너에는 고유의 분리된 파일 시스템이 존재한다.
- Volume은 POD의 컴포넌트이며 POD의 스펙에 의해 정의된다.
- 독립적인 쿠버네티스의 오브젝트가 아니며 스스로 생성, 삭제가 불가하다.
- 각 컨테이너의 파일 시스템에 볼륨을 마운트하여 사용한다.
*(그림 생략: 저작권)*
- 임시 볼륨 :
  - pod가 삭제되면 볼륨도 같이 삭제된다. 컨테이너가 재시작되는 것만으로는 사라지지 않는다.
  - 컨테이너끼리 데이터 공유를 위한 시스템이다.
- 로컬 볼륨 :
  - 로컬 == Node
  - pod가 위치한 Node의 파일 시스템을 연동한다(예: hostPath).
  - Node가 다르면 데이터가 달라진다.
- 네트워크 볼륨 :
  - 클러스터 외부에 있는 볼륨이다.
  - NFS : Network File System 이런 류
- 네트워크 볼륨 (클라우드 종속) :
  - AWS, GCP 등등
- pod와 상관없이 데이터를 유지해야 한다면 PV/PVC를 사용한다([[Kubernetes---PV-&-PVC]]).

## EmptyDir 을 활용한 파일 시스템 공유
- emptyDir은 pod가 노드에 배치될 때 빈 디렉터리로 만들어진다.
- 같은 pod 안의 모든 컨테이너가 같은 emptyDir을 마운트해서 파일을 주고받을 수 있다.
- 수명은 pod 기준이다. 컨테이너가 죽었다 다시 떠도 데이터는 남아 있고, pod가 노드에서 제거되면 데이터도 삭제된다.
- 기본적으로 노드의 디스크를 쓰고, `medium: Memory`를 주면 메모리 기반(tmpfs)으로 만들 수 있다.
*(그림 생략: 저작권)*
### EmptyDir 연습문제
- 하나의 프로세스는 랜덤한 값을 생성 (count 이미지 사용)
- 하나의 프로세스는 랜덤한 값을 출력 (httpd이미지 사용)

## Rook-Ceph
### rook-ceph이란
- 온프레미스 환경에서 storage-class를 구성하는 도구다.
- Ceph은 여러 서버의 디스크를 묶어 하나의 분산 스토리지 클러스터를 구성하는 소프트웨어다.
  - 블록 스토리지(RBD), 오브젝트 스토리지(RGW, S3 호환 API), 파일 스토리지(CephFS)를 모두 제공한다.
- 직접 설치하는 방법도 있지만 Rook 패키지를 활용하면 쿠버네티스에서 보다 편하게 Ceph을 설치하고 관리할 수 있다.
- Rook은 쿠버네티스 오퍼레이터로 동작하며, Ceph 구성 요소를 pod로 배포하고 상태를 관리한다. CNCF Graduated 프로젝트다.

### Rook-ceph Architecture
- 아래 회색의 Application이 Ceph Application이고, Rook을 통해서 pod화하고 연결하는 과정이다.
*(그림 생략: 저작권)*

### 로컬 실습
#### 요구 사항
- Worker노드 3대 필요
- 각 Worker노드에 빈 디스크가 필요
  - 새 disk 추가 및 lsblk 확인 필요
  - 파일 시스템이 없는 빈 디스크(또는 파티션)여야 Ceph이 사용할 수 있다.

### 참고
- Rook 공식 문서: https://rook.io/docs/rook/latest/
- Kubernetes 공식 문서 - Volumes: https://kubernetes.io/docs/concepts/storage/volumes/

## 출처

- 원문: https://www.notion.so/Kubernetes-Storage-245172a556d68085a3b6c209275e551f
- 원문(rook-ceph): https://www.notion.so/Kubernetes-rook-ceph-245172a556d6805aa0add71d1bd74b41
- Vault path: wiki/notes/kubernetes/Kubernetes---Storage.md
