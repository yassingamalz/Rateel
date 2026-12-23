# page of the stories for the owner's ok: ../w1/<L>/ = the lesson's folder taken from its branch; writes out/ (index.html, img/)
import json,os,shutil,html,glob
from questions import Q
W='../w1';O='out';shutil.rmtree(O,1);os.makedirs(O+'/img')
L=[]
WIP={}
for k in sorted(Q):
    d=json.load(open(f'{W}/{k}/story/story.json'));n,short,q=Q[k]
    for s in d['stills']: shutil.copy(f"{W}/{k}/story/{s['file']}",f"{O}/img/{k}-{s['file']}")
    L.append(dict(k=k,code=d['code'],ar=d['title'],name=n,short=short,rule=d['rule'],action=d['action'],object=d['object'],
      pic=d['picture'][:2],wip=WIP.get(k,''),stills=[[s['heard'],s['seen']] for s in d['stills']],fix=d['corrections'],
      q=[dict(t=a,p=b,o=c,r=r) for a,b,c,r in q]))
s=json.dumps(L,ensure_ascii=False,indent=0).replace('<','\\u003c')
open(O+'/index.html','w').write(open('tpl.html').read().replace('/*DATA*/',s))
print([l['k'] for l in L],len(glob.glob(O+'/img/*')))
