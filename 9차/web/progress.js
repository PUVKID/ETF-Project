'use strict';
const duration=seconds=>!Number.isFinite(seconds)||seconds<0?'미확정':seconds>=86400?`${(seconds/86400).toFixed(1)}일`:seconds>=3600?`${(seconds/3600).toFixed(1)}시간`:`${Math.max(1,Math.ceil(seconds/60))}분`;
const bytes=value=>!Number.isFinite(value)?'미확정':value>=1000**4?`${(value/1000**4).toFixed(1)} TB`:value>=1000**3?`${(value/1000**3).toFixed(1)} GB`:`${(value/1000**2).toFixed(1)} MB`;
const buttonState=(phase,fresh)=>({pause:!fresh||phase!=='running',resume:!fresh||phase!=='paused',stop:!fresh||!['running','pause_requested','paused','partial_error'].includes(phase),restart:!fresh||phase!=='stopped'});
class Progress {
  constructor(){this.key=null;this.samples=[];}
  update(t,phase,now){
    const key=`${t.round}:${t.started_at}`;
    const valid=Number.isInteger(t.step)&&Number.isInteger(t.total_steps)&&t.total_steps>0&&t.step>=0&&t.step<=t.total_steps;
    if(this.key!==key||phase!=='running'||t.status!=='training'){this.key=key;this.samples=[];}
    if(valid&&phase==='running'&&t.status==='training'){
      const last=this.samples.at(-1);
      if(last&&t.step<last.step)this.samples=[];
      if(!last||t.step!==last.step)this.samples.push({step:t.step,at:now});
      this.samples=this.samples.slice(-8);
    }
    let eta=null;
    if(this.samples.length>=3&&now-this.samples.at(-1).at<15000&&valid&&t.step<t.total_steps){
      const speeds=this.samples.slice(1).map((x,i)=>(x.step-this.samples[i].step)/((x.at-this.samples[i].at)/1000)).filter(x=>Number.isFinite(x)&&x>0);
      if(speeds.length>=2){const remaining=t.total_steps-t.step;eta={low:remaining/Math.max(...speeds)*.8,high:remaining/Math.min(...speeds)*1.2};}
    }
    return {completed:valid?t.step:null,total:valid?t.total_steps:null,percent:valid?100*t.step/t.total_steps:null,eta};
  }
}
if(typeof module!=='undefined')module.exports={Progress,duration,bytes,buttonState};
if(typeof window!=='undefined')window.ETFProgress={Progress,duration,bytes,buttonState};
