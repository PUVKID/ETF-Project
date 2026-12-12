<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=ETF-Project&amp;view=doc&amp;file=4%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 4차·전체 제공 이력과 이어 학습

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


4차는 준비 본입니다.

전체 이력 수집과 학습 입력 구성·코드 검사는 마쳤지만, 4차의 실제 모델 추가 학습과 운용 전환은 검증하지 못했습니다. 현재 연속 운용과 최종 실행 파일은 기존 3차를 유지합니다.

아래 4차 학습 설명은 구현된 준비 본의 동작이며 실행 완료나 성능 향상을 뜻하지 않습니다.

기존 Chronos-2 마지막 가중치와 모의 원장을 이어 사용하며 15개 ETF와 환율의 수집 가능한 전체 일봉을 학습 자료로 확보합니다.

[상세 설명](docs/4차%20상세.md) · [직전 전체 비교](docs/4차%20전체%20비교.md) · [사용 안내](사용%20안내.md)

| 항목 | 4차의 범위 |
| :---: | :--- |
| **입력** | 15개 ETF와 KRW=X의 수집 가능한 전체 일봉 |
| **과거 학습** | 자산별 2024-06-03 이하 |
| **고정 검증** | 2024-06-04~2025-08-21, 모든 자산 학습에서 제외 |
| **고정 시험** | 2025-08-22~2026-11-06, 모든 자산 학습에서 제외 |
| **이후 학습** | 2026-11-06 초과, 과거 구간과 별도 시계열 |
| **모델·계좌** | 기존 Chronos-2 마지막 가중치와 가상 원금 100 만 원 원장 유지 |

전체 제공 이력을 요청해 2020년 이전에 빠진 ETF 이력과 제공되는 2000년 이전 이력도 포함합니다.

실제 제공 기간과 수집 가능 여부는 종목마다 다릅니다.

기존 평가의 세 ETF는 고정된 조정 가격 원본을 우선 합니다.

KRW=X는 독립 단변량 학습이며 ETF 공변량 또는 인과 학습이 아닙니다.

학습 허용 구간을 분리해 평가 구간을 가로지르지 않습니다.

짧은 시계열의 학습 가능 여부는 실제 실행 결과로 확인해야 합니다.

실제 주문은 전송하지 않습니다. 수집과 학습의 반복은 독립 표본 수나 투자 수익 우위를 뜻하지 않습니다. 4차 성과는 아직 측정되지 않았습니다. [사용 안내](사용%20안내.md) · [전체 비교](docs/4차%20전체%20비교.md)
