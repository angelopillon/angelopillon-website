precision highp float;
uniform vec2 R;          // canvas size in pixels
uniform vec4 V;          // view: centre x, centre y (world), world height shown, camera height
uniform float T;         // seconds
uniform vec4 H;          // half heights of the four bars, in world units
uniform vec4 G;          // how much of each bar is gold, 0 to 1 (rises from the liquid)
uniform vec4 E;          // energy of the part each bar stands for
uniform vec3 L;          // light: brightness, azimuth shift, glow behind
uniform vec4 W[6];       // rings on the liquid: x, age, strength, -
const float r = .35;
const float D = 15.;
#define X(i) (float(i)*1.2-1.8)

float box(float x, float a, float b, float s){ return smoothstep(a-s,a+s,x)*(1.-smoothstep(b-s,b+s,x)); }
// a soft box light far away, standing upright at an azimuth; u across, v up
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
  // big front light, dim, a little to the left: fills the body of the metal
  c += vec3(1.,.92,.78)*.62*lobe(h,-.34+k*.6,5.5);
  // key: a tall strip with its own spill
  c += vec3(1.,.96,.89)*(4.6*soft(d,az(-.86+k),.105,-.6,4.2,.06)+.75*lobe(h,-.86+k,60.));
  // the other side: thinner, colder in level
  c += vec3(1.,.94,.84)*(2.1*soft(d,az(.98+k*.6),.05,-.6,3.6,.05)+.40*lobe(h,.98+k*.6,46.));
  // from behind, both edges
  c += vec3(1.,.88,.70)*1.9*lobe(h,2.35,16.);
  c += vec3(1.,.90,.76)*1.5*lobe(h,-2.45,18.);
  // ceiling
  c += vec3(1.,.94,.85)*.9*smoothstep(.55,.98,d.y);
  c += vec3(.030,.026,.021);
  return c*L.x*mix(.75,1.1,up);
}
// nearest bar on a ray: returns bar index (or -1) and writes hit distance, edge coverage
float hit(vec3 o, vec3 d, float w, out float tb, out float cov){
  float best = -1.; tb = 1e5; cov = 0.;
  float a = d.x*d.x + d.z*d.z;
  for (int i=0;i<4;i++){
    float hx = i==0?H.x:i==1?H.y:i==2?H.z:H.w;
    float ox = o.x-X(i), oz = o.z, top = hx-r;
    float b = ox*d.x+oz*d.z;
    float c0 = ox*ox+oz*oz;
    // closest approach to the axis, for the edge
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
// second bounce: a bar seen in another bar
vec3 far(vec3 o, vec3 d, float w){
  float t, cv; float i = hit(o,d,w,t,cv);
  vec3 e = env(d);
  if (d.y < -.001){ float tp = -o.y/d.y; if (tp < t){ // the liquid seen in a bar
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
  // contact shading near the liquid and warm light bounced from it
  c *= mix(.55,1.,smoothstep(0.,.32,p.y));
  float e = i<.5?E.x:i<1.5?E.y:i<2.5?E.z:E.w;
  c += g*AU*(.02+.16*e)*pow(clamp(dot(n,-d),0.,1.),2.);
  c += vec3(1.,.72,.34)*2.6*seam(p,i);
  return c;
}
vec4 ripple(vec2 p){
  // xyz: normal of the surface, w: how much the rings slope towards the light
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
  // a faint warm glow at the horizon behind the bars
  float x = d.x*D + V.x, y = d.y*D;
  float g = exp(-(x*x)/8.-(y*y)/1.5)*L.z;
  return vec3(1.,.66,.30)*g;
}
float hash(vec2 p){ vec3 q = fract(vec3(p.xyx)*.1031); q += dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
void main(){
  vec2 uv = (gl_FragCoord.xy-.5*R)/R.y;
  float px = V.z/R.y;
  vec3 o = vec3(V.x, V.w, D);
  // shifted lens: the camera looks straight ahead, so the bars stay upright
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
    // the far liquid fades into the dark
    float ff = exp(-max(0.,-p.z)*.10);
    bg = mix(back(d), e*f, ff);
    // the rings catch the light of the bars
    float gm = dot(G,vec4(.4,.3,.2,.1));
    bg += mix(vec3(.55),vec3(1.,.72,.34),gm)*rn.w*(.35+1.5*gm)*L.x*exp(-abs(p.x)*.22);
  } else bg = back(d);
  // the scene dissolves into the black of the page before its edges
  vec2 ed = min(gl_FragCoord.xy, R-gl_FragCoord.xy)/R.y;
  bg *= smoothstep(0.,.20,ed.x)*smoothstep(0.,.10,ed.y);
  c = bg;
  if (i > -.5 && t < tp+.02) c = mix(bg, bar(o,d,t,i,0.), cv);
  // film curve and a little grain so the darks never band
  c = c*(1.+c*.12)/(1.+c*.62);
  c = pow(max(c,0.),vec3(1./2.2));
  c += (hash(gl_FragCoord.xy+fract(T)*61.)-.5)/255.*1.6;
  gl_FragColor = vec4(c,1.);
}
