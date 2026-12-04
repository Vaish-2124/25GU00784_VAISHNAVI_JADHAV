r"""
draw_graph.py - draws your friendship graph as a picture (graph.html)

HOW TO RUN (in the terminal, inside your project folder):
    python draw_graph.py
Then double-click  graph.html  (or open it in Chrome/Edge). Nothing to install.

This is ONLY for looking at the graph. It is not part of the lab submission.
In the picture: each dot = one student, each line = one friendship.
Big, bright dots = students with many friends. Move the mouse over a dot to
see the student number, their number of friends, and their friends highlighted.
"""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def find_data():
    for folder in (HERE, os.getcwd()):
        hits = sorted(glob.glob(os.path.join(folder, "contact-high-school-proj-graph*")))
        hits = [h for h in hits if h.lower().endswith(".txt")]
        if hits:
            return hits[0]
    raise SystemExit("Cannot find contact-high-school-proj-graph.txt in this folder.")


def read_edges(path):
    edges = set()
    with open(path) as f:
        for line in f:
            p = line.split()
            if len(p) >= 2 and p[0] != p[1]:
                a, b = int(p[0]), int(p[1])
                edges.add((min(a, b), max(a, b)))
    return sorted(edges)


PAGE = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Friendship graph</title>
<style>
 body{margin:0;background:#0b1020;color:#dfe6ff;font-family:Segoe UI,Arial,sans-serif;overflow:hidden}
 canvas{display:block}
 #info{position:fixed;left:14px;top:12px;font-size:15px;line-height:1.5;pointer-events:none}
 #info small{opacity:.7}
</style></head><body>
<canvas id="c"></canvas>
<div id="info"><b>High-school friendship graph</b><br><small id="stats"></small><br><span id="hover">Move the mouse over a dot.</span></div>
<script>
const EDGES = __EDGES__;
const ids = [...new Set(EDGES.flat())].sort((a,b)=>a-b);
const idx = new Map(ids.map((v,i)=>[v,i]));
const n = ids.length;
const nbr = Array.from({length:n}, ()=>[]);
const E = EDGES.map(([a,b])=>[idx.get(a), idx.get(b)]);
E.forEach(([a,b])=>{nbr[a].push(b); nbr[b].push(a);});
document.getElementById('stats').textContent = n+' students, '+E.length+' friendships';

// ---- layout: Fruchterman-Reingold (springs between friends, repulsion between all) ----
const W = 1000, H = 1000, k = Math.sqrt(W*H/n)*0.9;
const x = new Float64Array(n), y = new Float64Array(n);
for (let i=0;i<n;i++){const a=2*Math.PI*i/n; x[i]=W/2+300*Math.cos(a)+Math.random()*20; y[i]=H/2+300*Math.sin(a)+Math.random()*20;}
const ITER = 400;
for (let it=0; it<ITER; it++){
  const t = (W/8)*(1-it/ITER)+0.5;
  const dx = new Float64Array(n), dy = new Float64Array(n);
  for (let i=0;i<n;i++) for (let j=i+1;j<n;j++){
    let ux=x[i]-x[j], uy=y[i]-y[j], d=Math.hypot(ux,uy)||0.01, f=k*k/d/d;
    dx[i]+=ux*f; dy[i]+=uy*f; dx[j]-=ux*f; dy[j]-=uy*f;
  }
  for (const [a,b] of E){
    let ux=x[a]-x[b], uy=y[a]-y[b], d=Math.hypot(ux,uy)||0.01, f=d/k;
    dx[a]-=ux*f; dy[a]-=uy*f; dx[b]+=ux*f; dy[b]+=uy*f;
  }
  for (let i=0;i<n;i++){
    dx[i]+=(W/2-x[i])*0.02; dy[i]+=(H/2-y[i])*0.02;      // gentle pull to the middle
    const d=Math.hypot(dx[i],dy[i])||0.01, m=Math.min(d,t);
    x[i]+=dx[i]/d*m; y[i]+=dy[i]/d*m;
  }
}
const minX=Math.min(...x),maxX=Math.max(...x),minY=Math.min(...y),maxY=Math.max(...y);

// ---- drawing ----
const cv=document.getElementById('c'), cx=cv.getContext('2d');
let sx=[],sy=[], hov=-1;
const maxDeg=Math.max(...nbr.map(a=>a.length));
function color(i){const t=nbr[i].length/maxDeg; return 'hsl('+(220-190*t)+',90%,'+(55+10*t)+'%)';}
function radius(i){return 2.5+7*Math.sqrt(nbr[i].length/maxDeg);}
function draw(){
  cv.width=innerWidth; cv.height=innerHeight;
  const pad=60, s=Math.min((cv.width-2*pad)/(maxX-minX),(cv.height-2*pad)/(maxY-minY));
  const ox=(cv.width-(maxX-minX)*s)/2, oy=(cv.height-(maxY-minY)*s)/2;
  for(let i=0;i<n;i++){sx[i]=ox+(x[i]-minX)*s; sy[i]=oy+(y[i]-minY)*s;}
  const nb=hov>=0?new Set(nbr[hov]):null;
  cx.lineWidth=1;
  cx.strokeStyle='rgba(140,160,255,'+(hov>=0?0.04:0.10)+')';
  cx.beginPath(); for(const [a,b] of E){cx.moveTo(sx[a],sy[a]);cx.lineTo(sx[b],sy[b]);} cx.stroke();
  if(hov>=0){
    cx.strokeStyle='rgba(255,210,90,0.9)'; cx.lineWidth=1.4; cx.beginPath();
    for(const b of nbr[hov]){cx.moveTo(sx[hov],sy[hov]);cx.lineTo(sx[b],sy[b]);} cx.stroke();
  }
  for(let i=0;i<n;i++){
    const dim=hov>=0 && i!==hov && !nb.has(i);
    cx.globalAlpha=dim?0.25:1; cx.fillStyle=(i===hov)?'#fff':color(i);
    cx.beginPath(); cx.arc(sx[i],sy[i],radius(i),0,6.2832); cx.fill();
  }
  cx.globalAlpha=1;
}
cv.addEventListener('mousemove',e=>{
  let best=-1,bd=1e9;
  for(let i=0;i<n;i++){const d=Math.hypot(sx[i]-e.clientX,sy[i]-e.clientY); if(d<bd){bd=d;best=i;}}
  const h=bd<14?best:-1;
  if(h!==hov){hov=h; draw();
    document.getElementById('hover').textContent = h<0?'Move the mouse over a dot.':
      'Student '+ids[h]+' has '+nbr[h].length+' friends';}
});
addEventListener('resize',draw); draw();
</script></body></html>"""


def main():
    path = find_data()
    edges = read_edges(path)
    out = os.path.join(os.getcwd(), "graph.html")
    with open(out, "w") as f:
        f.write(PAGE.replace("__EDGES__", json.dumps(edges)))
    print("Read", len(edges), "edges from", os.path.basename(path))
    print("Created", out)
    print("Now open graph.html in your browser.")


if __name__ == "__main__":
    main()
