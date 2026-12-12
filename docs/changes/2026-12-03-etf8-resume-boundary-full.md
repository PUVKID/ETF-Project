# Full comparison

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


**Baseline**: `2fbdf8ce2b8c522755e14f67e30260f6d7ae679a`. This comparison file itself is excluded.

~~~~~diff
diff --git "a/8\354\260\250/README.md" "b/8\354\260\250/README.md"
index cc04493..e564d35 100644
--- "a/8\354\260\250/README.md"
+++ "b/8\354\260\250/README.md"
@@ -13,7 +13,7 @@
 
 모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다. 낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.
 
-거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. PC 종료·절전 중 관측을 소급 체결하지 않습니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
+거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. 새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다. 대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
 
 과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다. 환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.
 
diff --git "a/8\354\260\250/docs/8\354\260\250 \354\203\201\354\204\270.md" "b/8\354\260\250/docs/8\354\260\250 \354\203\201\354\204\270.md"
index 57fa3c4..801c576 100644
--- "a/8\354\260\250/docs/8\354\260\250 \354\203\201\354\204\270.md"	
+++ "b/8\354\260\250/docs/8\354\260\250 \354\203\201\354\204\270.md"	
@@ -17,7 +17,7 @@
 
 모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다. 낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.
 
-거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. PC 종료·절전 중 관측을 소급 체결하지 않습니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
+거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. 새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다. 대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
 
 과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다. 환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.
 
@@ -38,7 +38,7 @@
 
 모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다. 낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.
 
-거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. PC 종료·절전 중 관측을 소급 체결하지 않습니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
+거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. 새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다. 대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
 
 과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다. 환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.
 
@@ -59,7 +59,7 @@
 
 모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다. 낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.
 
-거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. PC 종료·절전 중 관측을 소급 체결하지 않습니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
+거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. 새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다. 대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
 
 과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다. 환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.
 
@@ -80,7 +80,7 @@ Python은 원본 JSON 읽기·별도 상태 조정·저장·보고를 맡고, Ru
 
 모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다. 낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.
 
-거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. PC 종료·절전 중 관측을 소급 체결하지 않습니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
+거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. 새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다. 대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
 
 과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다. 환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.
 
@@ -101,7 +101,7 @@ Python은 원본 JSON 읽기·별도 상태 조정·저장·보고를 맡고, Ru
 
 모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다. 낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.
 
-거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. PC 종료·절전 중 관측을 소급 체결하지 않습니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
+거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. 새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다. 대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
 
 과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다. 환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.
 
diff --git "a/8\354\260\250/test_resume_boundaries.py" "b/8\354\260\250/test_resume_boundaries.py"
new file mode 100644
index 0000000..0eff58b
--- /dev/null
+++ "b/8\354\260\250/test_resume_boundaries.py"
@@ -0,0 +1,60 @@
+"""합성 계좌로 재개 경계만 검사한다. 실제 원장·시세·서버를 사용하지 않는다."""
+from copy import deepcopy
+import importlib.util
+import json
+import os
+from pathlib import Path
+import tempfile
+import unittest
+from unittest.mock import patch
+
+ROOT=Path(__file__).resolve().parent
+_temporary=tempfile.TemporaryDirectory(prefix='etf-resume-fixture-')
+with patch.dict(os.environ,{'ETF_PRIVATE_DIR':_temporary.name}):
+    spec=importlib.util.spec_from_file_location('resume_fixture',ROOT/'검사.py')
+    fixture_module=importlib.util.module_from_spec(spec);spec.loader.exec_module(fixture_module)
+lab=fixture_module.lab
+
+class ResumeBoundaries(unittest.TestCase):
+    def setUp(self):
+        self.network=patch('socket.socket',side_effect=AssertionError('합성 검사에서 외부 연결 금지'))
+        self.network.start();self.addCleanup(self.network.stop)
+        self.account,self.market,self.signal,self.quote=fixture_module.fixture()
+        self.fx={'rate':1.,'as_of':'2026-12-01'}
+        self.state=lab.seed(self.account,self.market,'2026-12-02T14:29:00+00:00')
+        lab.advance(self.state,self.signal,self.market,{'quotes':{}},self.fx,'2026-12-02T14:30:00+00:00')
+    def run_at(self,time,quote=None,stopped=False):
+        return lab.advance(self.state,self.signal,self.market,self.quote if quote is None else quote,self.fx,'2026-12-02T'+time+'+00:00',stopped=stopped)
+    def assert_no_fill(self):
+        self.assertTrue(all(not a['trades']for a in self.state['accounts'].values()))
+    def test_stop_release_survives_json_and_rejects_pause_bar(self):
+        self.run_at('14:32:10',stopped=True)
+        self.state=json.loads(json.dumps(self.state))
+        self.run_at('14:40:00');self.assert_no_fill()
+    def test_new_monitor_session_rejects_pre_activation_bar(self):
+        self.state=json.loads(json.dumps(self.state));self.state['monitor_session']='previous-process'
+        self.run_at('14:32:10');self.assert_no_fill()
+    def test_legacy_saved_state_waits_for_new_complete_bar(self):
+        self.state.pop('monitor_session',None)
+        self.run_at('14:32:10');self.assert_no_fill()
+    def test_long_observation_gap_rejects_old_bar(self):
+        self.run_at('14:40:00');self.assert_no_fill()
+    def test_resume_accepts_later_bar_without_rewriting_order_or_double_fill(self):
+        order_time=self.state['accounts']['model']['orders'][0]['created_at']
+        self.run_at('14:32:10',stopped=True);self.run_at('14:40:00');self.assert_no_fill()
+        later=deepcopy(self.quote);later['quotes']['QQQM'].update(bar_start='2026-12-02T14:41:00+00:00',bar_end='2026-12-02T14:42:00+00:00',fetched_at='2026-12-02T14:42:05+00:00')
+        for time in['14:40:30','14:41:00','14:41:30']:self.run_at(time,{'quotes':{}})
+        self.run_at('14:42:10',later)
+        account=self.state['accounts']['model'];self.assertEqual(len(account['trades']),1)
+        self.assertEqual(account['orders'][0]['created_at'],order_time)
+        self.assertEqual(account['trades'][0]['executed_at'],'2026-12-02T14:42:00+00:00')
+        cash=account['cash_usd'];self.run_at('14:42:20',later)
+        self.assertEqual(len(account['trades']),1);self.assertEqual(account['cash_usd'],cash)
+    def test_regular_observations_still_fill_once_with_same_slippage(self):
+        for time in['14:30:30','14:31:00','14:31:30']:self.run_at(time,{'quotes':{}})
+        self.run_at('14:32:10')
+        self.assertEqual(len(self.state['accounts']['model']['trades']),1)
+        self.assertAlmostEqual(self.state['accounts']['model']['trades'][0]['price_usd'],100.05)
+        self.assertEqual(self.state['accounts']['hold']['trades'],[])
+
+if __name__=='__main__':unittest.main(verbosity=2)
diff --git "a/8\354\260\250/\352\262\200\354\202\254.py" "b/8\354\260\250/\352\262\200\354\202\254.py"
index 3e1a6d1..9020b55 100644
--- "a/8\354\260\250/\352\262\200\354\202\254.py"
+++ "b/8\354\260\250/\352\262\200\354\202\254.py"
@@ -27,6 +27,8 @@ class Tests(unittest.TestCase):
     def test_no_double_fill_and_slippage_applied(self):
         a,m,s,q=fixture();state=lab.seed(a,m,'2026-12-02T14:29:00+00:00');fx={'rate':1.0,'as_of':'2026-12-01'}
         lab.advance(state,s,m,{'quotes':{}},fx,'2026-12-02T14:30:00+00:00')
+        # Keep the observer active between polls while testing slippage and deduplication.
+        lab.advance(state,s,m,{'quotes':{}},fx,'2026-12-02T14:31:00+00:00')
         lab.advance(state,s,m,q,fx,'2026-12-02T14:32:10+00:00')
         self.assertEqual(len(state['accounts']['model']['trades']),1)
         trade=state['accounts']['model']['trades'][0]
diff --git "a/8\354\260\250/\354\202\254\354\232\251 \354\225\210\353\202\264.md" "b/8\354\260\250/\354\202\254\354\232\251 \354\225\210\353\202\264.md"
index 21cdb35..41677b4 100644
--- "a/8\354\260\250/\354\202\254\354\232\251 \354\225\210\353\202\264.md"	
+++ "b/8\354\260\250/\354\202\254\354\232\251 \354\225\210\353\202\264.md"	
@@ -26,7 +26,7 @@
 
 모든 후보는 기존 수수료 계산과 매수·매도 각각 불리한 5bp(0.05%) 가격을 사용합니다. 무료 지연 시세 가정이며 실제 호가차이 측정이 아닙니다. 같은 관측 가격으로 평가하고 원화 수익률·보유 대비 초과 수익률·최대 관측 낙폭을 기록합니다. 낙폭은 관측한 최고 평가액에서 떨어진 비율의 최댓값으로, 관측 사이 실제 최저가를 보장하지 않습니다.
 
-거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. PC 종료·절전 중 관측을 소급 체결하지 않습니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
+거래 수를 늘려 수익을 보장하지 않습니다. 변경 폭·주간 규칙은 기존 목표 비중과 달라지므로 상시 손실 제한이나 종목별 상한을 보장하지 않습니다. 비교 결과의 원계좌 자동 채택은 없으며 실제 증권 주문도 없습니다. 새 프로세스 시작·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백이 있으면 활성화 시각 이후 시작된 새 봉만 체결 후보로 사용합니다. 90초 이하의 관측 공백은 연속 점검으로 취급하므로 모든 짧은 절전까지 감지한다고 보장하지 않습니다. 대기 주문의 원래 생성 시각과 96시간 만료 조건은 유지합니다. 단일 프로세스 잠금과 30초 재확인을 사용하지만 OS 재부팅 자동 시작은 구성하지 않았습니다.
 
 과거 계좌 진단과 새 비교의 시작일은 다릅니다. 과거 보유 기준은 최초 세 매수와 동일 수량·초기 환전·초기 수수료를 유지하고 양쪽을 같은 최신 공통 일봉 종가와 현재 환율로 평가합니다. 환율 날짜는 해당 보고서 입력에서 확인해야 합니다. 과거 전체 기간의 백테스트 수익을 이번 모의계좌 수익과 직접 비교하지 않습니다.
 
diff --git "a/8\354\260\250/\354\240\204\353\236\265\353\271\204\352\265\220.py" "b/8\354\260\250/\354\240\204\353\236\265\353\271\204\352\265\220.py"
index e410449..1c08bec 100644
--- "a/8\354\260\250/\354\240\204\353\236\265\353\271\204\352\265\220.py"
+++ "b/8\354\260\250/\354\240\204\353\236\265\353\271\204\352\265\220.py"
@@ -10,6 +10,7 @@ from pathlib import Path
 import subprocess
 import sys
 import time
+import uuid
 
 ROOT=Path(__file__).resolve().parent
 PROJECT=ROOT.parent
@@ -31,6 +32,9 @@ RULES={
     'hold':{'name':'시작 시점 보유 유지','hold':True},
 }
 SLIPPAGE=0.0005
+MONITOR_SESSION=uuid.uuid4().hex
+# 30초 감시의 세 주기를 넘는 공백은 새 관측 활성화로 취급합니다.
+MAX_OBSERVATION_GAP_SECONDS=90
 
 def read(path):
     raw=path.read_bytes()
@@ -114,7 +118,7 @@ def seed(account, market, current, snapshot=None, fx=None):
     base.pop('fx_receipt',None)
     base['peak_value_krw']=capital;base['max_drawdown']=0.0
     base['equity_observations']=[{'observed_at':current,'value_krw':capital}]
-    return {'schema_version':1,'started_at':current,'initial_capital_krw':capital,'rules':deepcopy(RULES),'slippage_per_side':SLIPPAGE,'accounts':{k:deepcopy(base) for k in RULES},'weeks':{},'source_account_created_at':account['created_at'],'last_inputs':{},'last_error':None}
+    return {'schema_version':1,'monitor_session':MONITOR_SESSION,'execution_active_after':current,'paused_with_main':False,'started_at':current,'initial_capital_krw':capital,'rules':deepcopy(RULES),'slippage_per_side':SLIPPAGE,'accounts':{k:deepcopy(base) for k in RULES},'weeks':{},'source_account_created_at':account['created_at'],'last_inputs':{},'last_error':None}
 
 def filtered_queue(account, signal, prices, rule, current=None):
     before=len(account['orders'])
@@ -130,10 +134,32 @@ def filtered_queue(account, signal, prices, rule, current=None):
         if notional < rule.get('minimum_usd',0) or (wealth>0 and notional/wealth < rule.get('band',0)):
             order.update(status='cancelled',cancel_reason='고정한 변경 비중·금액 기준 미달',cancelled_at=signal['created_at'])
 
+def quote_after_activation(quote, active_after):
+    try:
+        start=datetime.fromisoformat(quote['bar_start'])
+        return start.tzinfo is not None and start>=active_after
+    except (KeyError,ValueError,TypeError,OverflowError):
+        return False
+
+
 def advance(state, signal, market, snapshot, fx, current, stopped=False):
     series=market['series'];prices={s:rows[-1]['raw_close'] for s,rows in series.items()}
     marks=valuation_marks(market,snapshot,current)
     if not math.isfinite(float(fx['rate'])) or fx['rate']<=0 or fx['as_of']>current[:10]:raise ValueError('유효하지 않은 환율')
+    moment=datetime.fromisoformat(current)
+    previous=datetime.fromisoformat(state.get('updated_at',state['started_at']))
+    if moment.tzinfo is None or previous.tzinfo is None or moment<previous:
+        raise ValueError('관측 시각은 시간대를 포함하고 뒤로 이동하지 않아야 합니다')
+    reason=None
+    if state.get('monitor_session')!=MONITOR_SESSION:reason='monitor_start_or_legacy_restore'
+    elif state.get('paused_with_main',False) and not stopped:reason='main_stop_released'
+    elif (moment-previous).total_seconds()>MAX_OBSERVATION_GAP_SECONDS:reason='observation_gap_over_90_seconds'
+    if reason:
+        state['execution_active_after']=current
+        state['last_activation_reason']=reason
+    state['monitor_session']=MONITOR_SESSION
+    active_after=datetime.fromisoformat(state.get('execution_active_after',state['started_at']))
+    if active_after.tzinfo is None or active_after>moment:raise ValueError('관측 활성화 시각 오류')
     for key,account in state['accounts'].items():
         apply_corporate_actions(account,series)
         rule=state['rules'][key]
@@ -154,7 +180,8 @@ def advance(state, signal, market, snapshot, fx, current, stopped=False):
                 if rule.get('weekly'):state['weeks'][key]=week_key
         if not stopped and not rule.get('hold'):
             # 같은 무료 관측에 모든 후보 공통으로 불리한 5bp를 적용합니다.
-            quotes=deepcopy(snapshot.get('quotes',{}))
+            quotes={symbol:deepcopy(quote) for symbol,quote in snapshot.get('quotes',{}).items()
+                    if quote_after_activation(quote,active_after)}
             for order in account['orders']:
                 if order['status']=='pending' and order['symbol'] in quotes:
                     quotes[order['symbol']]['price']*=1+SLIPPAGE if order['side']=='매수' else 1-SLIPPAGE
@@ -162,6 +189,7 @@ def advance(state, signal, market, snapshot, fx, current, stopped=False):
         mark_account(account,marks,fx)
         record_drawdown(account,current)
     state['updated_at']=current
+    state['paused_with_main']=bool(stopped)
     return state
 
 def write_report(state, audit, benchmark):
@@ -170,7 +198,7 @@ def write_report(state, audit, benchmark):
         rows.append({'id':k,'name':state['rules'][k]['name'],'value_krw':a['current_balance_krw'],'return':a['current_balance_krw']/state['initial_capital_krw']-1,'max_drawdown':a['max_drawdown'],'trades':len(a['trades']),'fees_krw':a['fees_krw'],'pending':sum(o['status']=='pending' for o in a['orders'])})
     hold_return=next(r['return'] for r in rows if r['id']=='hold')
     for r in rows:r['excess_return_vs_hold']=r['return']-hold_return
-    report={'updated_at':state['updated_at'],'started_at':state['started_at'],'market_as_of':state.get('market_as_of'),'quote_as_of':state.get('quote_as_of'),'initial_capital_krw':state['initial_capital_krw'],'actual_account_audit':audit,'same_initial_hold':benchmark,'candidates':rows,'last_error':state.get('last_error'),'limitations':['원래 계좌·주문·모델·설정은 수정하지 않는 별도 모의계좌','과거 최고값으로 후보를 고르지 않은 사전 고정 규칙이며 수익 우위 미입증','모든 후보는 시작 때 같은 보유·현금·환율, 추가 납입 없음','무료 지연 1분봉·실제 기존 수수료 가정에 매수/매도 각각 불리한5bp 추가; 실제 호가차이 측정 아님','밴드·주간 방식은 기존 목표 비중과 달라질 수 있으며 손실 제한·종목별 상한의 상시 준수를 보장하지 않음','비교 계좌는 실행 중일 때만 새 관측에 반응하며 PC 종료·절전 중 체결을 소급하지 않음','향후 성과와 원래11월계좌 손익을 서로 다른 기간으로 구분','레버리지·공매도·실계좌 주문 없음, 자동 원계좌 전략 전환 없음']}
+    report={'updated_at':state['updated_at'],'started_at':state['started_at'],'market_as_of':state.get('market_as_of'),'quote_as_of':state.get('quote_as_of'),'initial_capital_krw':state['initial_capital_krw'],'actual_account_audit':audit,'same_initial_hold':benchmark,'candidates':rows,'last_error':state.get('last_error'),'limitations':['원래 계좌·주문·모델·설정은 수정하지 않는 별도 모의계좌','과거 최고값으로 후보를 고르지 않은 사전 고정 규칙이며 수익 우위 미입증','모든 후보는 시작 때 같은 보유·현금·환율, 추가 납입 없음','무료 지연 1분봉·실제 기존 수수료 가정에 매수/매도 각각 불리한5bp 추가; 실제 호가차이 측정 아님','밴드·주간 방식은 기존 목표 비중과 달라질 수 있으며 손실 제한·종목별 상한의 상시 준수를 보장하지 않음','새 프로세스·이전 상태 복원·STOP 해제·90초 초과 관측 공백 뒤에는 활성화 이후 시작된 봉만 허용하며, 90초 이하 공백은 연속 관측으로 취급','향후 성과와 원래11월계좌 손익을 서로 다른 기간으로 구분','레버리지·공매도·실계좌 주문 없음, 자동 원계좌 전략 전환 없음']}
     save_json(WORK/'현재비교_비공개.json',report)
     text='# ETF 모의전략 전진 비교\n\n'+f"상태 확인 {state['updated_at']} · 시작 {state['started_at']}\n\n"
     text+=f"일봉 기준 {report['market_as_of']} · 단기 관측 {report['quote_as_of']} · 감시 오류는 같은 폴더의 감시상태_비공개.json에서 확인합니다.\n\n"
diff --git a/docs/changes/2026-12-03-etf8-resume-boundary.md b/docs/changes/2026-12-03-etf8-resume-boundary.md
new file mode 100644
index 0000000..781862e
--- /dev/null
+++ b/docs/changes/2026-12-03-etf8-resume-boundary.md
@@ -0,0 +1,7 @@
+# ETF 8차 재개 경계 보완
+
+새 프로세스·이전 상태 복원·STOP 해제·90초 초과 관측 공백 뒤에는 다시 활성화된 시각 이후 시작된 봉만 사용합니다. 대기 주문의 원래 생성 시각과96시간 만료 조건은 보존합니다. 90초 이하의 짧은 공백은 연속 관측으로 취급합니다.
+
+기존 격리 검사10개와 재개 회귀6개를 통과했습니다. Rust 바이너리는 기존 검증본을 재사용했고, 실제 계좌·시세·학습을 실행하지 않았습니다.
+
+[전체 비교](2026-12-03-etf8-resume-boundary-full.md)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
index 9ecdc08..8804bfe 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
@@ -546,3 +546,7 @@ ETF는 여러 자산에 묶어 투자할 수 있도록 거래소에 상장한 
 | 보유 유지 | 시작 보유 수량 유지, 분할·분배금 반영 | 같은 시점의 단순 보유 기준 |
 
 [8차 같은 수준 상세](../../8차/docs/8차%20상세.md#user-content-reading-level-1) · [8차 전체 차수](../../8차/docs/REVISION_INDEX.md) · [8차 전체 비교](../../8차/docs/8차%20전체%20비교.md)
+
+### 8차 재개 경계
+
+비교를 다시 켰을 때 쉬는 동안 끝난 봉을 뒤늦게 체결하지 않도록 경계를 둡니다. 새 프로세스·예전 상태 복원·STOP 해제·90초 초과 공백 뒤에는 다시 활성화된 시각 이후 시작된 봉을 기다립니다. 같은 프로세스에서 STOP 없이 90초 이하로 이어진 점검은 연속 관측으로 취급하므로 모든 짧은 절전을 감지한다는 뜻은 아닙니다.
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
index 5aad64e..ea8673a 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
@@ -527,3 +527,7 @@ Rust로 생성한 테마와 공식 Astryx 중립 CSS를 기존 DOM에 연결합
 | 보유 유지 | 시작 보유 수량 유지, 분할·분배금 반영 | 같은 시점의 단순 보유 기준 |
 
 [8차 같은 수준 상세](../../8차/docs/8차%20상세.md#user-content-reading-level-2) · [8차 전체 차수](../../8차/docs/REVISION_INDEX.md) · [8차 전체 비교](../../8차/docs/8차%20전체%20비교.md)
+
+### 8차 재개 경계
+
+재개 원인 확인 → 활성화 시각 설정 → 그 시각 이후 시작된 봉 선별 → 기존 비용 계산과 단일 체결의 순서로 처리합니다. 새 프로세스·이전 상태 복원·STOP 해제 또는 90초 초과 관측 공백은 재개 경계를 갱신합니다. 동일 프로세스에서 STOP 없이 90초 이하로 이어진 점검은 정상 흐름이며, 원래 주문 생성 시각과 96시간 만료 조건은 바뀌지 않습니다.
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index ddc5d73..bb1e690 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -521,3 +521,7 @@ PC·프로세스·전원·절전·인터넷 조건을 확인하고 MAPE 원값
 | 보유 유지 | 시작 보유 수량 유지, 분할·분배금 반영 | 같은 시점의 단순 보유 기준 |
 
 [8차 같은 수준 상세](../../8차/docs/8차%20상세.md#user-content-reading-level-3) · [8차 전체 차수](../../8차/docs/REVISION_INDEX.md) · [8차 전체 비교](../../8차/docs/8차%20전체%20비교.md)
+
+### 8차 재개 경계
+
+중지 파일을 제거하거나 비교기를 다시 시작하면 다음 유효한 새 봉을 기다립니다. 프로세스 변경·이전 상태 복원·STOP 해제·90초 초과 공백이 있으면 활성화 이후 시작된 봉만 사용합니다. 대기 주문의 원래 생성 시각과 96시간 만료는 유지합니다. 동일 프로세스의 STOP 없는 90초 이하 점검 공백은 연속 관측으로 처리합니다.
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index d5f80a1..00ee5d4 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -532,3 +532,7 @@ Python은 원본 JSON 읽기·별도 상태 조정·저장·보고를 맡고, Ru
 | 보유 유지 | 시작 보유 수량 유지, 분할·분배금 반영 | 같은 시점의 단순 보유 기준 |
 
 [8차 같은 수준 상세](../../8차/docs/8차%20상세.md#user-content-reading-level-4) · [8차 전체 차수](../../8차/docs/REVISION_INDEX.md) · [8차 전체 비교](../../8차/docs/8차%20전체%20비교.md)
+
+### 8차 재개 경계
+
+`monitor_session` 변경, 저장 상태의 STOP 해제 또는 90초 초과 관측 간격은 `execution_active_after`를 현재 관측 시각으로 갱신합니다. 봉 시작 시각이 이 경계 이상인 시세만 기존 체결 함수에 전달합니다. 주문 원본의 시각·96시간 만료·슬리피지·중복 체결 제한은 유지하며, 짧은 공백은 관측 중단을 증명하지 않습니다.
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
index b2494b6..d35cb86 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
@@ -537,3 +537,7 @@ refresh_live_forecasts → _publish_saved_forecasts → publish_forecasts를 run
 | 보유 유지 | 시작 보유 수량 유지, 분할·분배금 반영 | 같은 시점의 단순 보유 기준 |
 
 [8차 같은 수준 상세](../../8차/docs/8차%20상세.md#user-content-reading-level-5) · [8차 전체 차수](../../8차/docs/REVISION_INDEX.md) · [8차 전체 비교](../../8차/docs/8차%20전체%20비교.md)
+
+### 8차 재개 경계
+
+프로세스 식별자·STOP 상태·시간 역행을 검사한 뒤 재개 경계를 결정합니다. 이전 관측과의 간격이 정확히 90초이면 연속 점검,90초를 초과하면 새 경계입니다. 새 프로세스·legacy 복원·STOP 해제도 별도 경계이며, 허용 봉의 조건은 `bar_start >= execution_active_after`입니다. 원래 신호 생성 시각에서 96시간이 지나면 만료하며, 복원 시각으로 주문 수명을 연장하지 않습니다.
diff --git a/en/README.md b/en/README.md
index 8ceee33..dda9e6c 100644
--- a/en/README.md
+++ b/en/README.md
@@ -198,6 +198,18 @@ Revision 6 contains the approved web assets, theme generator, palette, licenses,
 
 ## Revision 8: loss attribution and prospective paper comparison
 
-The operating engine remains revision 6 on port 8879. Revision 8 reads the existing private paper account and creates four separate portfolios with identical starting holdings, cash and FX: daily model rebalance, a 5% / USD25 change filter, weekly model rebalance and unchanged holdings. The monitor records net return, excess return over holding and maximum observed drawdown. Each trade assumes existing fees and adverse 5bp pricing. It never submits brokerage orders or automatically adopts a winning strategy. Future outperformance is unproven; it runs only while the PC process is active and does not backfill executions during downtime.
+The operating engine remains revision 6 on port 8879. Revision 8 reads the existing private paper account and creates four separate portfolios with identical starting holdings, cash and FX: daily model rebalance, a 5% / USD25 change filter, weekly model rebalance and unchanged holdings. The monitor records net return, excess return over holding and maximum observed drawdown. Each trade assumes existing fees and adverse 5bp pricing. It never submits brokerage orders or automatically adopts a winning strategy. Future outperformance is unproven; it runs only while the PC process is active and requires bars starting after activation following a new process, legacy restoration, STOP release or an observation gap greater than 90 seconds. Shorter gaps are treated as continuous observation.
 
 [Revision 8 source and Korean documentation](../8차/) · [Full public diff](../8차/docs/8차%20전체%20비교.md)
+
+
+## Resume boundary · 재개 경계
+
+| Trigger | Execution boundary |
+|---|---|
+| New observer process or legacy state | Use only bars starting at or after activation |
+| Releasing STOP | Require a new bar after reactivation |
+| Observation gap greater than 90 seconds | Reset the activation boundary; do not fill during the gap |
+| Regular polling within 90 seconds | Preserve normal slippage and one-time fills |
+
+The original pending-order timestamp and 96-hour expiry remain unchanged. Short gaps up to 90 seconds are treated as continuous observation; detection of every brief OS sleep is not guaranteed. No live account, collection or training is run by this repair.
~~~~~
