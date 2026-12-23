const{chromium}=require('playwright'),{execSync}=require('child_process');const S='/tmp/claude-0/s/444296132617/scratchpad/';
const D=JSON.parse(execSync(`python3 -c "
import sys,json;sys.path.insert(0,'${S}w')
from geo import *
print(json.dumps({k:{d:body(k,d) for d in('sym','v','h')} for k in OR}))"`,{maxBuffer:1e9}));
const sv=(k,d,st='')=>{const[w,h,b]=D[k][d];return `<svg viewBox="0 0 ${w} ${h}" style="display:block;${st}">${b}</svg>`};
(async()=>{const b=await chromium.launch();for(const k in D){
 for(const[n,d,c,w,h]of[['wsym','sym','#f3f2ee',1000,1000],['bsym','sym','#141311',1000,1000],['wv','v','#f3f2ee',2000,1130],['bv','v','#141311',2000,1130]]){
 const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(`<body style="margin:0;color:${c}">${sv(k,d,`width:${w}px;height:${h}px`)}`);await p.screenshot({path:`${S}tex/${k}-${n}.png`,omitBackground:true});await p.close()}
 const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});
 const post=(bg,c,x)=>`<div style="background:${bg};color:${c};aspect-ratio:1;display:flex;align-items:center;justify-content:center;font:600 15px/1.2 Fig;padding:12px;overflow:hidden;text-align:left">${x}</div>`;
 const crop=s=>sv(k,'sym','width:210px;flex:none;'+s);
 await p.setContent(`<style>@font-face{font-family:Fig;src:url(data:font/ttf;base64,${require('fs').readFileSync(S+'fonts/fig.ttf').toString('base64')});font-weight:300 900}*{box-sizing:border-box}</style><body style="margin:0;background:#fff;color:#141311;font:15px/1.4 Fig">
 <div style="height:58px"></div><div style="padding:8px 18px;font-weight:700;font-size:19px">Gabriela Pazinato</div>
 <div style="display:flex;gap:18px;align-items:center;padding:12px 18px"><div style="width:104px;height:104px;border-radius:50%;background:#141311;color:#f3f2ee;padding:22px;flex:none">${sv(k,'sym')}</div><div><b>Fisioterapeuta osteopata</b><br>Atendimento para dores em geral<br>Campo Mourão, PR</div></div>
 <div style="display:flex;gap:8px;padding:8px 18px 18px"><div style="flex:1;background:#141311;color:#fff;border-radius:9px;padding:9px;text-align:center;font-weight:600">Agendar consulta</div><div style="flex:1;background:#ece9e3;border-radius:9px;padding:9px;text-align:center;font-weight:600">Mensagem</div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">${post('#141311','#f3f2ee',sv(k,'v','width:112px;flex:none'))+post('#b98552','#141311','Sua dor tem mais de um lado')+post('#2c4635','#f3f2ee',crop('margin-left:60px'))+post('#e6e1d8','#141311',crop('margin-top:60px'))+post('#141311','#f3f2ee','O que é osteopatia?')+post('#b98552','#141311',sv(k,'sym','width:78px').replaceAll('#b98552','#f3f2ee'))+post('#2c4635','#f3f2ee','Corre e sente dor no joelho?')+post('#e6e1d8','#141311',sv(k,'sym','width:78px'))+post('#141311','#f3f2ee',crop('margin-right:70px'))+post('#141311','#fff','')+post('#b98552','#fff','')+post('#2c4635','#fff','')}</div>`);
 await p.waitForTimeout(200);await p.screenshot({path:`${S}tex/${k}-phone.png`});await p.close()}
await b.close()})()
