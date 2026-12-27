import sys,json,base64,subprocess,http.server,threading,functools
from playwright.sync_api import sync_playwright
mode=sys.argv[1];port=8200+(int(sys.argv[2]) if mode=='seg' else 0)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print('LOG',m.text))
    pg.goto(f'http://127.0.0.1:{port}/reel.html');pg.evaluate('c=>init(c)',json.load(open('cap.json')))
    if mode=='still':
        for i,t in enumerate(sys.argv[2].split(',')):open(f'st/{i:02d}.jpg','wb').write(base64.b64decode(pg.evaluate('t=>frame(t)',float(t))))
    else:
        k=int(sys.argv[2]);a,z=[(0,461),(461,921)][k]
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'seg{k}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,z):ff.stdin.write(base64.b64decode(pg.evaluate('t=>frame(t,.95)',f/30)))
        ff.stdin.close();ff.wait()
    b.close()
