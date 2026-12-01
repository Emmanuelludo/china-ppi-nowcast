'use strict';
const el = id => document.getElementById(id);
const source = 'https://api.github.com/repos/Emmanuelludo/china-ppi-nowcast/contents/reports/headline.json?ref=main';
const month = (m, short=false) => new Date(m+'-15T12:00:00Z').toLocaleDateString('en-GB',{month:short?'short':'long',year:'numeric',timeZone:'UTC'});
const fmt = v => (v>0?'+':'')+v.toFixed(2);
let data = JSON.parse(el('data').textContent);

function plot(forecasts,actuals) {
  const dates = [...new Set([...forecasts.keys(), ...actuals.keys()])].sort().slice(-8);
  const width = Math.max(300,el('chart').clientWidth), height=215, left=44, base=178;
  const values = dates.flatMap(m=>[actuals.get(m)?.value,forecasts.get(m)?.low,forecasts.get(m)?.high]).filter(Number.isFinite);
  const hi=Math.max(0.5,...values), lo=Math.min(-0.5,...values);
  const y=v=>base-(v-lo)/(hi-lo)*(base-16);
  const step=(width-left-6)/Math.max(1,dates.length), bar=Math.min(19,step*.35);
  let svg='<svg role="img" aria-label="Monthly official and forecast PPI changes in percent" viewBox="0 0 '+width+' '+height+'">';
  for(const n of [hi,0,lo]) svg+='<path d="M'+left+' '+y(n)+'H'+width+'" stroke="#d4dfe2"/><text x="0" y="'+(y(n)+4)+'" font-size="12" fill="#435b65">'+n.toFixed(1)+'%</text>';
  dates.forEach((m,i)=>{
    const x=left+(i+.5)*step;
    for(const [v,offset,color] of [[actuals.get(m)?.value,-bar,'#8496a3'],[forecasts.get(m)?.prediction,1,'#087567']]){
      if(!Number.isFinite(v)) continue;
      svg+='<rect x="'+(x+offset)+'" y="'+Math.min(y(v),y(0))+'" width="'+bar+'" height="'+Math.max(1,Math.abs(y(v)-y(0)))+'" rx="2" fill="'+color+'"><title>'+month(m)+' '+(offset<0?'official ':'forecast ')+fmt(v)+'%</title></rect>';
    }
    const r=forecasts.get(m);
    if(r){
      const center=x+1+bar/2, top=y(r.high), bottom=y(r.low);
      svg+='<path d="M'+center+' '+top+'V'+bottom+' M'+(center-4)+' '+top+'h8 M'+(center-4)+' '+bottom+'h8" stroke="#122c38" stroke-width="2"/>';
    }
    const label=month(m,true).split(' ')[0];
    svg+='<text x="'+x+'" y="201" text-anchor="middle" font-size="12" fill="#435b65">'+label+'</text>';
  });
  el('chart').innerHTML=svg+'</svg>';
}
function render(){
  const rows=data.forecasts, current=rows[0], released=data.actuals.at(-1);
  const actuals=new Map(data.actuals.map(r=>[r.month,r]));
  el('period').textContent=current?month(current.month)+' median forecast':'Latest forecast';
  el('forecast').textContent=current?fmt(current.prediction)+'%':'Pending';
  el('range').textContent=current?'Model range '+fmt(current.low)+'% to '+fmt(current.high)+'%':'';
  el('status').textContent=current?.month===data.requested_month?'Based on prices for days 11–20.':month(data.requested_month)+' forecast awaits the 11–20 price release.';
  el('actualPeriod').textContent=released?month(released.month)+' official PPI':'Latest official release';
  el('actual').textContent=released?fmt(released.value)+'%':'Pending';
  el('source').hidden=!released;
  if(released)el('source').href=released.source_url;
  el('record').replaceChildren(...rows.map(r=>{
    const a=actuals.get(r.month),tr=document.createElement('tr');
    for(const value of [month(r.month,true),fmt(r.prediction)+'%',fmt(r.low)+'% to '+fmt(r.high)+'%',a?fmt(a.value)+'%':'Pending',a?fmt(r.prediction-a.value):'—']){
      const td=document.createElement('td');td.textContent=value;tr.append(td);
    }
    return tr;
  }));
  plot(new Map(rows.map(r=>[r.month,r])),actuals);
  el('synced').textContent='Updated '+new Date(data.refreshed).toLocaleDateString('en-GB',{timeZone:'Asia/Shanghai',day:'numeric',month:'short',year:'numeric'});
}
async function refresh(){
  el('refresh').disabled=true;
  try{
    const response=await fetch(source,{cache:'no-store',headers:{Accept:'application/vnd.github.raw+json'}});
    if(!response.ok)throw Error();
    const next=await response.json();
    if(!Array.isArray(next.forecasts)||!next.forecasts.every(r=>Number.isFinite(r.low)&&Number.isFinite(r.high)&&r.low<=r.prediction&&r.prediction<=r.high)||!Array.isArray(next.actuals)||!Number.isFinite(Date.parse(next.refreshed)))throw Error();
    if(Date.parse(next.refreshed)>=Date.parse(data.refreshed))data=next;
    render();
  }catch{el('synced').textContent='Showing saved update · '+month(data.requested_month);}
  finally{el('refresh').disabled=false;}
}
render();
new ResizeObserver(()=>plot(new Map(data.forecasts.map(r=>[r.month,r])),new Map(data.actuals.map(r=>[r.month,r])))).observe(el('chart'));
el('refresh').addEventListener('click',refresh);
refresh();
setInterval(()=>{if(document.visibilityState==='visible')refresh();},300000);
