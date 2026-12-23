// render.js still t1,t2.. | seg i n
const{chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');const S='/tmp/claude-0/s/444296132617/scratchpad/';
(async()=>{const[,,m,a,n]=process.argv,F=JSON.parse(fs.readFileSync(S+'w/film.json'));const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('file://'+S+'w/film.html');await pg.evaluate(d=>init(d),F);await pg.evaluate(()=>document.fonts.load('400 30px Fig'));
if(m=='still'){for(const t of a.split(',')){await pg.evaluate(t=>seek(t),+t);await pg.screenshot({path:`${S}st/${(+t).toFixed(1).padStart(5,'0')}.jpg`,type:'jpeg',quality:80})}}
else{const N=Math.floor(F.DUR*30),s=Math.floor(N*a/n),e=Math.floor(N*(+a+1)/n);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',`${S}seg/${a}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=s;i<e;i++){await pg.evaluate(t=>seek(t),i/30);const f=await pg.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(f))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(a,e-s)}
await b.close()})()
