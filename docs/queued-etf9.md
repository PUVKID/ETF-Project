# ETF 9차 예약 / Revision 9 publication queue

| 항목 / Item | 내용 / Detail |
| :--- | :--- |
| 배정 / Allocation | 2026-12-03 슬롯 6, 기존 1–5 보존 / Slot 6; preserve slots 1–5 |
| 일정 / Schedule | 한국 시간 09:00, 실패 시 10:00 / KST 09:00; retry 10:00 |
| 등록 시점 / Registration | 오늘 09·10시 정규 실행 이후 등록. 당일 정상 workflow 재시도 대상 / Registered after today’s 09:00 and 10:00 runs; eligible for an explicit normal workflow retry today |
| 순서 / Order | 검토한 ETF 8차 재개 경계 변경 다음에 9차 적용 / Apply after the reviewed revision 8 resume-boundary bundle |
| 화면 / Dashboard | 현재 화면·용량·단계·ETA·점 설명, 한영 5수준 / Current dashboard, capacity, stages, ETA, point cards and KO/EN five levels |
| 제어 / Controls | 소유 실행 신원 검증과 대기 경계 일시정지 / Owned-instance checks and pause only at supported training-wait boundary |
| 보존 / Preserved | 6차 실제 수집·학습·모의운용, 8차 비교 / Revision 6 engine and revision 8 comparison |
| 제한 / Limits | 실제 브라우저 렌더 미검증, Chronos 중간 optimizer 연결 미적용 / Browser rendering unverified; Chronos mid-optimizer adapter unapplied |

기존 원문 해시가 맞을 때만 게시하며 빈 커밋을 만들지 않습니다. 현재 관측된 138건은 가장 진한 잔디의 참고이며 색을 보장하지 않습니다.
Publication requires matching preimages and creates no empty commits. The observed 138-contribution reference does not guarantee the darkest shade.

[한국어](https://github.com/PUVKID/ETF-Project/blob/review/9-dashboard-controls/9차/README.md) · [English](https://github.com/PUVKID/ETF-Project/blob/review/9-dashboard-controls/9차/en/README.md) · [설정 전체 비교 / Full configuration diff](queued-etf9-full.md)

예약 등록과 실제 main 게시 완료는 다릅니다. Registration is verified separately from actual default-branch publication.

정규 시간이 지난 등록은 이전 시각으로 자동 소급 실행되지 않습니다. 오늘 날짜의 항목은 정상 workflow 재시도로만 처리하고 실제 게시 결과를 별도로 확인합니다.
Registration after the regular times does not retroactively execute the schedule. A normal workflow retry can process today’s due entries; publication still requires observation.
