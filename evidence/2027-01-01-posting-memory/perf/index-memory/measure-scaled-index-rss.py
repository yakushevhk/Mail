import os,subprocess,time,csv,sys
bin=sys.argv[1] if len(sys.argv)>1 else '/tmp/bloodmail-current'
cfg='/tmp/bm-index-rss-scaled.prefs'; state='/tmp/bm-index-rss-scaled.state'
for p in (cfg,cfg+'.bak',state,state+'.bak'):
 try: os.unlink(p)
 except FileNotFoundError: pass
env=os.environ.copy(); env.update(BLOODMAIL_CONFIG=cfg,BLOODMAIL_STATE=state,BLOODMAIL_FIXTURE='100000',DISPLAY=':0')
proc=subprocess.Popen([bin],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def rss():
 try:
  for l in open(f'/proc/{proc.pid}/status'):
   if l.startswith('VmRSS:'): return int(l.split()[1])
 except: return 0
 return 0
try:
 time.sleep(4)
 ids=subprocess.check_output(['xdotool','search','--name','BloodMail'],text=True).split()
 # choose pid-owned window
 wid=None
 for x in ids:
  try:
   out=subprocess.check_output(['xprop','-id',x,'_NET_WM_PID'],text=True)
   if int(out.strip().split()[-1])==proc.pid: wid=x
  except: pass
 if not wid: raise SystemExit('window not found')
 subprocess.run(['wmctrl','-i','-r',wid,'-e','0,0,0,1280,800'],check=False)
 time.sleep(1)
 before=rss()
 subprocess.run(['xdotool','windowactivate',wid],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 time.sleep(.3)
 subprocess.run(['xdotool','mousemove','--window',wid,'760','25','click','1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 time.sleep(.5)
 samples=[]
 q='Scaled conversation 99999'
 for ch in q:
  subprocess.run(['xdotool','type','--window',wid,ch],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  time.sleep(.15)
  samples.append((len(samples)+1,rss()))
 time.sleep(2)
 after=rss()
 print('pid',proc.pid,'before_rss_kb',before,'after_rss_kb',after,'delta_kb',after-before)
 print('samples',samples)
finally:
 proc.terminate()
 try: proc.wait(timeout=2)
 except: proc.kill()
