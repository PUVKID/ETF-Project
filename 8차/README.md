<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=ETF-Project&amp;view=doc&amp;file=8%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 8차 · 손실 진단과 전진 모의 비교

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


[LEVEL 1](../docs/읽기안내/레벨1.md) · [LEVEL 2](../docs/읽기안내/레벨2.md) · [LEVEL 3](../docs/읽기안내/레벨3.md) · [LEVEL 4](../docs/읽기안내/레벨4.md) · [LEVEL 5](../docs/읽기안내/레벨5.md)

**8차는 원래 모의계좌의 손실을 환율·환전 비용·매매 비용·가격 변화로 나누고, 같은 자금·보유로 시작하는 네 가지 규칙을 앞으로 비교합니다.**

운영 엔진과 GPU 학습은 기존 6차이며 화면 주소도 8879입니다. 비교 계좌는 8차/work에만 저장합니다.

| 방식 | 고정 규칙 | 비교 목적 |
| :---: | :--- | :--- |
| **매일 모델** | 새 유효 신호별 목표 조정 | 현재 방식의 기준 |
| **변경 폭 기준** | 변경액 25달러 이상이면서 총자산의 5% 이상 | 작은 매매 비용 억제 |
| **주간 모델** | 신호 생성 ISO 주마다 한 번, 변경액 25달러 이상 | 잦은 조정 억제 |
| **보유 유지** | 시작 보유 수량 유지, 분할·분배금 반영 | 같은 시점의 단순 보유 기준 |

모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다.

낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.

거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다.

새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다.

대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.

과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다.

환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.

[사용 안내](사용%20안내.md) · [상세](docs/8차%20상세.md) · [전체 차수](docs/REVISION_INDEX.md) · [전체 비교](docs/8차%20전체%20비교.md)
