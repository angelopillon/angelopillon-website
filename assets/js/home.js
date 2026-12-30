(()=>{var zt=window.AudioContext||window.webkitAudioContext,bt=140,xt=5e3,jt=Math.SQRT1_2,wt=.94,_t=e=>Math.pow(10,e/20),Qt=/iP(hone|ad|od)/.test(navigator.userAgent)||navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1,pt=null;function Pt(e){try{if(navigator.audioSession){navigator.audioSession.type=e?"playback":"auto";return}}catch{}if(!Qt)return;if(!e){pt&&pt.pause();return}if(!pt){let n=new Uint8Array(844),r=new DataView(n.buffer),R=(F,y)=>{for(let S=0;S<y.length;S++)n[F+S]=y.charCodeAt(S)};R(0,"RIFF"),r.setUint32(4,836,!0),R(8,"WAVEfmt "),r.setUint32(16,16,!0),r.setUint16(20,1,!0),r.setUint16(22,1,!0),r.setUint32(24,8e3,!0),r.setUint32(28,8e3,!0),r.setUint16(32,1,!0),r.setUint16(34,8,!0),R(36,"data"),r.setUint32(40,800,!0),n.fill(128,44),pt=document.createElement("audio"),pt.setAttribute("playsinline",""),pt.setAttribute("x-webkit-airplay","deny"),pt.loop=!0,pt.src=URL.createObjectURL(new Blob([n],{type:"audio/wav"}))}let a=pt.play();a&&a.catch&&a.catch(()=>{})}function Vt(){let e={},a=(t,o)=>{(e[t]=e[t]||[]).push(o)},p=(t,o)=>(e[t]||[]).forEach(i=>i(o)),n=null,r=null,R=null,F=null,y=null,S=null,f=null,g=null,C=!1,v=0,L=0,x=0,b=!1,E=[0,0,0,0],l=!1,T=[],U=new Map,Z=()=>{if(n)return;n=new zt({latencyHint:"interactive"}),n.onstatechange=()=>{C&&n.state!=="running"&&it()},r=n.createGain(),r.gain.value=wt,r.connect(n.destination),R=n.createAnalyser(),R.fftSize=2048,R.smoothingTimeConstant=0,r.connect(R);let t=n.createChannelSplitter(2),o=n.createGain(),i=n.createGain();o.gain.value=.5,i.gain.value=-.5,F=n.createAnalyser(),F.fftSize=1024,r.connect(t),t.connect(o,0),t.connect(i,1),o.connect(F),i.connect(F),y=n.createWaveShaper();let c=4097,h=new Float32Array(c),M=.8;for(let K=0;K<c;K++){let J=K/(c-1)*4-2,A=Math.abs(J);h[K]=Math.sign(J)*(A<=M?A:M+(1.04-M)*Math.tanh((A-M)/(1.04-M)))}y.curve=h,y.oversample="2x";let k=n.createGain();k.gain.value=.5,S=n.createGain(),S.gain.value=0,k.connect(y),y.connect(S),S.connect(r),y.input=k},tt=t=>{if(!U.has(t)){let o=fetch(t).then(i=>{if(!i.ok)throw new Error(i.status);return i.arrayBuffer()}).then(i=>new Promise((c,h)=>{let M=n.decodeAudioData(i,c,h);M&&M.catch&&M.catch(h)}));o.catch(()=>U.delete(t)),U.set(t,o)}return U.get(t)},$=(t,o)=>{let i=n.createBiquadFilter();return i.type=t,i.frequency.value=o,i.Q.value=20*Math.log10(jt),i},q=(t,o,i)=>{let c=$(t,o),h=$(t,o);return i.connect(c),c.connect(h),h},j=t=>{let o=[0,1,2,3].map(()=>{let rt=n.createGain();return rt.gain.value=0,rt}),i=n.createChannelSplitter(2);t.connect(i);let c=n.createGain(),h=n.createGain(),M=n.createGain(),k=n.createGain(),K=n.createGain(),J=n.createGain();M.gain.value=k.gain.value=K.gain.value=.5,J.gain.value=-.5,[c,h].forEach(rt=>{rt.channelCount=1,rt.channelCountMode="explicit"}),i.connect(M,0),i.connect(k,1),M.connect(c),k.connect(c),i.connect(K,0),i.connect(J,1),K.connect(h),J.connect(h);let A=(rt,Rt)=>{let mt=n.createChannelMerger(2);rt.connect(mt,0,0),rt.connect(mt,0,1),mt.connect(Rt)},et=(rt,Rt)=>{let mt=n.createChannelMerger(2),St=n.createGain();St.gain.value=-1,rt.connect(St),rt.connect(mt,0,0),St.connect(mt,0,1),mt.connect(Rt)};A(q("lowpass",bt,c),o[0]),et(q("lowpass",bt,h),o[0]);let st=q("highpass",bt,c),yt=q("highpass",bt,h);return A(q("lowpass",xt,st),o[1]),A(q("highpass",xt,st),o[3]),et(q("lowpass",xt,yt),o[2]),et(q("highpass",xt,yt),o[2]),o.forEach(rt=>rt.connect(y.input)),o},D=()=>{f&&(W(),[f.ib,f.ia,f.db,f.da].concat(f.pb||[],f.pa||[]).forEach(t=>{try{t.disconnect()}catch{}}),f=null)},B=(t,o,i)=>{D();let c=()=>{let h=n.createGain();return h.gain.value=0,h};if(f={tr:t,b:o,a:i,ib:n.createGain(),ia:n.createGain(),db:c(),da:c(),dur:Math.min(o.duration,i.duration),lead:0},f.ib.connect(f.db),f.ia.connect(f.da),f.db.connect(r),f.da.connect(r),t.parts){f.pb=j(f.ib),f.pa=j(f.ia);let h=i.getChannelData(0),M=Math.min(h.length,i.sampleRate),k=0;for(;k<M&&Math.abs(h[k])<.02;)k++;f.lead=k<M?k/i.sampleRate:.05}},_=()=>f&&f.tr===g?f.dur:g?g.dur:0,I=()=>C?Math.max(0,Math.min(_(),v+n.currentTime-L)):v,at=()=>Math.min(.25,n&&(n.outputLatency||n.baseLatency)||0),H=t=>t[0]+t[1]+t[2]+t[3],Q=t=>{let o=H(t),i=f.tr.delta||0,c=_t(-i*(1-o/4)),h=_t(i*(o/4));return{db:o===0?1:0,da:o===4?1:0,sp:o===0||o===4?0:1,pa:t.map(k=>k?c:0),pb:t.map(k=>k?0:h)}},O=(t,o,i,c)=>{t.cancelScheduledValues(i),t.setTargetAtTime(o,i,c/3)},u=(t,o,i)=>{if(!f)return;let c=Q(t);if(O(f.db.gain,c.db,o,i),O(f.da.gain,c.da,o,i),f.pa){if(O(S.gain,c.sp,o,i),c.sp)for(let h=0;h<4;h++)O(f.pa[h].gain,c.pa[h],o,i),O(f.pb[h].gain,c.pb[h],o,i)}else O(S.gain,0,o,i)},w=()=>{T.forEach(clearTimeout),T=[]},z=(t,o)=>{let i=(L+(t-v)-n.currentTime+at())*1e3;i>-40&&T.push(setTimeout(o,Math.max(0,i)))},G=t=>{let o=[0,0,0,0];return g.steps.forEach(i=>{t>=f.lead+i.at-.002&&(o=i.mask.slice())}),o},P=()=>{w(),E=G(v),u(E,L,.006),r.gain.cancelScheduledValues(0),r.gain.setValueAtTime(wt,L),g.steps.forEach(t=>{let o=f.lead+t.at;if(o<=v)return;let i=L+(o-v),c=Q(t.mask),h=(k,K,J)=>k.setTargetAtTime(K,i-.004,J/3);t.drop&&(r.gain.setValueAtTime(wt,i-t.drop),r.gain.linearRampToValueAtTime(1e-4,i-t.drop+.03),r.gain.setValueAtTime(1e-4,i-.006),r.gain.linearRampToValueAtTime(wt,i-.001),z(o-t.drop,()=>{l&&p("hush",t)}));let M=t.drop?.003:.03;if(h(f.db.gain,c.db,M),h(f.da.gain,c.da,M),h(S.gain,c.sp,M),c.sp)for(let k=0;k<4;k++)h(f.pa[k].gain,c.pa[k],M),h(f.pb[k].gain,c.pb[k],M);z(o,()=>{l&&(E=t.mask.slice(),t===g.steps[g.steps.length-1]&&(l=!1),p("mask",{mask:E,step:t,guided:!0}))})})};function W(){w(),!(!f||!f.sb)&&([f.sb,f.sa].forEach(t=>{t.onended=null;try{t.stop()}catch{}t.disconnect()}),f.sb=f.sa=null)}let Y=()=>{W();let t=n.createBufferSource(),o=n.createBufferSource(),i=Math.max(0,Math.min(v,f.dur-.05)),c=n.currentTime+.05;t.buffer=f.b,o.buffer=f.a,t.connect(f.ib),o.connect(f.ia),t.start(c,i),o.start(c,i),v=i,L=c,f.sb=t,f.sa=o,t.onended=()=>{C&&I()>=_()-.08&&(it(),v=0,p("end",g))},l?P():(r.gain.cancelScheduledValues(0),r.gain.setValueAtTime(wt,c),u(E,c,.006))},X=t=>{C=t,p("play",t),t&&d()},it=()=>{C&&(v=I(),W(),X(!1),Pt(!1))},ut=(t,o={})=>{if(!zt)return p("error"),Promise.resolve(!1);Pt(!0),Z();let i=++x,c=t!==g;c&&(C&&(W(),C=!1,p("play",!1)),g=t,v=0),o.at!==void 0&&(v=o.at),o.guided!==void 0&&(l=o.guided),o.mask&&(E=o.mask.slice()),p("track",{track:g,changed:c,mask:l?[0,0,0,0]:E});let h=n.state!=="running"?Promise.race([n.resume().catch(()=>{}),new Promise(M=>setTimeout(M,1500))]):Promise.resolve();return f&&f.tr===t?h.then(()=>i!==x?!1:(Y(),X(!0),!0)):(b=!0,p("load",!0),Promise.all([tt(t.before),tt(t.after),h]).then(([M,k])=>{if(i!==x)return!1;b=!1,p("load",!1);let K=new Set([t.before,t.after]);return[...U.keys()].forEach(J=>{K.has(J)||U.delete(J)}),B(t,M,k),Y(),X(!0),!0}).catch(()=>(i!==x||(b=!1,p("load",!1),p("error")),!1)))},ht=(t,o={})=>{let i=l;l=!1,E=t.slice(),f&&C&&(i&&(w(),r.gain.cancelScheduledValues(0),r.gain.setTargetAtTime(wt,n.currentTime,.01)),u(E,n.currentTime,o.fast?.012:.04)),p("mask",{mask:E,step:null,guided:!1})},lt=t=>{v=Math.max(0,Math.min(t,Math.max(0,_()-.05))),C&&Y(),p("seek",v)},N={f:null,s:null},ot=[0,0,0,0],s=[0,0,0,0],m=[0,0,0,0],V=0,nt=0,ft=0,dt=t=>{N.f||(N.f=new Float32Array(R.frequencyBinCount),N.s=new Float32Array(F.fftSize)),R.getFloatFrequencyData(N.f),F.getFloatTimeDomainData(N.s);let o=n.sampleRate/R.fftSize,i=(A,et)=>{let st=0;for(let yt=Math.max(1,Math.floor(A/o));yt<=Math.min(N.f.length-1,Math.ceil(et/o));yt++)st+=Math.pow(10,N.f[yt]/10);return 10*Math.log10(st+1e-12)},c=0;for(let A=0;A<N.s.length;A++)c+=N.s[A]*N.s[A];let h=[i(28,bt),i(bt,xt),10*Math.log10(c/N.s.length+1e-12),i(xt,15e3)],M=[-38,-44,-52,-60],k=[-7,-16,-21,-26];for(let A=0;A<4;A++){let et=Math.max(0,Math.min(1,(h[A]-M[A])/(k[A]-M[A])));ot[A]=et*et*(3-2*et);let st=ot[A]-s[A];s[A]+=(ot[A]-s[A])*.12,st>(A?.2:.16)&&ot[A]>.28&&t-m[A]>(A===0?260:A===3?420:520)&&(m[A]=t,p("hit",{i:A,v:Math.min(1,ot[A])}))}let K=10*Math.log10(Math.pow(10,h[0]/10)+Math.pow(10,h[1]/10)+Math.pow(10,h[3]/10)),J=Math.min(.1,(t-ft)/1e3||.016);ft=t,V+=(K-V)*(1-Math.exp(-J/.13)),p("level",{bands:ot,vu:Math.max(0,Math.min(1,(V+30)/27)),position:I(),duration:_()})},d=()=>{cancelAnimationFrame(nt);let t=o=>{C&&(dt(o),nt=requestAnimationFrame(t))};nt=requestAnimationFrame(t)};return document.addEventListener("visibilitychange",()=>{document.hidden&&it()}),{on:a,play:ut,pause:it,seek:lt,setMask:ht,duration:_,position:I,supported:!!zt,get track(){return g},get playing(){return C},get loading(){return b},get mask(){return E},get guided(){return l},get version(){let t=H(E);return t===0?"before":t===4?"after":"mix"}}}var kt=(e,a)=>a.querySelector(e),Ut=(e,a)=>Array.from(a.querySelectorAll(e)),gt=e=>(e=Math.max(0,Math.floor(e)),Math.floor(e/60)+":"+("0"+e%60).slice(-2)),Ft=e=>e.replace(/\d/g,"<i>$&</i>"),Dt=e=>{let a=atob(e||""),p=new Float32Array(a.length);for(let n=0;n<a.length;n++)p[n]=a.charCodeAt(n)/255;return p};function Bt(e,a,p){let n=Ut("[data-track]",e),r=kt("[data-play]",e),R=kt("[data-time]",e),F=kt("[data-name]",e),y=kt("[data-seek]",e),S=kt("[data-status]",e),f=kt("canvas",e),g=f.getContext("2d"),C=Ut("[data-v]",e),v=e.dataset,L=n.map(s=>({title:s.dataset.title,before:s.dataset.before,after:s.dataset.after,dur:+s.dataset.dur,eb:Dt(s.dataset.eb),ea:Dt(s.dataset.ea),lib:!0})),x=0,b="before",E=0,l=null,T=1,U=null,Z=0,tt=0,$=!1,q=!1,j=-1,D=0,B=0,_=1,I=0,at=0,H=()=>a.track===L[x],Q=()=>(H()?a.duration():0)||L[x].dur,O=()=>H()?a.position():0,u=()=>b==="after"?L[x].ea:L[x].eb,w=()=>{let s=f.getBoundingClientRect();_=Math.min(2,window.devicePixelRatio||1),D=Math.max(1,Math.round(s.width)),B=Math.max(1,Math.round(s.height)),f.width=D*_,f.height=B*_,g.setTransform(_,0,0,_,0,0),G()},z=(s,m)=>s.map((V,nt)=>Math.round(V+(m[nt]-V)*E)),G=()=>{if(!D||!l)return;g.clearRect(0,0,D,B);let s=D<620?3:4,m=s+(D<620?2.5:3.6),V=Math.floor((D+m-s)/m),nt=(D-(V*m-(m-s)))/2,ft=B/2,dt=Math.max(0,Math.min(1,O()/Q())),d=dt*D,t=z([246,242,234],[216,181,108]).join(","),o=l.length;for(let i=0;i<V;i++){let c=Math.floor(i/V*o),h=Math.max(c+1,Math.floor((i+1)/V*o)),M=0;for(let st=c;st<h;st++)l[st]>M&&(M=l[st]);let k=nt+i*m,K=Math.max(0,1-Math.abs(k+s/2-d)/46),J=Math.max(s,M*(B-8)*(1+K*K*I*.22)),A=k+s/2<=d;g.fillStyle=`rgba(${t},${A?1:.34+.3*K*(I>.02?1:0)})`;let et=Math.min(B,J);g.beginPath(),g.roundRect?g.roundRect(k,ft-et/2,s,et,s/2):g.rect(k,ft-et/2,s,et),g.fill()}dt>0&&(g.fillStyle="#fff",g.fillRect(Math.min(D-1.5,d),0,1.5,B)),j>=0&&(g.fillStyle="rgba(255,255,255,.4)",g.fillRect(j,0,1,B))},P=s=>{if(T>=1)return!1;T=Math.min(1,(s-tt)/620);let m=1-Math.pow(1-T,4),V=u(),nt=V.length,ft=U,dt=new Float32Array(nt);for(let d=0;d<nt;d++){let t=ft[Math.min(ft.length-1,d)];dt[d]=t+(V[d]-t)*m}return l=dt,E=Z+((b==="after"?1:0)-Z)*m,!0},W=()=>{if(at)return;let s=m=>{let V=P(m);G(),at=V?requestAnimationFrame(s):0};at=requestAnimationFrame(s)},Y=()=>{if(!l||p){l=new Float32Array(u()),E=b==="after"?1:0,T=1,G();return}U=l,Z=E,T=0,tt=performance.now(),W()},X=()=>{let s=L[x];F.textContent=s.title,n.forEach((m,V)=>{m.setAttribute("aria-pressed",V===x?"true":"false"),m.classList.toggle("is-on",V===x&&H()&&a.playing)}),C.forEach(m=>m.setAttribute("aria-pressed",m.dataset.v===b?"true":"false")),e.dataset.version=b,ht()},it="",ut=s=>{s!==it&&(it=s,R.innerHTML=Ft(s))},ht=()=>{ut(gt(O())+" / "+gt(Q())),q||(y.value=Math.round(O()/Q()*1e3)||0)},lt=s=>a.play(L[x],{mask:b==="after"?[1,1,1,1]:[0,0,0,0],guided:!1,at:s}),N=s=>{s!==b&&(b=s,H()&&a.setMask(s==="after"?[1,1,1,1]:[0,0,0,0]),X(),Y())},ot=(s,m)=>{let V=s===x;x=s,V||(l=l||new Float32Array(u()),Y()),X(),m&&lt(V&&H()?void 0:0)};return r.addEventListener("click",()=>{H()&&a.playing?a.pause():lt(H()?void 0:0)}),n.forEach((s,m)=>s.addEventListener("click",()=>{m===x&&H()&&a.playing?a.pause():ot(m,!0)})),C.forEach(s=>s.addEventListener("click",()=>{N(s.dataset.v),(!H()||!a.playing)&&lt(H()?void 0:0)})),y.addEventListener("input",()=>{q=!0;let s=y.value/1e3*Q();ut(gt(s)+" / "+gt(Q()))}),y.addEventListener("change",()=>{q=!1;let s=y.value/1e3*Q();H()?(a.seek(s),a.playing||lt(s)):lt(s)}),y.addEventListener("pointermove",s=>{let m=f.getBoundingClientRect();j=Math.round(s.clientX-m.left),a.playing||G()}),y.addEventListener("pointerleave",()=>{j=-1,a.playing||G()}),e.addEventListener("keydown",s=>{let m=s.key.toLowerCase();s.metaKey||s.ctrlKey||s.altKey||(m==="a"?N("after"):m==="b"&&N("before"))}),a.on("track",({track:s})=>{let m=L.indexOf(s);m>=0&&m!==x&&(x=m,Y()),X()}),a.on("mask",({mask:s})=>{if(!H())return;let m=s[0]?"after":"before";m!==b&&(b=m,Y()),X()}),a.on("load",s=>{let m=H();e.classList.toggle("is-loading",s&&m),S.textContent=s&&m?v.loading:""}),a.on("error",()=>{(H()||!a.supported)&&(S.textContent=v.error)}),a.on("play",s=>{let m=H();e.classList.toggle("is-playing",s&&m),r.setAttribute("aria-label",s&&m?v.pause:v.playLabel),s||(I=0,$&&G()),X()}),a.on("end",()=>{X(),G()}),a.on("seek",()=>{ht(),G()}),a.on("level",s=>{!H()||!$||(I=p?0:s.bands[0],P(performance.now()),ht(),G())}),window.ResizeObserver?new ResizeObserver(w).observe(f):window.addEventListener("resize",w),new IntersectionObserver(s=>{$=s.some(m=>m.isIntersecting),$&&G()}).observe(f),a.supported||(S.textContent=v.error),l=new Float32Array(u()),w(),X(),{el:e,tracks:L,get visible(){return $},setVersion:N,start:()=>lt(H()?void 0:0)}}var It=`precision highp float;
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
}`;var Jt=[2.8,1.9,1.25,.75],Zt=5.6,te=24e5,Ct=(e,a,p)=>e+(a-e)*p;function ee(e){let a=e.getExtension("WEBGL_debug_renderer_info"),p=String(e.getParameter(a?a.UNMASKED_RENDERER_WEBGL:e.RENDERER)||"");return/swiftshader|llvmpipe|softpipe|software|basic render/i.test(p)}function Ot(e,a,p={}){let n=!!p.reduced,r=e.getContext("webgl",{antialias:!1,alpha:!1,powerPreference:"high-performance",preserveDrawingBuffer:!1,failIfMajorPerformanceCaveat:location.hash!=="#debug"});if(!r||location.hash!=="#debug"&&ee(r))return null;let R=r.getShaderPrecisionFormat(r.FRAGMENT_SHADER,r.HIGH_FLOAT);if(!R||R.precision<23)return null;let F=(d,t)=>{let o=r.createShader(d);return r.shaderSource(o,t),r.compileShader(o),o},y=r.createProgram(),S=F(r.VERTEX_SHADER,"attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}"),f=F(r.FRAGMENT_SHADER,It);r.attachShader(y,S),r.attachShader(y,f),r.linkProgram(y);let g=null,C=!1,v=!1,L=()=>{if(!r.getProgramParameter(y,r.LINK_STATUS))return window.console&&console.warn(r.getShaderInfoLog(f)),!1;r.useProgram(y);let d=r.createBuffer();r.bindBuffer(r.ARRAY_BUFFER,d),r.bufferData(r.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),r.STATIC_DRAW);let t=r.getAttribLocation(y,"a");return r.enableVertexAttribArray(t),r.vertexAttribPointer(t,2,r.FLOAT,!1,0,0),g={},["R","V","T","H","G","E","L","W"].forEach(o=>{g[o]=r.getUniformLocation(y,o)}),C=!0,!0},x=[1,1,1,1],b=[1,1,1,1],E=[0,0,0,0],l=[0,0,0,0],T=[0,0,0,0],U=[0,0,0,0],Z=[];for(let d=0;d<6;d++)Z.push({x:0,t:99,a:0});let tt=new Float32Array(24),$=p.intro&&!n?0:1,q=1,j=p.intro&&!n?-.7:0,D=0,B=.02,_=.02,I=0,at=!1,H=!0,Q=!0,O=0,u=0,w=2,z=3.2,G=0,P=0,W=1,Y=p.onFirst,X=[0,0,7,1.7],it=()=>{let d=e.getBoundingClientRect(),t=a.getBoundingClientRect();if(!d.width||!d.height||!t.height)return;let o=Math.min(2,window.devicePixelRatio||1),i=Math.sqrt(te/(d.width*d.height*o*o)),c=o*Math.min(1,i)*W,h=Math.max(2,Math.round(d.width*c)),M=Math.max(2,Math.round(d.height*c));(e.width!==h||e.height!==M)&&(e.width=h,e.height=M);let k=Zt/t.height;X=[(d.left+d.width/2-(t.left+t.width/2))*k,(t.top+t.height/2-(d.top+d.height/2))*k,d.height*k,1.7],H=!0},ut=()=>{if(!C||v)return;r.viewport(0,0,e.width,e.height),r.uniform2f(g.R,e.width,e.height),r.uniform4f(g.V,X[0],X[1],X[2],X[3]),r.uniform1f(g.T,w);let d=Jt.map((t,o)=>t+.21*T[o]*(.4+.6*x[o]));if(r.uniform4f(g.H,d[0],d[1],d[2],d[3]),r.uniform4f(g.G,x[0],x[1],x[2],x[3]),r.uniform4f(g.E,T[0],T[1],T[2],T[3]),r.uniform3f(g.L,$*(1+.1*T[0]+.35*I),j,B*(1+1.6*T[0])+.05*I),Z.forEach((t,o)=>{tt[o*4]=t.x,tt[o*4+1]=t.t,tt[o*4+2]=t.t<4?t.a:0,tt[o*4+3]=0}),r.uniform4fv(g.W,tt),r.drawArrays(r.TRIANGLES,0,3),Y){let t=Y;Y=null,requestAnimationFrame(t)}},ht=(d,t)=>{if(n)return;let o=Z[0];Z.forEach(i=>{i.t>o.t&&(o=i)}),o.x=d*1.2-1.8,o.t=0,o.a=t},lt=d=>{O=requestAnimationFrame(lt);let t=Math.min(.05,(d-u)/1e3||.016);if(!at&&!N()&&d-u<30)return;let o=d-u;if(u=d,o<500&&(P++,o>(at||N()?40:60)&&G++,P>45)){if(G>22){if(W>.5)W*=.8,it();else if(o>60){v=!0,s(),p.onLost&&p.onLost();return}}P=G=0}w+=t;for(let c=0;c<4;c++){if(l[c]>0){l[c]-=t;continue}let h=b[c]-x[c];Math.abs(h)>5e-4||Math.abs(E[c])>.001?(E[c]+=(h*46-E[c]*11.5)*t,x[c]=Math.max(0,Math.min(1,x[c]+E[c]*t))):(x[c]=b[c],E[c]=0)}for(let c=0;c<4;c++)T[c]+=(U[c]-T[c])*(1-Math.exp(-t*(U[c]>T[c]?34:9)));Z.forEach(c=>{c.t+=t});let i=1-Math.exp(-t*3.2);$=Ct($,q,1-Math.exp(-t*2.6)),B=Ct(B,_,i),I*=Math.exp(-t*3.4),j=Ct(j,D+(n?0:.07*Math.sin(w*.33)),1-Math.exp(-t*1.9)),!at&&!n&&(z-=t,z<0&&(z=5.5+Math.random()*3,ht(Math.floor(Math.random()*4),.045))),ut()},N=()=>x.some((d,t)=>Math.abs(d-b[t])>.002)||$<.985||I>.02,ot=()=>{O||!C||!Q||document.hidden||(u=performance.now(),O=requestAnimationFrame(lt))},s=()=>{cancelAnimationFrame(O),O=0},m=()=>{for(let d=0;d<4;d++)x[d]=b[d],T[d]=0;$=q,B=_,j=0,ut()};new IntersectionObserver(d=>{Q=d.some(t=>t.isIntersecting),Q?(it(),n?m():ot()):s()},{rootMargin:"60px"}).observe(e),document.addEventListener("visibilitychange",()=>{document.hidden?s():n||ot()});let nt=new ResizeObserver(()=>{it(),(n||!O)&&ut()});nt.observe(e),nt.observe(a),e.addEventListener("webglcontextlost",d=>{d.preventDefault(),v=!0,s(),p.onLost&&p.onLost()});let ft=()=>{if(!L()){p.onLost&&p.onLost();return}it(),n?m():(ut(),ot())},dt=r.getExtension("KHR_parallel_shader_compile");if(dt){let d=()=>{r.getProgramParameter(y,dt.COMPLETION_STATUS_KHR)?ft():setTimeout(d,30)};d()}else setTimeout(ft,0);return{gold(d,t=0){let o=0;d.forEach((i,c)=>{let h=i?1:0;h!==b[c]&&(b[c]=h,l[c]=t*o++)}),_=.004+.018*(d.filter(Boolean).length/4),n&&m()},energy(d){for(let t=0;t<4;t++)U[t]=d[t]},ring:ht,flash(d){I=Math.max(I,d),n&&(I=0)},light(d){q=d,n&&m()},aim(d){D=Math.max(-.22,Math.min(.22,d))},playing(d){at=d,d||(U.fill(0),z=3),n||ot()},ok:()=>C&&!v}}var At=()=>{};function Wt(e){let a=[0,1,2,3].map(p=>{let n=document.createElement("i");return n.style.setProperty("--i",p),e.appendChild(n),n});return{gold(p,n=0){p.forEach((r,R)=>{a[R].style.transitionDelay=(n*R).toFixed(2)+"s",a[R].classList.toggle("is-raw",!r)})},light(p){e.style.opacity=p<1?(.25+.75*p).toFixed(2):""},energy:At,ring:At,flash:At,aim:At,playing:At,ok:()=>!0}}var ct=(e,a)=>a.querySelector(e),Nt=(e,a)=>Array.from(a.querySelectorAll(e)),vt=[1,1,1,1],Tt=[0,0,0,0];function $t(e,a,p){let n=JSON.parse(ct("[data-open]",e).textContent),r=Object.assign({parts:!0},n.track),R=ct("canvas",e),F=ct("[data-mark]",e),y=Nt("[data-part]",e),S=ct("[data-play]",e),f=ct("[data-info]",e),g=ct("b",f),C=ct("span",f),v=Nt("[data-v]",e),L=ct(".stage__deck",e),x=ct("[data-live-words]",e),b=ct("[data-word]",x),E=ct("[data-note]",x),l=null,T=!0,U=0,Z=!1,tt=0,$="",q=()=>a.track===r,j=()=>q()&&a.playing,D=(u,w,z,G)=>{clearTimeout(U),b.innerHTML="",u.forEach((P,W)=>{let Y=document.createElement("span");Y.textContent=P,(z===!0||z===W)&&(Y.className="is-gold"),b.appendChild(Y),W<u.length-1&&b.appendChild(document.createTextNode(" "))}),E.textContent=w||"",x.hidden=!1,x.classList.toggle("is-first",!e.classList.contains("is-telling")),e.classList.add("is-telling"),x.classList.remove("is-in"),x.offsetWidth,x.classList.add("is-in"),G&&(U=setTimeout(B,G))},B=()=>{clearTimeout(U),e.classList.remove("is-telling"),U=setTimeout(()=>{x.hidden=!0},420)},_=(u,w)=>{y.forEach((P,W)=>P.setAttribute("aria-pressed",u[W]?"true":"false"));let z=u.reduce((P,W)=>P+W,0),G=z===0?"before":z===4?"after":"";v.forEach(P=>P.setAttribute("aria-pressed",P.dataset.v===G?"true":"false")),e.dataset.version=G||"mix",l&&l.gold(u,w||0)},I=u=>{Z=!0,L.style.minHeight=L.offsetHeight+"px",u.guided&&(_(Tt,.07),l&&l.light(.62),D([n.raw[0]],n.raw[1])),a.play(r,u)},at=()=>I({guided:!0,at:0,mask:Tt});S.addEventListener("click",()=>{if(j()){a.pause();return}if(q()&&a.position()>.05){a.play(r);return}if(at(),window.innerWidth<900){let u=F.getBoundingClientRect();(u.top<40||u.bottom>window.innerHeight-40)&&e.scrollIntoView({block:"start",behavior:p?"auto":"smooth"})}}),y.forEach((u,w)=>u.addEventListener("click",()=>{if(!j()){q()&&a.position()>.05?a.play(r):at();return}let z=a.mask.slice();z[w]=z[w]?0:1,a.setMask(z),l&&z[w]&&l.ring(w,.11),D([n.steps[w][0]],n.steps[w][1],!!z[w],5200)})),v.forEach(u=>u.addEventListener("click",()=>{let w=u.dataset.v==="after",z=w?vt:Tt;j()?a.setMask(z):(l&&l.light(1),I({guided:!1,mask:z,at:q()?void 0:0}),_(z,.05)),w?(D([n.done[0],n.done[1]],n.done[2],1,5200),l&&(l.flash(.7),l.ring(0,.16))):D([n.raw[0]],n.raw[1],!1,5200)})),a.on("mask",({mask:u,step:w,guided:z})=>{if(!q()||(_(u,z?0:.05),l&&l.light(1),!z||!w))return;let G=u.reduce((P,W)=>P+W,0);if(w.drop)D([n.done[0],n.done[1]],n.done[2],1,6500),l&&(l.flash(1),l.ring(0,.2),l.ring(1,.12));else if(G){let P=G-1;D([n.steps[P][0]],n.steps[P][1],!0),l&&l.ring(P,.13)}}),a.on("hush",()=>{q()&&l&&(l.light(.12),l.energy(Tt))}),a.on("track",({track:u})=>{u!==r&&(B(),_(vt,.04),l&&(l.light(1),l.playing(!1)))}),a.on("load",u=>{clearTimeout(tt),q()&&(u?tt=setTimeout(()=>e.classList.add("is-loading"),350):e.classList.remove("is-loading"))}),a.on("error",()=>{q()&&(B(),_(vt,0),g.textContent=n.error)}),a.on("play",u=>{let w=u&&q();e.classList.toggle("is-playing",w),S.setAttribute("aria-label",w?n.pause:n.playLabel),g.textContent=w?r.title:Z?n.again:n.play,w||(C.textContent=n.note,$=""),l&&l.playing(w||u&&T),!u&&q()&&(B(),l&&l.light(1))}),a.on("end",u=>{u===r&&_(vt,.05)}),a.on("level",u=>{if(q()){let w=gt(u.position)+" / "+gt(u.duration);$!==w&&($=w,C.innerHTML=Ft(w)),e.style.setProperty("--p",(u.position/u.duration).toFixed(4))}l&&T&&!p&&l.energy(u.bands)}),a.on("hit",u=>{l&&T&&!p&&!(q()&&a.guided&&u.i>1)&&l.ring(u.i,(u.i===0?.085:.035)*u.v*(a.mask[u.i]?1:.55))}),window.addEventListener("resize",()=>{L.style.minHeight=""},{passive:!0}),e.addEventListener("pointermove",u=>{!l||u.pointerType==="touch"||l.aim((u.clientX/window.innerWidth-.5)*.42)},{passive:!0}),new IntersectionObserver(u=>{T=u.some(w=>w.isIntersecting)},{rootMargin:"0px 0px -18% 0px"}).observe(F);let H=()=>{e.classList.remove("is-live"),l=Wt(ct(".stage__poster",e)),l.gold(a.track===r?a.mask:vt)},Q=()=>{l=Ot(R,F,{reduced:p,intro:!1,onFirst:()=>e.classList.add("is-live"),onLost:H}),l?l.gold(a.track===r?a.mask:vt):H()},O=window.requestIdleCallback||(u=>setTimeout(u,200));return document.readyState==="complete"?O(Q,{timeout:1200}):window.addEventListener("load",()=>O(Q,{timeout:1200})),_(vt),{el:e,track:r,get visible(){return T}}}var Ht=(e,a)=>a.querySelector(e),ae=(e,a)=>Array.from(a.querySelectorAll(e));function Kt(e,a,p){let n=Ht("[data-play]",e),r=Ht("[data-close]",e),R=Ht("[data-name]",e),F=ae("[data-v]",e),y=!1,S=!1,f=()=>{let v=!y&&!!a.track&&(a.playing||S&&a.position()>.05)&&!p.some(L=>L&&L.visible);v!==S&&(S=v,e.classList.toggle("is-up",v),e.inert=!v)};n.addEventListener("click",()=>{a.playing?a.pause():a.play(a.track)}),r.addEventListener("click",()=>{a.pause(),y=!0,f()}),F.forEach(v=>v.addEventListener("click",()=>{a.setMask(v.dataset.v==="after"?[1,1,1,1]:[0,0,0,0]),a.playing||a.play(a.track)}));let g=()=>{let v=a.version;F.forEach(L=>L.setAttribute("aria-pressed",L.dataset.v===v?"true":"false"))};a.on("track",({track:v})=>{R.textContent=v.title,y=!1,g()}),a.on("mask",g),a.on("play",v=>{e.classList.toggle("is-playing",v),n.setAttribute("aria-label",v?e.dataset.pause:e.dataset.playLabel),v&&(y=!1),g(),f()}),e.inert=!0;let C=0;a.on("level",()=>{C++%12===0&&f()}),window.addEventListener("scroll",()=>{a.track&&requestAnimationFrame(f)},{passive:!0})}function Xt(e,a,p){let n=document.documentElement,r=document.querySelector(".site-header .brand__mark"),R=r?Array.from(r.querySelectorAll("rect")):[],F=a?[]:Array.from(document.querySelectorAll("[data-needle]")),y=document.querySelector("[data-play-any]"),S=!1,f=F.length?F[0].closest("section"):null;f&&new IntersectionObserver(b=>{S=b[b.length-1].isIntersecting},{rootMargin:"60px"}).observe(f);let g={vu:-46,gr:23.5,opto:23.5},C={vu:.24,gr:.42,opto:.14},v={vu:.1,gr:.13,opto:.035},L=F.map(()=>0);e.on("play",b=>{a||n.classList.toggle("is-sounding",b),b||(R.forEach(E=>{E.style.transform=""}),F.forEach((E,l)=>{E.style.transform="",L[l]=0})),y&&(y.lastElementChild.textContent=b?y.dataset.stop:y.dataset.start)});let x=({mask:b})=>R.forEach((E,l)=>{E.style.fill=b[l]?"var(--gold)":""});e.on("mask",x),e.on("track",x),y&&e.supported&&(y.hidden=!1,y.dataset.start=y.lastElementChild.textContent,y.addEventListener("click",()=>{e.playing?e.pause():e.track?e.play(e.track,{mask:e.mask}):p()})),!a&&e.on("level",b=>{R.forEach((E,l)=>{E.style.transform=`scaleY(${(.62+.46*b.bands[l]).toFixed(3)})`}),S&&F.forEach((E,l)=>{let T=E.dataset.needle,U=T==="vu"?Math.min(1,b.vu*1.02):T==="gr"?Math.max(b.bands[1],b.bands[0]*.8)*b.vu:b.vu*b.vu*.85;L[l]+=(U-L[l])*(U>L[l]?C[T]:v[T]),E.style.transform=`rotate(${(T==="vu"?g.vu+84*L[l]:g[T]-44*L[l]).toFixed(2)}deg)`})})}var Gt=window.matchMedia("(prefers-reduced-motion: reduce)").matches,Lt=Vt(),Mt=e=>document.querySelector(e),qt=Mt("[data-hero]")?$t(Mt("[data-hero]"),Lt,Gt):null,Et=Mt("[data-ab]")?Bt(Mt("[data-ab]"),Lt,Gt):null;Mt("[data-mini]")&&Kt(Mt("[data-mini]"),Lt,[qt,Et]);Xt(Lt,Gt,()=>{Et?(Et.setVersion("after"),Et.start()):qt&&qt.start()});location.hash==="#debug"&&(window.__ap={engine:Lt,open:qt,player:Et});})();
