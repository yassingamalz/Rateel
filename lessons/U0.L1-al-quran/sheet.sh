P=~/lessons-venv/bin/python; rm -f stills/*
T=$($P - <<'X'
import sys; sys.path[:0]=[".","../engine"]
import core as E, contextlib,io
with contextlib.redirect_stdout(io.StringIO()): L=E.load()
k=sorted(L.S); o=[]
for a,b in zip(k,k[1:]+[None]):
    e=L.S[b] if b else E.TOTAL; q=L.quizzes.get(a)
    o+= [q[0]+2,q[1]+2.5] if q else [L.S[a]+(e-L.S[a])*.5, e-1.2]
print(*[f"{x:.1f}" for x in o])
X
); echo $T; set -- $T; n=$#; a=("$@"); for k in 0 1 2; do (l=(); for ((i=k;i<n;i+=3)); do l+=(${a[i]}); done; $P ../engine/run.py still ${l[@]}) & done; wait; $P ../engine/run.py sheet 4
