# Reviewed publication queue · 검증된 변경의 날짜별 게시

| 항목 / Item | 동작 / Behavior |
| :--- | :--- |
| 일일 목표 / Daily target | 현재 가장 진한 색으로 관측된 최소 138건을 배정 목표로 사용. 고정 임계값·색 보장 아님 / An observed target, not a guaranteed color threshold |
| 단위 / Unit | 실제로 검증된 변경 묶음. 파일·공백을 기여 수 목적으로 쪼개지 않음 / Real reviewed change sets |
| 시간 / Schedule | 한국 시간 09:00, 실패 시 10:00 재시도 / KST 09:00, retry 10:00 |
| 대기 / Waiting | 한도 초과분은 다음 날짜 슬롯으로 예약. 예정 시각 전 기본 브랜치에 적용하지 않음 / Excess is assigned to the next date |
| 재시도 / Retry | 성공한 묶음과 이미 반영된 변경은 중복·빈 커밋을 만들지 않음 / No duplicate or empty commits |
| 충돌 / Conflict | 원래 파일 해시와 다르면 중단하고 재검토 / Concurrent changes are preserved |
| 실행 / Runtime | GitHub Actions에서 저장된 코드만 실행. Codex·OpenAI 호출 없음 / No Codex or OpenAI tokens |
| 한계 / Limits | 게시할 실제 변경이 부족하면 목표 기여 수를 채우지 못함. GitHub 반영 지연·실패 가능 / Availability and scheduling are not guaranteed |

Daily allocation: [calendar](https://github.com/PUVKID/PUVKID/blob/main/.github/publication-calendar.json).
Queued payload branches are public staging data; their changes enter the default branch only when due. The existing daily status report is separate from this publication queue.
