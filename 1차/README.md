<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=ETF-Project&amp;view=doc&amp;file=1%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

<a name="-etf-project"></a>

# ETF Project

<!-- user-levels:start -->
<details>
<summary><strong>읽기 수준 선택</strong></summary>

| 레벨 | 읽는 목적 |
| :---: | :--- |
| **[LEVEL 1 - Beginner](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md)** | 목적과 입력·출력을 쉬운 말로 이해하기 |
| **[LEVEL 2 - Explorer](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md)** | 주요 기능과 전체 처리 흐름 살펴보기 |
| **[LEVEL 3 - Practitioner](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md)** | 설정·실행 순서와 결과 확인하기 |
| **[LEVEL 4 - Advanced](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md)** | 구현 선택과 조건·한계 비교하기 |
| **[LEVEL 5 - Expert](../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)** | 세부 근거와 재현 조건 검토하기 |

</details>
<!-- user-levels:end -->

10년 이상 장기 투자를 위한 로컬 학습·모의 운용 도구입니다.  
사전 학습 시계열 모델을 추가 학습하고, 단순 보유와 비교하며, 데이터 수집부터 검증까지의 실제 진행 상태를 대시보드에 표시합니다.

약 두 달간의 연속 학습을 계획하고, **가상계좌** 원금 100 만 원을 달러로 환전하여 ETF 모의 투자를 진행합니다.

평가·손익·비용은 원화로 표시하고 원화·달러 현금을 구분합니다.

기존 실제 계좌 보유 내역은 사용하지 않습니다.

같은 모델의 가중치를 계속 갱신하며, 구조를 무조건 확대하거나 모델 후보를 반복 채택하지 않습니다.

**기술 분류:** 시계열 예측 · 추가 학습 · 장기투자 모의운용 · 로컬 대시보드

[자료와 해석 범위](docs/자료와%20해석%20범위.md) · [전체 차수](docs/REVISION_INDEX.md) · [변경 기록](변경기록.md)

<a name="️-실행"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 실행

이 컴퓨터에서는 `1차`의 전용 실행 환경을 사용합니다.

서버가 켜져 있으면 [대시보드](http://127.0.0.1:8879/)를 열고, 꺼져 있으면 같은 프로젝트 `최종` 폴더의 `대시보드 실행.cmd`를 실행합니다.  
[사용 안내](사용%20안내.md)에 중지·재개 방법과 비용 재현 범위를 정리했습니다.

가중치와 전용 환경은 공개 코드에 포함하지 않습니다.

<a name="️-전체-차수"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 전체 차수

| 차수 | 자료 폴더 | 상세 설명 | 직전 비교 |
| :---: | :---: | :---: | :---: |
| **1차** | [프로그램](.) | [1차 상세](docs/1차%20상세.md) | [최초 추가 파일](docs/1차%20전체%20비교.md) |
| **최종** | [실행·안내](../최종) | [사용 안내](../최종/사용%20안내.md) | [1차에서 모은 파일](docs/최종%20구성.md) |

현재 확인된 구현 차수는 1차입니다.  
`최종`에는 검증된 실행 파일과 사용 안내만 모으고, 코드·이력·운영 자료는 1차에 보존합니다.  
신규 프로젝트이므로 이전 차수와 비교할 기준은 없습니다.

<a name="-운용-방식"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 운용 방식

무료 일봉 데이터를 수집하고 사전학습 모델 `amazon/chronos-2` 하나를 마지막 저장 가중치에서 계속 이어서 학습합니다.

모델 후보를 회차마다 교체하지 않습니다.

학습·검증·시험 구간을 시간순으로 분리하고 예측 오차는 상태 관찰용 기록으로 남깁니다.

모델의 일반 시계열 성능이 투자 수익 우위를 뜻하지 않으므로 단순 보유 성과도 참고합니다.

상시 운용은 로컬 프로세스가 실행되는 동안 수집·학습·상태 평가·모의 운용을 반복하는 방식입니다.  
화면의 1초 갱신은 무료 시세가 매 초 바뀐다는 뜻이 아닙니다.  
신규 데이터가 없는 반복 학습과 새 데이터 학습을 구분하고, 누적 학습과 마지막 저장 시각을 표시합니다.  
전원·인터넷·프로세스가 중단되면 운용도 중단됩니다.

<a name="-비공개-자료"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 비공개 자료

시세 원본, 모델 가중치, 계좌 정보, 키, 운영 기록은 공개 코드에서 제외합니다.  
대시보드는 로컬에서 실행하며 토스 계좌의 실제 주문을 전송하지 않습니다.  
실제 계좌 손익을 표시하지 않고 모의 원금 대비 손익만 계산합니다.

<a name="-성과를-읽는-기준"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 성과를 읽는 기준

- 과거 모의 성과, 운용 시작 후 실제로 쌓이는 전진 모의 기록, 가정 수익률 시나리오를 구분합니다.
- 추가 학습 손실이 낮아져도 실제 투자 수익 개선이 입증되는 것은 아닙니다.
- 동일 시험 구간의 반복 평가와 사전학습 데이터의 시점 불확실성을 공개합니다.
- 10년은 계획 기간입니다. QQQM 자체의 10년 과거 이력이 없으므로 해당 성과를 만들어 표시하지 않습니다.
- 환율·세금·실거래 호가와 체결 차이는 남습니다. 수익과 원금 보존을 보장하지 않습니다.

**논문·원고는 없는 소프트웨어 프로젝트입니다.**

PDF 논문은 포함하지 않습니다.

<a name="-확인-결과와-반영-상태"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 확인 결과와 반영 상태

핵심 단위 검사와 JavaScript 문법 검사를 구현자와 별도 검토자가 각각 수행합니다.

최초 20 단계 가중치 저장과 다음 회차에서 해당 가중치의 이어 학습·누적 단계 증가를 실제 확인했습니다.

초기 시험 MAPE는 추가 학습 약 0.7643%, 무변화 예측 약 0.7550%로 투자 우위를 입증하지 않았습니다.

최종 상시 관측에서 발견한 Windows 상태 저장 충돌은 실제 읽기 핸들로 재현하여 제한된 원자 교체 재시도와 영구 실패 검사를 추가했습니다.

무료 시세와 토스 일반 공시 비용을 사용하는 모의운용이며 세후 실계좌 재현은 아닙니다.  
2026-11-10 현재 GitHub 저장소 생성·원격 반영 확인은 대기 중입니다.  
로컬 검사 성공을 원격 반영 완료로 간주하지 않습니다.
