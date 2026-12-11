const puppeteer=require('puppeteer-core');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{
 const mode=process.argv[2]||'preview';
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files','--disable-web-security'],headless:'new'});
 const p=await b.newPage();await p.setViewport({width:1080,height:1920});
 const W=fs.readFileSync(__dirname+'/words.json','utf8');
 await p.evaluateOnNewDocument(`window.WORDS=${W};`);
 p.on('console',m=>console.log('PAGE:',m.text()));p.on('pageerror',e=>console.log('ERR:',e.message));
 await p.goto('file://'+__dirname+'/compose.html');await p.evaluate(()=>window.ready);
 if(mode=='preview'){const ts=process.argv[3].split(',').map(Number);fs.mkdirSync(__dirname+'/prev',{recursive:true});
  for(const t of ts){const d=await p.evaluate(t=>window.frame(t,.85),t);fs.writeFileSync(`${__dirname}/prev/f_${t.toFixed(2)}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}
 else if(mode=='sfx'){const s=await p.evaluate(()=>window.getSfx());fs.writeFileSync(__dirname+'/sfx.json',JSON.stringify(s))}
 else{const END=await p.evaluate(()=>window.END);const fps=30,N=Math.ceil(END*fps);
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',__dirname+'/video_noaudio.mp4']);
  ff.stderr.on('data',d=>process.stderr.write(d));
  for(let i=0;i<N;i++){const d=await p.evaluate(t=>window.frame(t,.92),i/fps);const buf=Buffer.from(d.split(',')[1],'base64');if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log('frame',i,'/',N)}
  ff.stdin.end();await new Promise(r=>ff.on('close',r))}
 await b.close()})();
