<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=ETF-Project&amp;view=doc&amp;file=2%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

<a name="-관측값을-그대로-확인하는-장기투자-대시보드"></a>

# 관측값을 확인하는 장기투자 대시보드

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

1차의 Chronos-2 이어 학습과 원화 100 만 원 모의 원장을 유지하면서 수치 표시와 화면 조작을 보완했습니다.  
백분율 요약은 소수 둘째 자리 아래를 버리며, 원비율과 전체 정밀도는 ‘저장 원값 보기’에서 확인합니다.  
화면의 요약 표시 때문에 원본 결과를 고치지 않습니다.

2차 서버는 `../1차/src`의 기존 엔진을 사용하며, 가중치·원장·환경도 1차에 그대로 보관합니다.  
2차는 화면과 서버 진입 점의 후속 차수이며 새 모델 학습 실험을 뜻하지 않습니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 실행

프로젝트 전체 폴더 구조를 유지한 상태에서 [최종 실행 파일](../최종/대시보드%20실행.cmd)을 실행합니다.  
기존 학습 작업이 실행 중이면 중복 학습을 시작하지 않습니다.  
같은 포트의 기존 서버가 있으면 실행 전에 현재 서버를 확인해야 합니다.

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 바뀐 동작

- 백분율과 표시 자릿수를 십진 표현에서 잘라 표시하고, 원값 스냅샷을 사용자가 직접 갱신합니다.
- 작은 화면에서도 테마를 전환하고 검증 표에 키보드로 접근할 수 있도록 보완합니다.
- loopback·출처 검사·비공개 파일 차단·실주문 경로 없음 경계는 유지합니다.

[상세 설명](docs/2차%20상세.md) · [전체 차수](docs/REVISION_INDEX.md) · [직전 전체 비교](docs/2차%20전체%20비교.md)

투자수익 우위나 모든 미래 결함의 부재를 주장하지 않습니다.  
무료 일봉은 실시간 호가가 아니며, 반복한 같은 표본은 새로운 독립 표본이 아닙니다.  
실제 토스 주문은 연결하지 않습니다.
