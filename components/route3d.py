"""Three.js scene: perspective map grid, glowing route that draws itself, beams, runner, floating labels."""
import json
JS=r"""
const N=__NODES__;const el=document.getElementById('c');
const W=()=>el.clientWidth,H=()=>el.clientHeight;
const scene=new THREE.Scene();scene.background=new THREE.Color(0x0B0E14);scene.fog=new THREE.FogExp2(0x0B0E14,0.03);
const cam=new THREE.PerspectiveCamera(50,W()/H(),.1,200);
const R=new THREE.WebGLRenderer({antialias:true});R.setPixelRatio(Math.min(devicePixelRatio,2));R.setSize(W(),H());el.appendChild(R.domElement);
const g=new THREE.GridHelper(90,90,0xF2A33A,0x232c3b);g.material.transparent=true;g.material.opacity=.32;scene.add(g);
const lp=[];for(let i=0;i<320;i++){const x=(Math.random()-.5)*80,z=(Math.random()-.5)*80,l=2+Math.random()*8;Math.random()<.5?lp.push(x,.01,z,x+l,.01,z):lp.push(x,.01,z,x,.01,z+l)}
const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(lp,3));
scene.add(new THREE.LineSegments(lg,new THREE.LineBasicMaterial({color:0x7a6234,transparent:true,opacity:.65})));
const dp=[];for(let i=0;i<600;i++)dp.push((Math.random()-.5)*80,Math.random()*.4+.02,(Math.random()-.5)*80);
const dg=new THREE.BufferGeometry();dg.setAttribute('position',new THREE.Float32BufferAttribute(dp,3));
scene.add(new THREE.Points(dg,new THREE.PointsMaterial({color:0xffd9a0,size:.13})));
const n=N.length,pts=N.map((_,i)=>new THREE.Vector3((i-(n-1)/2)*5.4,.2+i*.5,Math.sin(i*1.4)*4.2));
const curve=new THREE.CatmullRomCurve3(pts,false,'catmullrom',.5),SEG=320,RAD=6;
const tube=new THREE.TubeGeometry(curve,SEG,.09,RAD,false),glow=new THREE.TubeGeometry(curve,SEG,.38,RAD,false);
scene.add(new THREE.Mesh(tube,new THREE.MeshBasicMaterial({color:0xF2A33A})));
scene.add(new THREE.Mesh(glow,new THREE.MeshBasicMaterial({color:0xF2A33A,transparent:true,opacity:.16,blending:THREE.AdditiveBlending,depthWrite:false})));
const nodes=[],labels=[];
N.forEach((d,i)=>{const p=pts[i],last=i==n-1,col=last?0xF2A33A:0x3CC8E8;
 const s=new THREE.Mesh(new THREE.SphereGeometry(last?.42:.28,20,20),new THREE.MeshBasicMaterial({color:col}));s.position.copy(p);scene.add(s);
 const rg=new THREE.Mesh(new THREE.RingGeometry(.55,.68,48),new THREE.MeshBasicMaterial({color:col,side:2,transparent:true,opacity:.8}));rg.rotation.x=-Math.PI/2;rg.position.set(p.x,.03,p.z);scene.add(rg);
 const bh=p.y+5,b=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,bh,8),new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:.35,blending:THREE.AdditiveBlending,depthWrite:false}));b.position.set(p.x,bh/2,p.z);scene.add(b);
 nodes.push({s,rg,b});const l=document.createElement('div');l.className='lb'+(last?' goal':'');l.innerHTML='<b>'+d.label+'</b><span>'+(d.sub||'')+'</span>';el.appendChild(l);labels.push(l)});
const run=new THREE.Mesh(new THREE.SphereGeometry(.2,16,16),new THREE.MeshBasicMaterial({color:0xffffff}));scene.add(run);
let prog=0,t0=performance.now(),mx=0,my=0;
addEventListener('mousemove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5});
document.getElementById('rp').onclick=()=>{prog=0};
const ctr=curve.getPointAt(.5),RD=Math.max(15,n*3.8);
function frame(){const t=(performance.now()-t0)/1000;prog=Math.min(1,prog+.0028);
 const c=Math.floor(prog*SEG)*RAD*6;tube.setDrawRange(0,c);glow.setDrawRange(0,c);
 nodes.forEach((o,i)=>{const on=prog>=i/(n-1)-.001,k=1+.18*Math.sin(t*3+i);o.s.visible=o.rg.visible=o.b.visible=on;o.rg.scale.set(k,k,k)});
 const rt=prog<1?prog:(t*.07)%1;run.position.copy(curve.getPointAt(Math.min(.9999,rt)));
 const a=Math.sin(t*.18)*.7+mx*.6;cam.position.set(ctr.x+Math.sin(a)*RD,6+n*.5+my*3,ctr.z+Math.cos(a)*RD*.8);cam.lookAt(ctr.x,ctr.y+1,ctr.z);
 labels.forEach((l,i)=>{const v=pts[i].clone().add(new THREE.Vector3(0,1,0)).project(cam);
  l.style.opacity=(nodes[i].s.visible&&v.z<1)?1:0;l.style.transform='translate('+((v.x*.5+.5)*W())+'px,'+((-v.y*.5+.5)*H())+'px) translate(-50%,-100%)'});
 R.render(scene,cam);requestAnimationFrame(frame)}
addEventListener('resize',()=>{R.setSize(W(),H());cam.aspect=W()/H();cam.updateProjectionMatrix()});frame();
"""
def route_html(nodes,height=520):
    css=("body{margin:0;background:#0B0E14;font-family:Inter,system-ui,sans-serif}#c{position:relative;width:100%;height:__H__px;overflow:hidden;border-radius:16px}"
         ".lb{position:absolute;left:0;top:0;pointer-events:none;transition:opacity .5s;text-align:center;color:#E8EAF0;font-size:13px;max-width:170px;"
         "background:rgba(20,26,36,.78);border:1px solid #2A3342;border-radius:10px;padding:6px 10px}.lb b{display:block;color:#3CC8E8;font-size:14px}"
         ".lb span{color:#A9B3C4;font-size:11px}.goal b{color:#F2A33A}#rp{position:absolute;right:14px;bottom:14px;z-index:5;background:#F2A33A;color:#0B0E14;border:0;"
         "border-radius:999px;padding:8px 16px;font-weight:600;cursor:pointer}").replace("__H__",str(height))
    return ("<html><body><style>"+css+"</style><div id='c'><button id='rp'>↻ Replay the path</button></div>"
            "<script src='https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'></script><script>"
            +JS.replace("__NODES__",json.dumps(nodes))+"</script></body></html>")
