//! 기록된 체결과 현재 보유를 재계산하는 로컬 원장 진단기입니다.
use std::{collections::BTreeMap, io::{self, Read}};

fn number(s: &str) -> Result<f64, String> {
    let n: f64 = s.parse().map_err(|_| "숫자 형식 오류")?;
    if !n.is_finite() { return Err("유한한 숫자가 필요합니다".into()); }
    Ok(n)
}
fn audit(input: &str) -> Result<String, String> {
    let mut lines = input.lines();
    let header: Vec<_> = lines.next().ok_or("계좌 머리글 없음")?.split('\t').collect();
    if header.len() != 7 || header[0] != "account" { return Err("계좌 머리글 오류".into()); }
    let h: Vec<f64> = header[1..].iter().map(|v| number(v)).collect::<Result<_,_>>()?;
    let (initial, initial_fx, fx, principal, cash, krw_cash) = (h[0],h[1],h[2],h[3],h[4],h[5]);
    if initial <= 0.0 || initial_fx <= 0.0 || fx <= 0.0 || principal <= 0.0 || cash < 0.0 || krw_cash < 0.0 {
        return Err("계좌 금액·환율 범위 오류".into());
    }
    let mut replay_cash = initial;
    let mut fees = 0.0;
    let mut value = cash;
    let mut pnl = BTreeMap::<String,f64>::new();
    let mut quantity = BTreeMap::<String,f64>::new();
    let mut marked = BTreeMap::<String,f64>::new();
    for line in lines {
        let a: Vec<_> = line.split('\t').collect();
        if a.len() < 2 || a[1].is_empty() || !a[1].bytes().all(|c| c.is_ascii_alphanumeric() || c == b'-') {
            return Err("종목 또는 레코드 오류".into());
        }
        match a[0] {
            "trade" if a.len() == 7 => {
                let q=number(a[3])?; let price=number(a[4])?; let amount=number(a[5])?; let fee=number(a[6])?;
                if q <= 0.0 || price <= 0.0 || amount < 0.0 || fee < 0.0 || (q*price-amount).abs()>1e-6_f64.max(amount*1e-9) {
                    return Err("체결 금액·수량 불일치".into());
                }
                let sign=match a[2] {"B"=>1.0,"S"=>-1.0,_=>return Err("매매 방향 오류".into())};
                replay_cash -= sign*amount+fee; fees+=fee;
                *pnl.entry(a[1].into()).or_default()-=sign*amount;
                *quantity.entry(a[1].into()).or_default()+=sign*q;
            },
            "position" if a.len()==4 => {
                let q=number(a[2])?; let price=number(a[3])?;
                if q<0.0 || price<=0.0 || marked.contains_key(a[1]) {return Err("보유 금액·중복 오류".into());}
                value+=q*price; *pnl.entry(a[1].into()).or_default()+=q*price; marked.insert(a[1].into(),q);
            },
            _=>return Err("지원하지 않는 원장 행".into())
        }
    }
    let cash_gap=cash-replay_cash;
    let keys: std::collections::BTreeSet<_>=quantity.keys().chain(marked.keys()).collect();
    let qty_gap=keys.iter().map(|s|(quantity.get(*s).unwrap_or(&0.0)-marked.get(*s).unwrap_or(&0.0)).abs()).sum::<f64>();
    let end=value*fx+krw_cash;
    let exchange=initial*initial_fx-principal;
    let currency=initial*(fx-initial_fx);
    let market=(value-initial+fees)*fx;
    let fees_now=-fees*fx;
    if [replay_cash,fees,value,cash_gap,qty_gap,end,exchange,currency,market,fees_now,end-principal].iter().any(|n|!n.is_finite()) || pnl.values().any(|n|!(n*fx).is_finite()) {
        return Err("재계산 범위를 넘는 값입니다".into());
    }
    let symbols=pnl.iter().map(|(s,n)|format!("\"{s}\":{}",n*fx)).collect::<Vec<_>>().join(",");
    Ok(format!("{{\"value_krw\":{end},\"pnl_krw\":{},\"exchange_cost_krw\":{exchange},\"currency_change_krw\":{currency},\"market_pnl_krw\":{market},\"trade_fees_at_end_fx_krw\":{fees_now},\"krw_cash\":{krw_cash},\"cash_gap_usd\":{cash_gap},\"quantity_gap\":{qty_gap},\"symbol_gross_pnl_krw\":{{{symbols}}}}}",end-principal))
}
fn main(){
    let mut input=String::new();
    let result=io::stdin().read_to_string(&mut input).map_err(|e|e.to_string()).and_then(|_|audit(&input));
    match result {Ok(s)=>println!("{s}"),Err(e)=>{eprintln!("{e}");std::process::exit(2)}}
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn rejects_nan(){assert!(audit("account\tNaN\t1\t1\t100\t0\t0").is_err());}
    #[test] fn detects_unexplained_position(){assert!(audit("account\t100\t1\t1\t100\t100\t0\nposition\tETF\t1\t50").unwrap().contains("\"quantity_gap\":1"));}
    #[test] fn rejects_bad_amount(){assert!(audit("account\t100\t1\t1\t100\t50\t0\ntrade\tETF\tB\t1\t50\t40\t0").is_err());}
    #[test] fn preserves_loss(){let s=audit("account\t100\t1\t1\t100\t49\t0\ntrade\tETF\tB\t1\t50\t50\t1\nposition\tETF\t1\t45").unwrap();assert!(s.contains("\"value_krw\":94"));assert!(s.contains("\"cash_gap_usd\":0"));}
}
