(()=>{var zt=window.AudioContext||window.webkitAudioContext,bt=140,xt=5e3,Xt=Math.SQRT1_2,wt=.94,Ht=e=>Math.pow(10,e/20),jt=/iP(hone|ad|od)/.test(navigator.userAgent)||navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1,ut=null;function _t(e){try{if(navigator.audioSession){navigator.audioSession.type=e?"playback":"auto";return}}catch{}if(!jt)return;if(!e){ut&&ut.pause();return}if(!ut){let n=new Uint8Array(844),r=new DataView(n.buffer),S=(G,b)=>{for(let z=0;z<b.length;z++)n[G+z]=b.charCodeAt(z)};S(0,"RIFF"),r.setUint32(4,836,!0),S(8,"WAVEfmt "),r.setUint32(16,16,!0),r.setUint16(20,1,!0),r.setUint16(22,1,!0),r.setUint32(24,8e3,!0),r.setUint32(28,8e3,!0),r.setUint16(32,1,!0),r.setUint16(34,8,!0),S(36,"data"),r.setUint32(40,800,!0),n.fill(128,44),ut=document.createElement("audio"),ut.setAttribute("playsinline",""),ut.setAttribute("x-webkit-airplay","deny"),ut.loop=!0,ut.src=URL.createObjectURL(new Blob([n],{type:"audio/wav"}))}let a=ut.play();a&&a.catch&&a.catch(()=>{})}function Pt(){let e={},a=(t,o)=>{(e[t]=e[t]||[]).push(o)},m=(t,o)=>(e[t]||[]).forEach(c=>c(o)),n=null,r=null,S=null,G=null,b=null,z=null,f=null,v=null,H=!1,g=0,L=0,k=0,y=!1,M=[0,0,0,0],l=!1,q=[],V=new Map,Y=()=>{if(n)return;n=new zt({latencyHint:"interactive"}),r=n.createGain(),r.gain.value=wt,r.connect(n.destination),S=n.createAnalyser(),S.fftSize=2048,S.smoothingTimeConstant=0,r.connect(S);let t=n.createChannelSplitter(2),o=n.createGain(),c=n.createGain();o.gain.value=.5,c.gain.value=-.5,G=n.createAnalyser(),G.fftSize=1024,r.connect(t),t.connect(o,0),t.connect(c,1),o.connect(G),c.connect(G),b=n.createWaveShaper();let s=4097,p=new Float32Array(s),E=.8;for(let j=0;j<s;j++){let N=j/(s-1)*4-2,w=Math.abs(N);p[j]=Math.sign(N)*(w<=E?w:E+(1.04-E)*Math.tanh((w-E)/(1.04-E)))}b.curve=p,b.oversample="2x";let A=n.createGain();A.gain.value=.5,z=n.createGain(),z.gain.value=0,A.connect(b),b.connect(z),z.connect(r),b.input=A},J=t=>{if(!V.has(t)){let o=fetch(t).then(c=>{if(!c.ok)throw new Error(c.status);return c.arrayBuffer()}).then(c=>new Promise((s,p)=>{let E=n.decodeAudioData(c,s,p);E&&E.catch&&E.catch(p)}));o.catch(()=>V.delete(t)),V.set(t,o)}return V.get(t)},F=(t,o)=>{let c=n.createBiquadFilter();return c.type=t,c.frequency.value=o,c.Q.value=20*Math.log10(Xt),c},U=(t,o,c)=>{let s=F(t,o),p=F(t,o);return c.connect(s),s.connect(p),p},I=t=>{let o=[0,1,2,3].map(()=>{let ot=n.createGain();return ot.gain.value=0,ot}),c=n.createChannelSplitter(2);t.connect(c);let s=n.createGain(),p=n.createGain(),E=n.createGain(),A=n.createGain(),j=n.createGain(),N=n.createGain();E.gain.value=A.gain.value=j.gain.value=.5,N.gain.value=-.5,[s,p].forEach(ot=>{ot.channelCount=1,ot.channelCountMode="explicit"}),c.connect(E,0),c.connect(A,1),E.connect(s),A.connect(s),c.connect(j,0),c.connect(N,1),j.connect(p),N.connect(p);let w=(ot,Rt)=>{let ht=n.createChannelMerger(2);ot.connect(ht,0,0),ot.connect(ht,0,1),ht.connect(Rt)},dt=(ot,Rt)=>{let ht=n.createChannelMerger(2),St=n.createGain();St.gain.value=-1,ot.connect(St),ot.connect(ht,0,0),St.connect(ht,0,1),ht.connect(Rt)};w(U("lowpass",bt,s),o[0]),dt(U("lowpass",bt,p),o[0]);let pt=U("highpass",bt,s),yt=U("highpass",bt,p);return w(U("lowpass",xt,pt),o[1]),w(U("highpass",xt,pt),o[3]),dt(U("lowpass",xt,yt),o[2]),dt(U("highpass",xt,yt),o[2]),o.forEach(ot=>ot.connect(b.input)),o},D=()=>{f&&(Z(),[f.ib,f.ia,f.db,f.da].concat(f.pb||[],f.pa||[]).forEach(t=>{try{t.disconnect()}catch{}}),f=null)},P=(t,o,c)=>{D();let s=()=>{let p=n.createGain();return p.gain.value=0,p};if(f={tr:t,b:o,a:c,ib:n.createGain(),ia:n.createGain(),db:s(),da:s(),dur:Math.min(o.duration,c.duration),lead:0},f.ib.connect(f.db),f.ia.connect(f.da),f.db.connect(r),f.da.connect(r),t.parts){f.pb=I(f.ib),f.pa=I(f.ia);let p=c.getChannelData(0),E=Math.min(p.length,c.sampleRate),A=0;for(;A<E&&Math.abs(p[A])<.02;)A++;f.lead=A<E?A/c.sampleRate:.05}},O=()=>f&&f.tr===v?f.dur:v?v.dur:0,B=()=>H?Math.max(0,Math.min(O(),g+n.currentTime-L)):g,et=()=>Math.min(.25,n&&(n.outputLatency||n.baseLatency)||0),_=t=>t[0]+t[1]+t[2]+t[3],X=t=>{let o=_(t),c=f.tr.delta||0,s=Ht(-c*(1-o/4)),p=Ht(c*(o/4));return{db:o===0?1:0,da:o===4?1:0,sp:o===0||o===4?0:1,pa:t.map(A=>A?s:0),pb:t.map(A=>A?0:p)}},d=(t,o,c,s)=>{t.cancelScheduledValues(c),t.setTargetAtTime(o,c,s/3)},x=(t,o,c)=>{if(!f)return;let s=X(t);if(d(f.db.gain,s.db,o,c),d(f.da.gain,s.da,o,c),f.pa){if(d(z.gain,s.sp,o,c),s.sp)for(let p=0;p<4;p++)d(f.pa[p].gain,s.pa[p],o,c),d(f.pb[p].gain,s.pb[p],o,c)}else d(z.gain,0,o,c)},R=()=>{q.forEach(clearTimeout),q=[]},W=(t,o)=>{let c=(L+(t-g)-n.currentTime+et())*1e3;c>-40&&q.push(setTimeout(o,Math.max(0,c)))},T=t=>{let o=[0,0,0,0];return v.steps.forEach(c=>{t>=f.lead+c.at-.002&&(o=c.mask.slice())}),o},$=()=>{R(),M=T(g),x(M,L,.006),r.gain.cancelScheduledValues(0),r.gain.setValueAtTime(wt,L),v.steps.forEach(t=>{let o=f.lead+t.at;if(o<=g)return;let c=L+(o-g),s=X(t.mask),p=(A,j,N)=>A.setTargetAtTime(j,c-.004,N/3);t.drop&&(r.gain.setValueAtTime(wt,c-t.drop),r.gain.linearRampToValueAtTime(1e-4,c-t.drop+.03),r.gain.setValueAtTime(1e-4,c-.006),r.gain.linearRampToValueAtTime(wt,c-.001),W(o-t.drop,()=>{l&&m("hush",t)}));let E=t.drop?.003:.03;if(p(f.db.gain,s.db,E),p(f.da.gain,s.da,E),p(z.gain,s.sp,E),s.sp)for(let A=0;A<4;A++)p(f.pa[A].gain,s.pa[A],E),p(f.pb[A].gain,s.pb[A],E);W(o,()=>{l&&(M=t.mask.slice(),t===v.steps[v.steps.length-1]&&(l=!1),m("mask",{mask:M,step:t,guided:!0}))})})};function Z(){R(),!(!f||!f.sb)&&([f.sb,f.sa].forEach(t=>{t.onended=null;try{t.stop()}catch{}t.disconnect()}),f.sb=f.sa=null)}let nt=()=>{Z();let t=n.createBufferSource(),o=n.createBufferSource(),c=Math.max(0,Math.min(g,f.dur-.05)),s=n.currentTime+.05;t.buffer=f.b,o.buffer=f.a,t.connect(f.ib),o.connect(f.ia),t.start(s,c),o.start(s,c),g=c,L=s,f.sb=t,f.sa=o,t.onended=()=>{H&&B()>=O()-.08&&(rt(),g=0,m("end",v))},l?$():(r.gain.cancelScheduledValues(0),r.gain.setValueAtTime(wt,s),x(M,s,.006))},K=t=>{H=t,m("play",t),t&&u()},rt=()=>{H&&(g=B(),Z(),K(!1),_t(!1))},at=(t,o={})=>{if(!zt)return m("error"),Promise.resolve(!1);_t(!0),Y();let c=++k,s=t!==v;s&&(H&&(Z(),H=!1,m("play",!1)),v=t,g=0),o.at!==void 0&&(g=o.at),o.guided!==void 0&&(l=o.guided),o.mask&&(M=o.mask.slice()),m("track",{track:v,changed:s,mask:l?[0,0,0,0]:M});let p=n.state!=="running"?n.resume().catch(()=>{}):Promise.resolve();return f&&f.tr===t?p.then(()=>c!==k?!1:(nt(),K(!0),!0)):(y=!0,m("load",!0),Promise.all([J(t.before),J(t.after),p]).then(([E,A])=>{if(c!==k)return!1;y=!1,m("load",!1);let j=new Set([t.before,t.after]);return[...V.keys()].forEach(N=>{j.has(N)||V.delete(N)}),P(t,E,A),nt(),K(!0),!0}).catch(()=>(c!==k||(y=!1,m("load",!1),m("error")),!1)))},lt=(t,o={})=>{let c=l;l=!1,M=t.slice(),f&&H&&(c&&(R(),r.gain.cancelScheduledValues(0),r.gain.setTargetAtTime(wt,n.currentTime,.01)),x(M,n.currentTime,o.fast?.012:.04)),m("mask",{mask:M,step:null,guided:!1})},gt=t=>{g=Math.max(0,Math.min(t,Math.max(0,O()-.05))),H&&nt(),m("seek",g)},i={f:null,s:null},h=[0,0,0,0],C=[0,0,0,0],tt=[0,0,0,0],ct=0,it=0,Q=0,ft=t=>{i.f||(i.f=new Float32Array(S.frequencyBinCount),i.s=new Float32Array(G.fftSize)),S.getFloatFrequencyData(i.f),G.getFloatTimeDomainData(i.s);let o=n.sampleRate/S.fftSize,c=(w,dt)=>{let pt=0;for(let yt=Math.max(1,Math.floor(w/o));yt<=Math.min(i.f.length-1,Math.ceil(dt/o));yt++)pt+=Math.pow(10,i.f[yt]/10);return 10*Math.log10(pt+1e-12)},s=0;for(let w=0;w<i.s.length;w++)s+=i.s[w]*i.s[w];let p=[c(28,bt),c(bt,xt),10*Math.log10(s/i.s.length+1e-12),c(xt,15e3)],E=[-38,-44,-52,-60],A=[-7,-16,-21,-26];for(let w=0;w<4;w++){let dt=Math.max(0,Math.min(1,(p[w]-E[w])/(A[w]-E[w])));h[w]=dt*dt*(3-2*dt);let pt=h[w]-C[w];C[w]+=(h[w]-C[w])*.12,pt>(w?.2:.16)&&h[w]>.28&&t-tt[w]>(w===0?260:w===3?420:520)&&(tt[w]=t,m("hit",{i:w,v:Math.min(1,h[w])}))}let j=10*Math.log10(Math.pow(10,p[0]/10)+Math.pow(10,p[1]/10)+Math.pow(10,p[3]/10)),N=Math.min(.1,(t-Q)/1e3||.016);Q=t,ct+=(j-ct)*(1-Math.exp(-N/.13)),m("level",{bands:h,vu:Math.max(0,Math.min(1,(ct+30)/27)),position:B(),duration:O()})},u=()=>{cancelAnimationFrame(it);let t=o=>{H&&(ft(o),it=requestAnimationFrame(t))};it=requestAnimationFrame(t)};return document.addEventListener("visibilitychange",()=>{document.hidden&&rt()}),{on:a,play:at,pause:rt,seek:gt,setMask:lt,duration:O,position:B,supported:!!zt,get track(){return v},get playing(){return H},get loading(){return y},get mask(){return M},get guided(){return l},get version(){let t=_(M);return t===0?"before":t===4?"after":"mix"}}}var kt=(e,a)=>a.querySelector(e),Vt=(e,a)=>Array.from(a.querySelectorAll(e)),mt=e=>(e=Math.max(0,Math.floor(e)),Math.floor(e/60)+":"+("0"+e%60).slice(-2)),Ut=e=>{let a=atob(e||""),m=new Float32Array(a.length);for(let n=0;n<a.length;n++)m[n]=a.charCodeAt(n)/255;return m};function Dt(e,a,m){let n=Vt("[data-track]",e),r=kt("[data-play]",e),S=kt("[data-time]",e),G=kt("[data-name]",e),b=kt("[data-seek]",e),z=kt("[data-status]",e),f=kt("canvas",e),v=f.getContext("2d"),H=Vt("[data-v]",e),g=e.dataset,L=n.map(i=>({title:i.dataset.title,before:i.dataset.before,after:i.dataset.after,dur:+i.dataset.dur,eb:Ut(i.dataset.eb),ea:Ut(i.dataset.ea),lib:!0})),k=0,y="before",M=0,l=null,q=1,V=null,Y=0,J=0,F=!1,U=!1,I=-1,D=0,P=0,O=1,B=0,et=0,_=()=>a.track===L[k],X=()=>(_()?a.duration():0)||L[k].dur,d=()=>_()?a.position():0,x=()=>y==="after"?L[k].ea:L[k].eb,R=()=>{let i=f.getBoundingClientRect();O=Math.min(2,window.devicePixelRatio||1),D=Math.max(1,Math.round(i.width)),P=Math.max(1,Math.round(i.height)),f.width=D*O,f.height=P*O,v.setTransform(O,0,0,O,0,0),T()},W=(i,h)=>i.map((C,tt)=>Math.round(C+(h[tt]-C)*M)),T=()=>{if(!D||!l)return;v.clearRect(0,0,D,P);let i=D<620?3:4,h=i+(D<620?2.5:3.6),C=Math.floor((D+h-i)/h),tt=(D-(C*h-(h-i)))/2,ct=P/2,it=Math.max(0,Math.min(1,d()/X())),Q=it*D,ft=W([246,242,234],[216,181,108]).join(","),u=l.length;for(let t=0;t<C;t++){let o=Math.floor(t/C*u),c=Math.max(o+1,Math.floor((t+1)/C*u)),s=0;for(let w=o;w<c;w++)l[w]>s&&(s=l[w]);let p=tt+t*h,E=Math.max(0,1-Math.abs(p+i/2-Q)/46),A=Math.max(i,s*(P-8)*(1+E*E*B*.22)),j=p+i/2<=Q;v.fillStyle=`rgba(${ft},${j?1:.34+.3*E*(B>.02?1:0)})`;let N=Math.min(P,A);v.beginPath(),v.roundRect?v.roundRect(p,ct-N/2,i,N,i/2):v.rect(p,ct-N/2,i,N),v.fill()}it>0&&(v.fillStyle="#fff",v.fillRect(Math.min(D-1.5,Q),0,1.5,P)),I>=0&&(v.fillStyle="rgba(255,255,255,.4)",v.fillRect(I,0,1,P))},$=i=>{if(q>=1)return!1;q=Math.min(1,(i-J)/620);let h=1-Math.pow(1-q,4),C=x(),tt=C.length,ct=V,it=new Float32Array(tt);for(let Q=0;Q<tt;Q++){let ft=ct[Math.min(ct.length-1,Q)];it[Q]=ft+(C[Q]-ft)*h}return l=it,M=Y+((y==="after"?1:0)-Y)*h,!0},Z=()=>{if(et)return;let i=h=>{let C=$(h);T(),et=C?requestAnimationFrame(i):0};et=requestAnimationFrame(i)},nt=()=>{if(!l||m){l=new Float32Array(x()),M=y==="after"?1:0,q=1,T();return}V=l,Y=M,q=0,J=performance.now(),Z()},K=()=>{let i=L[k];G.textContent=i.title,n.forEach((h,C)=>{h.setAttribute("aria-pressed",C===k?"true":"false"),h.classList.toggle("is-on",C===k&&_()&&a.playing)}),H.forEach(h=>h.setAttribute("aria-pressed",h.dataset.v===y?"true":"false")),e.dataset.version=y,rt()},rt=()=>{S.textContent=mt(d())+" / "+mt(X()),U||(b.value=Math.round(d()/X()*1e3)||0)},at=i=>a.play(L[k],{mask:y==="after"?[1,1,1,1]:[0,0,0,0],guided:!1,at:i}),lt=i=>{i!==y&&(y=i,_()&&a.setMask(i==="after"?[1,1,1,1]:[0,0,0,0]),K(),nt())},gt=(i,h)=>{let C=i===k;k=i,C||(l=l||new Float32Array(x()),nt()),K(),h&&at(C&&_()?void 0:0)};return r.addEventListener("click",()=>{_()&&a.playing?a.pause():at(_()?void 0:0)}),n.forEach((i,h)=>i.addEventListener("click",()=>{h===k&&_()&&a.playing?a.pause():gt(h,!0)})),H.forEach(i=>i.addEventListener("click",()=>{lt(i.dataset.v),(!_()||!a.playing)&&at(_()?void 0:0)})),b.addEventListener("input",()=>{U=!0;let i=b.value/1e3*X();S.textContent=mt(i)+" / "+mt(X())}),b.addEventListener("change",()=>{U=!1;let i=b.value/1e3*X();_()?(a.seek(i),a.playing||at(i)):at(i)}),b.addEventListener("pointermove",i=>{let h=f.getBoundingClientRect();I=Math.round(i.clientX-h.left),a.playing||T()}),b.addEventListener("pointerleave",()=>{I=-1,a.playing||T()}),e.addEventListener("keydown",i=>{let h=i.key.toLowerCase();i.metaKey||i.ctrlKey||i.altKey||(h==="a"?lt("after"):h==="b"&&lt("before"))}),a.on("track",({track:i})=>{let h=L.indexOf(i);h>=0&&h!==k&&(k=h,nt()),K()}),a.on("mask",({mask:i})=>{if(!_())return;let h=i[0]?"after":"before";h!==y&&(y=h,nt()),K()}),a.on("load",i=>{let h=_();e.classList.toggle("is-loading",i&&h),z.textContent=i&&h?g.loading:""}),a.on("error",()=>{(_()||!a.supported)&&(z.textContent=g.error)}),a.on("play",i=>{let h=_();e.classList.toggle("is-playing",i&&h),r.setAttribute("aria-label",i&&h?g.pause:g.playLabel),i||(B=0,F&&T()),K()}),a.on("end",()=>{K(),T()}),a.on("seek",()=>{rt(),T()}),a.on("level",i=>{!_()||!F||(B=m?0:i.bands[0],$(performance.now()),rt(),T())}),window.ResizeObserver?new ResizeObserver(R).observe(f):window.addEventListener("resize",R),new IntersectionObserver(i=>{F=i.some(h=>h.isIntersecting),F&&T()}).observe(f),a.supported||(z.textContent=g.error),l=new Float32Array(x()),R(),K(),{el:e,tracks:L,get visible(){return F},setVersion:lt,start:()=>at(_()?void 0:0)}}var Bt=`precision highp float;
uniform vec2 R;
uniform vec4 V;
uniform float T;
uniform vec4 H;
uniform vec4 G;
uniform vec4 E;
uniform vec3 L;
uniform vec4 W[6];
const float r = .35;
const float D = 15.;
#define X(i) (float(i)*1.2-1.8)
float box(float x, float a, float b, float s){ return smoothstep(a-s,a+s,x)*(1.-smoothstep(b-s,b+s,x)); }
float soft(vec3 d, vec2 l, float hw, float v0, float v1, float s){
float c = d.x*l.x + d.z*l.y; if (c < .02) return 0.;
float u = (d.x*l.y - d.z*l.x)/c, v = d.y/c;
return box(u,-hw,hw,s)*box(v,v0,v1,s*2.5);
}
vec2 az(float a){ return vec2(sin(a),cos(a)); }
float lobe(vec2 h, float a, float k){ return exp((dot(h,az(a))-1.)*k); }
vec3 env(vec3 d){
float k = L.y;
vec2 h = d.xz/max(1e-4,length(d.xz));
float up = smoothstep(-.5,.9,d.y);
vec3 c = vec3(0.);
c += vec3(1.,.92,.78)*.62*lobe(h,-.34+k*.6,5.5);
c += vec3(1.,.96,.89)*(4.6*soft(d,az(-.86+k),.105,-.6,4.2,.06)+.75*lobe(h,-.86+k,60.));
c += vec3(1.,.94,.84)*(2.1*soft(d,az(.98+k*.6),.05,-.6,3.6,.05)+.40*lobe(h,.98+k*.6,46.));
c += vec3(1.,.88,.70)*1.9*lobe(h,2.35,16.);
c += vec3(1.,.90,.76)*1.5*lobe(h,-2.45,18.);
c += vec3(1.,.94,.85)*.9*smoothstep(.55,.98,d.y);
c += vec3(.030,.026,.021);
return c*L.x*mix(.75,1.1,up);
}
float hit(vec3 o, vec3 d, float w, out float tb, out float cov){
float best = -1.; tb = 1e5; cov = 0.;
float a = d.x*d.x + d.z*d.z;
for (int i=0;i<4;i++){
float hx = i==0?H.x:i==1?H.y:i==2?H.z:H.w;
float ox = o.x-X(i), oz = o.z, top = hx-r;
float b = ox*d.x+oz*d.z;
float c0 = ox*ox+oz*oz;
float tm = -b/a; if (tm < 0.) continue;
float ym = o.y+d.y*tm;
float t, dd;
if (ym < top){
dd = sqrt(max(0.,c0-b*b/a));
if (dd > r+w) continue;
float q = max(0.,r*r-dd*dd);
t = tm - sqrt(q/a);
float y = o.y+d.y*t;
if (y > top){ vec3 oc = vec3(ox,o.y-top,oz); float bb=dot(oc,d); float cc=dot(oc,oc)-bb*bb; dd=sqrt(max(0.,cc)); if(dd>r+w) continue; t=-bb-sqrt(max(0.,r*r-cc)); }
} else {
vec3 oc = vec3(ox,o.y-top,oz); float bb = dot(oc,d); if (bb > 0.) continue;
float cc = dot(oc,oc)-bb*bb; dd = sqrt(max(0.,cc));
if (dd > r+w) continue;
t = -bb - sqrt(max(0.,r*r-cc));
float y = o.y+d.y*t;
if (y < top){ float dq = sqrt(max(0.,c0-b*b/a)); dd = dq; if (dd>r+w) continue; t = tm - sqrt(max(0.,r*r-dq*dq)/a); }
}
if (t < 1e-3 || t > tb) continue;
if (o.y+d.y*t < -.02) continue;
float cv = 1.-smoothstep(r-w,r+w,dd);
if (cv <= .003) continue;
tb = t; best = float(i); cov = cv;
}
return best;
}
vec3 normalAt(vec3 p, float i){
float hx = i<.5?H.x:i<1.5?H.y:i<2.5?H.z:H.w;
return normalize(vec3(p.x-(i*1.2-1.8), max(0.,p.y-(hx-r)), p.z));
}
float goldAt(vec3 p, float i){
float hx = i<.5?H.x:i<1.5?H.y:i<2.5?H.z:H.w;
float g = i<.5?G.x:i<1.5?G.y:i<2.5?G.z:G.w;
float lv = g*(hx+.24)-.12;
float a = atan(p.x-(i*1.2-1.8),p.z);
lv += .045*sin(a*2.+T*3.1+i)*(1.-smoothstep(.85,1.,g))*smoothstep(0.,.12,g);
return 1.-smoothstep(lv-.012,lv+.012,p.y);
}
float seam(vec3 p, float i){
float hx = i<.5?H.x:i<1.5?H.y:i<2.5?H.z:H.w;
float g = i<.5?G.x:i<1.5?G.y:i<2.5?G.z:G.w;
float lv = g*(hx+.24)-.12;
return exp(-abs(p.y-lv)*14.)*smoothstep(0.,.1,g)*(1.-smoothstep(.9,1.,g));
}
const vec3 AU = vec3(1.,.705,.305);
vec3 metal(vec3 n, vec3 v, float g, vec3 refl){
float c = clamp(dot(n,-v),0.,1.), f = pow(1.-c,5.);
vec3 F = mix(vec3(.052)+.55*f, AU+(1.-AU)*f, g);
return refl*F;
}
vec3 far(vec3 o, vec3 d, float w){
float t, cv; float i = hit(o,d,w,t,cv);
vec3 e = env(d);
if (d.y < -.001){ float tp = -o.y/d.y; if (tp < t){
vec3 q = vec3(d.x,-d.y,d.z); float ff = .04+.96*pow(1.-clamp(-d.y,0.,1.),5.); return env(q)*ff; } }
if (i < -.5) return e;
vec3 p = o+d*t, n = normalAt(p,i);
vec3 q = reflect(d,n);
return mix(e, metal(n,d,goldAt(p,i),env(q)), cv);
}
vec3 bar(vec3 o, vec3 d, float t, float i, float blur){
vec3 p = o+d*t, n = normalAt(p,i), q = reflect(d,n);
float g = goldAt(p,i);
vec3 c = metal(n,d,g,far(p+n*.004,q,.15+blur));
c *= mix(.72,1.12,smoothstep(0.,2.9,p.y));
c *= mix(.55,1.,smoothstep(0.,.32,p.y));
float e = i<.5?E.x:i<1.5?E.y:i<2.5?E.z:E.w;
c += g*AU*(.02+.16*e)*pow(clamp(dot(n,-d),0.,1.),2.);
c += vec3(1.,.72,.34)*2.6*seam(p,i);
return c;
}
vec4 ripple(vec2 p){
vec2 s = .0016*vec2(cos(p.x*1.7+T*.55)+.6*cos(p.x*3.1-T*.8+p.y), .8*sin(p.y*.9-T*.5+p.x*.6));
float gl = 0.;
for (int k=0;k<6;k++){
vec4 w = W[k]; if (w.z <= 0.) continue;
vec2 q = p-vec2(w.x,0.); float l = length(q)+1e-3;
float x = l-w.y*2.7;
float a = w.z*exp(-x*x*1.9)*exp(-w.y*1.15)/(1.+l*.35);
float sl = a*cos(x*9.5);
s += q/l*sl; gl += abs(sl)*(.35+.65*max(0.,-q.y/l));
}
for (int i=0;i<4;i++){
vec2 q = p-vec2(X(i),0.); float l = length(q)-r;
if (l < .5) s -= normalize(q)*.30*exp(-max(0.,l)*26.);
}
return vec4(normalize(vec3(-s.x,1.,-s.y)), gl);
}
vec3 back(vec3 d){
float x = d.x*D + V.x, y = d.y*D;
float g = exp(-(x*x)/8.-(y*y)/1.5)*L.z;
return vec3(1.,.66,.30)*g;
}
float hash(vec2 p){ vec3 q = fract(vec3(p.xyx)*.1031); q += dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
void main(){
vec2 uv = (gl_FragCoord.xy-.5*R)/R.y;
float px = V.z/R.y;
vec3 o = vec3(V.x, V.w, D);
vec3 d = normalize(vec3(uv.x*V.z + V.x - o.x, uv.y*V.z + V.y - V.w, -D));
float t, cv; float i = hit(o,d,px*.72,t,cv);
vec3 c;
bool below = d.y < -1e-5;
float tp = below ? -o.y/d.y : 1e5;
vec3 bg;
if (below){
vec3 p = o+d*tp; vec4 rn = ripple(p.xz); vec3 n = rn.xyz;
vec3 q = reflect(d,n); q.y = abs(q.y)+1e-4; q = normalize(q);
float f = .035+.965*pow(1.-clamp(-dot(d,n),0.,1.),5.);
f = mix(f,1.,.18);
float t2, c2; float j = hit(p+vec3(0.,.001,0.),q,px*1.1,t2,c2);
vec3 e = back(q);
if (j > -.5) e = mix(e, bar(p+vec3(0.,.001,0.),q,t2,j,.02), c2);
float ff = exp(-max(0.,-p.z)*.10);
bg = mix(back(d), e*f, ff);
float gm = dot(G,vec4(.4,.3,.2,.1));
bg += mix(vec3(.55),vec3(1.,.72,.34),gm)*rn.w*(.35+1.5*gm)*L.x*exp(-abs(p.x)*.22);
} else bg = back(d);
vec2 ed = min(gl_FragCoord.xy, R-gl_FragCoord.xy)/R.y;
bg *= smoothstep(0.,.20,ed.x)*smoothstep(0.,.10,ed.y);
c = bg;
if (i > -.5 && t < tp+.02) c = mix(bg, bar(o,d,t,i,0.), cv);
c = c*(1.+c*.12)/(1.+c*.62);
c = pow(max(c,0.),vec3(1./2.2));
c += (hash(gl_FragCoord.xy+fract(T)*61.)-.5)/255.*1.6;
gl_FragColor = vec4(c,1.);
}`;var Yt=[2.8,1.9,1.25,.75],Jt=5.6,Zt=24e5,Ft=(e,a,m)=>e+(a-e)*m;function te(e){let a=e.getExtension("WEBGL_debug_renderer_info"),m=String(e.getParameter(a?a.UNMASKED_RENDERER_WEBGL:e.RENDERER)||"");return/swiftshader|llvmpipe|softpipe|software|basic render/i.test(m)}function It(e,a,m={}){let n=!!m.reduced,r=e.getContext("webgl",{antialias:!1,alpha:!1,powerPreference:"high-performance",preserveDrawingBuffer:!1,failIfMajorPerformanceCaveat:location.hash!=="#debug"});if(!r||location.hash!=="#debug"&&te(r))return null;let S=r.getShaderPrecisionFormat(r.FRAGMENT_SHADER,r.HIGH_FLOAT);if(!S||S.precision<23)return null;let G=(u,t)=>{let o=r.createShader(u);return r.shaderSource(o,t),r.compileShader(o),o},b=r.createProgram(),z=G(r.VERTEX_SHADER,"attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}"),f=G(r.FRAGMENT_SHADER,Bt);r.attachShader(b,z),r.attachShader(b,f),r.linkProgram(b);let v=null,H=!1,g=!1,L=()=>{if(!r.getProgramParameter(b,r.LINK_STATUS))return window.console&&console.warn(r.getShaderInfoLog(f)),!1;r.useProgram(b);let u=r.createBuffer();r.bindBuffer(r.ARRAY_BUFFER,u),r.bufferData(r.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),r.STATIC_DRAW);let t=r.getAttribLocation(b,"a");return r.enableVertexAttribArray(t),r.vertexAttribPointer(t,2,r.FLOAT,!1,0,0),v={},["R","V","T","H","G","E","L","W"].forEach(o=>{v[o]=r.getUniformLocation(b,o)}),H=!0,!0},k=[1,1,1,1],y=[1,1,1,1],M=[0,0,0,0],l=[0,0,0,0],q=[0,0,0,0],V=[0,0,0,0],Y=[];for(let u=0;u<6;u++)Y.push({x:0,t:99,a:0});let J=new Float32Array(24),F=m.intro&&!n?0:1,U=1,I=m.intro&&!n?-.7:0,D=0,P=.02,O=.02,B=0,et=!1,_=!0,X=!0,d=0,x=0,R=2,W=3.2,T=0,$=0,Z=1,nt=m.onFirst,K=[0,0,7,1.7],rt=()=>{let u=e.getBoundingClientRect(),t=a.getBoundingClientRect();if(!u.width||!u.height||!t.height)return;let o=Math.min(2,window.devicePixelRatio||1),c=Math.sqrt(Zt/(u.width*u.height*o*o)),s=o*Math.min(1,c)*Z,p=Math.max(2,Math.round(u.width*s)),E=Math.max(2,Math.round(u.height*s));(e.width!==p||e.height!==E)&&(e.width=p,e.height=E);let A=Jt/t.height;K=[(u.left+u.width/2-(t.left+t.width/2))*A,(t.top+t.height/2-(u.top+u.height/2))*A,u.height*A,1.7],_=!0},at=()=>{if(!H||g)return;r.viewport(0,0,e.width,e.height),r.uniform2f(v.R,e.width,e.height),r.uniform4f(v.V,K[0],K[1],K[2],K[3]),r.uniform1f(v.T,R);let u=Yt.map((t,o)=>t+.21*q[o]*(.4+.6*k[o]));if(r.uniform4f(v.H,u[0],u[1],u[2],u[3]),r.uniform4f(v.G,k[0],k[1],k[2],k[3]),r.uniform4f(v.E,q[0],q[1],q[2],q[3]),r.uniform3f(v.L,F*(1+.1*q[0]+.35*B),I,P*(1+1.6*q[0])+.05*B),Y.forEach((t,o)=>{J[o*4]=t.x,J[o*4+1]=t.t,J[o*4+2]=t.t<4?t.a:0,J[o*4+3]=0}),r.uniform4fv(v.W,J),r.drawArrays(r.TRIANGLES,0,3),nt){let t=nt;nt=null,requestAnimationFrame(t)}},lt=(u,t)=>{if(n)return;let o=Y[0];Y.forEach(c=>{c.t>o.t&&(o=c)}),o.x=u*1.2-1.8,o.t=0,o.a=t},gt=u=>{d=requestAnimationFrame(gt);let t=Math.min(.05,(u-x)/1e3||.016);if(!et&&!i()&&u-x<30)return;let o=u-x;if(x=u,o<500&&($++,o>(et||i()?40:60)&&T++,$>45)){if(T>22){if(Z>.5)Z*=.8,rt();else if(o>60){g=!0,C(),m.onLost&&m.onLost();return}}$=T=0}R+=t;for(let s=0;s<4;s++){if(l[s]>0){l[s]-=t;continue}let p=y[s]-k[s];Math.abs(p)>5e-4||Math.abs(M[s])>.001?(M[s]+=(p*46-M[s]*11.5)*t,k[s]=Math.max(0,Math.min(1,k[s]+M[s]*t))):(k[s]=y[s],M[s]=0)}for(let s=0;s<4;s++)q[s]+=(V[s]-q[s])*(1-Math.exp(-t*(V[s]>q[s]?34:9)));Y.forEach(s=>{s.t+=t});let c=1-Math.exp(-t*3.2);F=Ft(F,U,1-Math.exp(-t*2.6)),P=Ft(P,O,c),B*=Math.exp(-t*3.4),I=Ft(I,D+(n?0:.07*Math.sin(R*.33)),1-Math.exp(-t*1.9)),!et&&!n&&(W-=t,W<0&&(W=5.5+Math.random()*3,lt(Math.floor(Math.random()*4),.045))),at()},i=()=>k.some((u,t)=>Math.abs(u-y[t])>.002)||F<.985||B>.02,h=()=>{d||!H||!X||document.hidden||(x=performance.now(),d=requestAnimationFrame(gt))},C=()=>{cancelAnimationFrame(d),d=0},tt=()=>{for(let u=0;u<4;u++)k[u]=y[u],q[u]=0;F=U,P=O,I=0,at()};new IntersectionObserver(u=>{X=u.some(t=>t.isIntersecting),X?(rt(),n?tt():h()):C()},{rootMargin:"60px"}).observe(e),document.addEventListener("visibilitychange",()=>{document.hidden?C():n||h()});let it=new ResizeObserver(()=>{rt(),(n||!d)&&at()});it.observe(e),it.observe(a),e.addEventListener("webglcontextlost",u=>{u.preventDefault(),g=!0,C(),m.onLost&&m.onLost()});let Q=()=>{if(!L()){m.onLost&&m.onLost();return}rt(),n?tt():(at(),h())},ft=r.getExtension("KHR_parallel_shader_compile");if(ft){let u=()=>{r.getProgramParameter(b,ft.COMPLETION_STATUS_KHR)?Q():setTimeout(u,30)};u()}else setTimeout(Q,0);return{gold(u,t=0){let o=0;u.forEach((c,s)=>{let p=c?1:0;p!==y[s]&&(y[s]=p,l[s]=t*o++)}),O=.004+.018*(u.filter(Boolean).length/4),n&&tt()},energy(u){for(let t=0;t<4;t++)V[t]=u[t]},ring:lt,flash(u){B=Math.max(B,u),n&&(B=0)},light(u){U=u,n&&tt()},aim(u){D=Math.max(-.22,Math.min(.22,u))},playing(u){et=u,u||(V.fill(0),W=3),n||h()},ok:()=>H&&!g}}var At=()=>{};function Ot(e){let a=[0,1,2,3].map(m=>{let n=document.createElement("i");return n.style.setProperty("--i",m),e.appendChild(n),n});return{gold(m,n=0){m.forEach((r,S)=>{a[S].style.transitionDelay=(n*S).toFixed(2)+"s",a[S].classList.toggle("is-raw",!r)})},light(m){e.style.opacity=m<1?(.25+.75*m).toFixed(2):""},energy:At,ring:At,flash:At,aim:At,playing:At,ok:()=>!0}}var st=(e,a)=>a.querySelector(e),Wt=(e,a)=>Array.from(a.querySelectorAll(e)),vt=[1,1,1,1],qt=[0,0,0,0];function Nt(e,a,m){let n=JSON.parse(st("[data-open]",e).textContent),r=Object.assign({parts:!0},n.track),S=st("canvas",e),G=st("[data-mark]",e),b=Wt("[data-part]",e),z=st("[data-play]",e),f=st("[data-info]",e),v=st("b",f),H=st("span",f),g=Wt("[data-v]",e),L=st(".stage__deck",e),k=st("[data-live-words]",e),y=st("[data-word]",k),M=st("[data-note]",k),l=null,q=!0,V=0,Y=!1,J=0,F=()=>a.track===r,U=()=>F()&&a.playing,I=(d,x,R,W)=>{clearTimeout(V),y.innerHTML="",d.forEach((T,$)=>{let Z=document.createElement("span");Z.textContent=T,(R===!0||R===$)&&(Z.className="is-gold"),y.appendChild(Z),$<d.length-1&&y.appendChild(document.createTextNode(" "))}),M.textContent=x||"",k.hidden=!1,e.classList.add("is-telling"),y.classList.remove("is-in"),y.offsetWidth,y.classList.add("is-in"),W&&(V=setTimeout(D,W))},D=()=>{clearTimeout(V),e.classList.remove("is-telling"),V=setTimeout(()=>{k.hidden=!0},420)},P=(d,x)=>{b.forEach((T,$)=>T.setAttribute("aria-pressed",d[$]?"true":"false"));let R=d.reduce((T,$)=>T+$,0),W=R===0?"before":R===4?"after":"";g.forEach(T=>T.setAttribute("aria-pressed",T.dataset.v===W?"true":"false")),e.dataset.version=W||"mix",l&&l.gold(d,x||0)},O=d=>{Y=!0,L.style.minHeight=L.offsetHeight+"px",d.guided&&(P(qt,.07),l&&l.light(.62),I([n.raw[0]],n.raw[1])),a.play(r,d)},B=()=>O({guided:!0,at:0,mask:qt});z.addEventListener("click",()=>{if(U()){a.pause();return}if(F()&&a.position()>.05){a.play(r);return}if(B(),window.innerWidth<900){let d=G.getBoundingClientRect();(d.top<40||d.bottom>window.innerHeight-40)&&e.scrollIntoView({block:"start",behavior:m?"auto":"smooth"})}}),b.forEach((d,x)=>d.addEventListener("click",()=>{if(!U()){F()&&a.position()>.05?a.play(r):B();return}let R=a.mask.slice();R[x]=R[x]?0:1,a.setMask(R),l&&R[x]&&l.ring(x,.11),I([n.steps[x][0]],n.steps[x][1],!!R[x],5200)})),g.forEach(d=>d.addEventListener("click",()=>{let x=d.dataset.v==="after",R=x?vt:qt;U()?a.setMask(R):(l&&l.light(1),O({guided:!1,mask:R,at:F()?void 0:0}),P(R,.05)),x?(I([n.done[0],n.done[1]],n.done[2],1,5200),l&&(l.flash(.7),l.ring(0,.16))):I([n.raw[0]],n.raw[1],!1,5200)})),a.on("mask",({mask:d,step:x,guided:R})=>{if(!F()||(P(d,R?0:.05),l&&l.light(1),!R||!x))return;let W=d.reduce((T,$)=>T+$,0);if(x.drop)I([n.done[0],n.done[1]],n.done[2],1,6500),l&&(l.flash(1),l.ring(0,.2),l.ring(1,.12));else if(W){let T=W-1;I([n.steps[T][0]],n.steps[T][1],!0),l&&l.ring(T,.13)}}),a.on("hush",()=>{F()&&l&&(l.light(.12),l.energy(qt))}),a.on("track",({track:d})=>{d!==r&&(D(),P(vt,.04),l&&(l.light(1),l.playing(!1)))}),a.on("load",d=>{clearTimeout(J),F()&&(d?J=setTimeout(()=>e.classList.add("is-loading"),350):e.classList.remove("is-loading"))}),a.on("error",()=>{F()&&(D(),P(vt,0),v.textContent=n.error)}),a.on("play",d=>{let x=d&&F();e.classList.toggle("is-playing",x),z.setAttribute("aria-label",x?n.pause:n.playLabel),v.textContent=x?r.title:Y?n.again:n.play,x||(H.textContent=n.note),l&&l.playing(x||d&&q),!d&&F()&&(D(),l&&l.light(1))}),a.on("end",d=>{d===r&&P(vt,.05)}),a.on("level",d=>{if(F()){let x=mt(d.position)+" / "+mt(d.duration);H.textContent!==x&&(H.textContent=x),e.style.setProperty("--p",(d.position/d.duration).toFixed(4))}l&&q&&!m&&l.energy(d.bands)}),a.on("hit",d=>{l&&q&&!m&&!(F()&&a.guided&&d.i>1)&&l.ring(d.i,(d.i===0?.085:.035)*d.v*(a.mask[d.i]?1:.55))}),window.addEventListener("resize",()=>{L.style.minHeight=""},{passive:!0}),e.addEventListener("pointermove",d=>{!l||d.pointerType==="touch"||l.aim((d.clientX/window.innerWidth-.5)*.42)},{passive:!0}),new IntersectionObserver(d=>{q=d.some(x=>x.isIntersecting)},{rootMargin:"0px 0px -18% 0px"}).observe(G);let et=()=>{e.classList.remove("is-live"),l=Ot(st(".stage__poster",e)),l.gold(a.track===r?a.mask:vt)},_=()=>{l=It(S,G,{reduced:m,intro:!1,onFirst:()=>e.classList.add("is-live"),onLost:et}),l?l.gold(a.track===r?a.mask:vt):et()},X=window.requestIdleCallback||(d=>setTimeout(d,200));return document.readyState==="complete"?X(_,{timeout:1200}):window.addEventListener("load",()=>X(_,{timeout:1200})),P(vt),{el:e,track:r,get visible(){return q}}}var Ct=(e,a)=>a.querySelector(e),ee=(e,a)=>Array.from(a.querySelectorAll(e));function $t(e,a,m){let n=Ct("[data-play]",e),r=Ct("[data-close]",e),S=Ct("[data-name]",e),G=ee("[data-v]",e),b=!1,z=!1,f=()=>{let g=!b&&!!a.track&&(a.playing||z&&a.position()>.05)&&!m.some(L=>L&&L.visible);g!==z&&(z=g,e.classList.toggle("is-up",g),e.inert=!g)};n.addEventListener("click",()=>{a.playing?a.pause():a.play(a.track)}),r.addEventListener("click",()=>{a.pause(),b=!0,f()}),G.forEach(g=>g.addEventListener("click",()=>{a.setMask(g.dataset.v==="after"?[1,1,1,1]:[0,0,0,0]),a.playing||a.play(a.track)}));let v=()=>{let g=a.version;G.forEach(L=>L.setAttribute("aria-pressed",L.dataset.v===g?"true":"false"))};a.on("track",({track:g})=>{S.textContent=g.title,b=!1,v()}),a.on("mask",v),a.on("play",g=>{e.classList.toggle("is-playing",g),n.setAttribute("aria-label",g?e.dataset.pause:e.dataset.playLabel),g&&(b=!1),v(),f()}),e.inert=!0;let H=0;a.on("level",()=>{H++%12===0&&f()}),window.addEventListener("scroll",()=>{a.track&&requestAnimationFrame(f)},{passive:!0})}function Kt(e,a,m){let n=document.documentElement,r=document.querySelector(".site-header .brand__mark"),S=r?Array.from(r.querySelectorAll("rect")):[],G=a?[]:Array.from(document.querySelectorAll("[data-needle]")),b=document.querySelector("[data-play-any]"),z=!1,f=G.length?G[0].closest("section"):null;f&&new IntersectionObserver(y=>{z=y[y.length-1].isIntersecting},{rootMargin:"60px"}).observe(f);let v={vu:-46,gr:23.5,opto:23.5},H={vu:.24,gr:.42,opto:.14},g={vu:.1,gr:.13,opto:.035},L=G.map(()=>0);e.on("play",y=>{a||n.classList.toggle("is-sounding",y),y||(S.forEach(M=>{M.style.transform=""}),G.forEach((M,l)=>{M.style.transform="",L[l]=0})),b&&(b.lastElementChild.textContent=y?b.dataset.stop:b.dataset.start)});let k=({mask:y})=>S.forEach((M,l)=>{M.style.fill=y[l]?"var(--gold)":""});e.on("mask",k),e.on("track",k),b&&e.supported&&(b.hidden=!1,b.dataset.start=b.lastElementChild.textContent,b.addEventListener("click",()=>{e.playing?e.pause():e.track?e.play(e.track,{mask:e.mask}):m()})),!a&&e.on("level",y=>{S.forEach((M,l)=>{M.style.transform=`scaleY(${(.62+.46*y.bands[l]).toFixed(3)})`}),z&&G.forEach((M,l)=>{let q=M.dataset.needle,V=q==="vu"?Math.min(1,y.vu*1.02):q==="gr"?Math.max(y.bands[1],y.bands[0]*.8)*y.vu:y.vu*y.vu*.85;L[l]+=(V-L[l])*(V>L[l]?H[q]:g[q]),M.style.transform=`rotate(${(q==="vu"?v.vu+84*L[l]:v[q]-44*L[l]).toFixed(2)}deg)`})})}var Gt=window.matchMedia("(prefers-reduced-motion: reduce)").matches,Lt=Pt(),Mt=e=>document.querySelector(e),Tt=Mt("[data-hero]")?Nt(Mt("[data-hero]"),Lt,Gt):null,Et=Mt("[data-ab]")?Dt(Mt("[data-ab]"),Lt,Gt):null;Mt("[data-mini]")&&$t(Mt("[data-mini]"),Lt,[Tt,Et]);Kt(Lt,Gt,()=>{Et?(Et.setVersion("after"),Et.start()):Tt&&Tt.start()});location.hash==="#debug"&&(window.__ap={engine:Lt,open:Tt,player:Et});})();
