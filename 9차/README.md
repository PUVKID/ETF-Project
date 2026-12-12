<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=ETF-Project&amp;view=doc&amp;file=9%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# ETF 현재 운용 화면 · 9차

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


**한국어** · [English](en/README.md)

<div align="center">

[LEVEL 1](docs/읽기안내/레벨1.md) · [LEVEL 2](docs/읽기안내/레벨2.md) · [LEVEL 3](docs/읽기안내/레벨3.md) · [LEVEL 4](docs/읽기안내/레벨4.md) · [LEVEL 5](docs/읽기안내/레벨5.md)

</div>


**2026-12-03 현재 서비스 주소는 http://127.0.0.1:8879/ 입니다. 9차는 화면 서버와 외부 제어를 담당하고, 실제 수집·학습·모의운용은 기존 6차, 별도 전진 비교는 8차가 계속 담당합니다. 실계좌 주문은 연결하지 않습니다.**

화면에는 사용자가 지정한 12차 전체 배치·헤더·본문 카테고리·글꼴·크기·표·선택창·점 설명 카드에, 18차 실제 진행량·비교·여유 용량·ETA 표현만 더했습니다.

각 카테고리는 주소의 해시로 전환합니다. 그래프의 실제 점은 포커스·방향키·클릭·터치로 설명을 열고 Escape로 닫습니다. 다른 연구의 사진이나 결과 수치는 사용하지 않습니다.

`최종/대시보드 실행.cmd`는 이 화면만 엽니다. 화면 서버 시작은 연구 시작이나 사용자 중지 해제와 다릅니다. 동일 실행 재개와 종료 후 완료 가중치에서 새 시작도 구분합니다. 일시정지는 학습 대기 경계에서만 가능하며 수집 I/O 완료를 보장하지 않는 메모리 보존 방식입니다. 중지는 협조적으로 처리합니다.

진행률은 실제 단계와 분모가 있을 때만, ETA는 충분한 현재 관측 속도가 있을 때만 표시합니다. 중지·오류·일시정지·연결 이상에서는 ETA를 계산하지 않습니다.

새 학습과 복원 횟수는 기존 실행에 계측이 없어 미계측으로 표시합니다. 엄격한 복구 라이브러리는 격리 검사했지만 현재 Chronos 학습의 중간 optimizer 복구 연결은 미적용이며 기존 완료 가중치만 재사용합니다.

제어 회귀 10개, 실제 격리 프로세스·HTTP 경계 2개, 별도 독립 실행 경계·HTTP·용량 검사와 JavaScript 계약 검사를 통과했습니다. 배포 전후 기존 연구 프로세스 6개의 PID·생성시각, 학습 소스, 완료 저장본, 사용자 중지 상태가 같음을 확인했습니다.

실제 연구를 멈추는 시험은 하지 않았습니다.

실제 브라우저의 라이트·다크·모바일 렌더 확인은 이 세션의 기존 보안 접근 차단으로 미완료입니다. DOM 계약 검사는 렌더링 검증을 대신하지 않습니다. `work/`와 `evidence/`는 운영·검증 비공개 자료입니다.
