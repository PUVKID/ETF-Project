# ETF Project · 6차

<!-- portfolio-doc-nav:start -->

[프로젝트 개요](../README.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=ETF-Project&view=doc&file=6%EC%B0%A8%2FREADME.md)

[English · this revision](../en/docs/revisions/revision-6.md) · [레벨 1 입문](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-1) · [레벨 2 초급](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-2) · [레벨 3 중급](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-3) · [레벨 4 고급](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-4) · [레벨 5 전문가](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-5)

<!-- portfolio-doc-nav:end -->

**현재 상태:** 6차는 추가 학습 채택 여부와 운영 예측을 분리했습니다. 격리된 기존 코드 검사 87개와 최초 수집 조건을 보완한 영향 검사 5개가 통과했습니다. 새 일봉과 채택 저장본으로 예측하며, 실제 주문은 연결하지 않습니다. 과적합 부재·수익 우위는 입증되지 않았습니다.

[LEVEL 1 - Beginner](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-1) · [LEVEL 2 - Explorer](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-2) · [LEVEL 3 - Practitioner](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-3) · [LEVEL 4 - Advanced](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-4) · [LEVEL 5 - Expert](docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-5)

추가 학습이 거부되거나 새 학습 날짜가 없을 때도, **마지막으로 채택된 저장 모델이 최신 완결 일봉을 예측**하도록 수정했습니다. 5차의 가중치 보호·학습 예산·고정 검증은 유지합니다.

| 과정 | 5차의 동작 | 6차의 동작 |
| :---: | :--- | :--- |
| **추가 학습 거부** | 새 전망 발행도 생략 | 채택 저장본의 운영 예측을 학습 전에 실행 |
| **새 학습 날짜 없음** | 수집·기존 주문 처리만 지속 | 새 예측 입력이면 채택 저장본으로 예측 |
| **같은 입력 재확인** | 새 학습 예약 없음 | 저장본·문맥·자료 해시가 같으면 모델 재로드 생략 |
| **연속 실행 최초 수집** | PC 가동 시간이 수집 주기보다 짧으면 생략 가능 | 첫 루프는 수집하고 이후 6시간 간격 적용 |
| **중지·저장본 손상** | 가중치 보호 | 예측 경로도 STOP·SHA-256 확인 |

[전체 차수](docs/REVISION_INDEX.md) · [6차 상세](docs/6차%20상세.md) · [직전 전체 비교](docs/6차%20전체%20비교.md) · [사용 안내](사용%20안내.md)

## 디자인 7차를 운용 6차에 통합

**운용 엔진:** 6차가 자료 수집·학습·모의운용을 맡습니다. 아래는 7차 디자인을 6차 화면에 통합했던 당시 기록입니다. 이후 화면 서버와 실행 제어는 [9차 안내](../9차/README.md)로 이동했습니다.

| 구분 | 통합 후 동작 |
| :---: | :--- |
| **당시 화면 실행 경로** | 통합 당시 6차 서버가 8879에서 화면을 제공했습니다. |
| **화면** | 6차/web의 Astryx CSS·Rust 생성 테마·44px 조작부·라이트/다크 |
| **상태·작업 요청** | 같은 6차 서버의 기존 API로 직접 연결, 7차 프록시 의존 없음 |
| **데이터·모델** | 기존 1차 실행 환경·비공개 계좌·체크포인트 유지 |
| **실행 중인 작업** | 화면 교체를 위해 서버·학습을 중단하거나 재시작하지 않음 |
| **검사** | 동일 화면의 기존 독립 검사 재사용, 6차 제공 파일·실행 연결만 추가 확인 |

구 화면은 활성 화면에서 교체했으며 비공개 변경 이력으로만 보존했습니다. 이전 실험·원문 비교·검사 이력은 유지합니다. 화면 통합은 예측 성능·수익 개선을 입증하지 않습니다.

[화면 통합 전체 비교](docs/화면%20통합%20비교.md) · [사용 안내](사용%20안내.md)
