<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=ETF-Project&amp;view=doc&amp;file=6%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# ETF Project · 6차

**현재 상태:** 6차는 추가 학습 채택 여부와 운영 예측을 분리했습니다. 격리된 기존 코드 검사 87개와 최초 수집 조건을 보완한 영향 검사 5개가 통과했습니다. 새 일봉과 채택 저장본으로 예측하며, 실제 주문은 연결하지 않습니다. 과적합 부재·수익 우위는 입증되지 않았습니다.

[LEVEL 1 - Beginner](../docs/읽기안내/레벨1.md) · [LEVEL 2 - Explorer](../docs/읽기안내/레벨2.md) · [LEVEL 3 - Practitioner](../docs/읽기안내/레벨3.md) · [LEVEL 4 - Advanced](../docs/읽기안내/레벨4.md) · [LEVEL 5 - Expert](../docs/읽기안내/레벨5.md)

추가 학습이 거부되거나 새 학습 날짜가 없을 때도, **마지막으로 채택된 저장 모델이 최신 완결 일봉을 예측**하도록 수정했습니다. 5차의 가중치 보호·학습 예산·고정 검증은 유지합니다.

| 과정 | 5차의 동작 | 6차의 동작 |
| :---: | :--- | :--- |
| **추가 학습 거부** | 새 전망 발행도 생략 | 채택 저장본의 운영 예측을 학습 전에 실행 |
| **새 학습 날짜 없음** | 수집·기존 주문 처리만 지속 | 새 예측 입력이면 채택 저장본으로 예측 |
| **같은 입력 재확인** | 새 학습 예약 없음 | 저장본·문맥·자료 해시가 같으면 모델 재로드 생략 |
| **연속 실행 최초 수집** | PC 가동 시간이 수집 주기보다 짧으면 생략 가능 | 첫 루프는 수집하고 이후 6시간 간격 적용 |
| **중지·저장본 손상** | 가중치 보호 | 예측 경로도 STOP·SHA-256 확인 |


[전체 차수](docs/REVISION_INDEX.md) · [6차 상세](docs/6차%20상세.md) · [직전 전체 비교](docs/6차%20전체%20비교.md) · [사용 안내](사용%20안내.md)

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## 디자인 7차를 운용 6차에 통합

**현재 기준:** 실험·운용 프로젝트는 6차입니다. 디자인 7차의 최신 Astryx 화면을 6차/web에 실제 교체했으며 기본 주소는 http://127.0.0.1:8879/ 입니다. 7차 화면 서버는 이전 디자인 검토 이력이며 기본 실행 경로가 아닙니다.

| 구분 | 통합 후 동작 |
| :---: | :--- |
| **실행** | 최종/대시보드 실행.cmd → 6차/server.py → 8879 |
| **화면** | 6차/web의 Astryx CSS·Rust 생성 테마·44px 조작부·라이트/다크 |
| **상태·작업 요청** | 같은 6차 서버의 기존 API로 직접 연결, 7차 프록시 의존 없음 |
| **데이터·모델** | 기존 1차 실행 환경·비공개 계좌·체크포인트 유지 |
| **실행 중인 작업** | 화면 교체를 위해 서버·학습을 중단하거나 재시작하지 않음 |
| **검사** | 동일 화면의 기존 독립 검사 재사용, 6차 제공 파일·실행 연결만 추가 확인 |

구 화면은 활성 화면에서 교체했으며 비공개 변경 이력으로만 보존했습니다. 이전 실험·원문 비교·검사 이력은 유지합니다. 화면 통합은 예측 성능·수익 개선을 입증하지 않습니다.

[화면 통합 전체 비교](docs/화면%20통합%20비교.md) · [사용 안내](사용%20안내.md)
