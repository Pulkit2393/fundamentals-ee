#!/usr/bin/env python3
"""Build QR codes, DIKSHA-style portal, 14 HTML5 sims, 13 quizzes, audio scripts.

QR payloads encode the companion portal base URL plus /?qr=<SHORTCODE> (see
offline companion; replace the host when publishing and regenerate.
All sim/quizzes/audio text is originally authored here. No external assets:
every HTML file is standalone (inline CSS/JS, canvas only).
Outputs: 06_BOOK_ASSETS/qrcodes/*, 08_FINAL_BOOK_BUILD/QR_CONTENT_MANIFEST.json,
         07_DIGITAL_COMPANION_PORTAL/{index.html,sims/,quizzes/,audio_scripts/}
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
sys.path.insert(0, str(BASE / "08_FINAL_BOOK_BUILD" / ".pylibs"))
PORTAL = BASE / "07_DIGITAL_COMPANION_PORTAL"
QRDIR = BASE / "06_BOOK_ASSETS" / "qrcodes"
HOST = "https://pulkit2393.github.io/fundamentals-ee"

QR_CODES = [
    ("BEE00-TOOLKIT", "Ch0 Toolkit quiz", "quizzes/quiz_ch00.html"),
    ("BEE00-COMPLEX", "Complex-number adder sim", "sims/sim_complex_adder.html"),
    ("BEE01-DCCIRCUIT", "Ch1 quiz", "quizzes/quiz_ch01.html"),
    ("BEE01-MESH", "Two-mesh solver sim", "sims/sim_mesh_solver.html"),
    ("BEE02-THEOREM", "Ch2 quiz", "quizzes/quiz_ch02.html"),
    ("BEE02-THEVENIN", "Thevenin explorer sim", "sims/sim_thevenin.html"),
    ("BEE03-TRANSIENT", "Ch3 quiz", "quizzes/quiz_ch03.html"),
    ("BEE03-RC", "RC/RL transient sim", "sims/sim_rc_transient.html"),
    ("BEE04-PHASOR", "Phasor adder sim", "sims/sim_phasor_adder.html"),
    ("BEE04-ACQUIZ", "Ch4 quiz", "quizzes/quiz_ch04.html"),
    ("BEE05-RESONANCE", "Resonance sweep sim", "sims/sim_resonance.html"),
    ("BEE05-PFCORRECT", "Power-factor correction sim", "sims/sim_pf_correction.html"),
    ("BEE05-POWERQUIZ", "Ch5 quiz", "quizzes/quiz_ch05.html"),
    ("BEE06-THREEPHASE", "Three-phase waves sim", "sims/sim_threephase.html"),
    ("BEE06-QUIZ", "Ch6 quiz", "quizzes/quiz_ch06.html"),
    ("BEE07-BHCURVE", "B-H saturation sim", "sims/sim_bh_saturation.html"),
    ("BEE07-QUIZ", "Ch7 quiz", "quizzes/quiz_ch07.html"),
    ("BEE08-TRANSFORMER", "Transformer ratio sim", "sims/sim_transformer.html"),
    ("BEE08-QUIZ", "Ch8 quiz", "quizzes/quiz_ch08.html"),
    ("BEE09-DCMOTOR", "DC motor torque sim", "sims/sim_dc_motor.html"),
    ("BEE09-QUIZ", "Ch9 quiz", "quizzes/quiz_ch09.html"),
    ("BEE10-SLIP", "Induction slip sim", "sims/sim_induction_slip.html"),
    ("BEE10-QUIZ", "Ch10 quiz", "quizzes/quiz_ch10.html"),
    ("BEE11-SYNC", "Ch11 quiz", "quizzes/quiz_ch11.html"),
    ("BEE12-TWOWATT", "Two-wattmeter sim", "sims/sim_two_wattmeter.html"),
    ("BEE12-QUIZ", "Ch12 quiz", "quizzes/quiz_ch12.html"),
    ("BEE0A-DIODE", "Diode and op-amp bridge sim", "sims/sim_diode_opamp.html"),
]


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def build_qrcodes() -> list[dict]:
    import qrcode
    import segno
    QRDIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for shortcode, title, target in QR_CODES:
        url = f"{HOST}/?qr={shortcode}"
        qr_png = QRDIR / f"{shortcode}.png"
        img = qrcode.make(url, error_correction=qrcode.constants.ERROR_CORRECT_Q,
                          border=4, box_size=12)
        img.save(qr_png)
        segno.make(url, error="q").save(str(QRDIR / f"{shortcode}.svg"), border=4)
        manifest.append({
            "shortcode": shortcode, "title": title, "url": url,
            "target_file": f"07_DIGITAL_COMPANION_PORTAL/{target}",
            "qr_png": f"06_BOOK_ASSETS/qrcodes/{shortcode}.png",
            "qr_svg": f"06_BOOK_ASSETS/qrcodes/{shortcode}.svg",
        })
        print("QR", shortcode, flush=True)
    out = BASE / "08_FINAL_BOOK_BUILD" / "QR_CONTENT_MANIFEST.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"generated_at": now(), "host": HOST, "codes": manifest}, indent=1, ensure_ascii=False), encoding="utf-8")
    return manifest


CSS = """
@font-face{font-family:'Inter';src:url('__FP__/Inter-Regular.woff2') format('woff2');font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:'Inter';src:url('__FP__/Inter-Bold.woff2') format('woff2');font-weight:700;font-style:normal;font-display:swap}
@font-face{font-family:'Inter';src:url('__FP__/Inter-Italic.woff2') format('woff2');font-weight:400;font-style:italic;font-display:swap}
@font-face{font-family:'Source Serif 4';src:url('__FP__/SourceSerif4-Regular.woff2') format('woff2');font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:'Source Serif 4';src:url('__FP__/SourceSerif4-Bold.woff2') format('woff2');font-weight:700;font-style:normal;font-display:swap}
@font-face{font-family:'Source Serif 4';src:url('__FP__/SourceSerif4-Italic.woff2') format('woff2');font-weight:400;font-style:italic;font-display:swap}
@font-face{font-family:'JetBrains Mono';src:url('__FP__/JetBrainsMono-Regular.woff2') format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'JetBrains Mono';src:url('__FP__/JetBrainsMono-Bold.woff2') format('woff2');font-weight:700;font-display:swap}
@font-face{font-family:'STIX Two Math';src:url('__FP__/STIXTwoMath-Regular.woff2') format('woff2');font-weight:400;font-display:swap}
body{font-family:'Source Serif 4',Georgia,serif;margin:2rem auto;max-width:920px;padding:0 1rem;line-height:1.5;color:#143}
h1{font-family:'Inter',sans-serif;letter-spacing:-0.02em;color:#0b5394}
h2{font-family:'Inter',sans-serif;letter-spacing:-0.02em;color:#0b5394;margin-top:2rem}
h3{font-family:'Inter',sans-serif}
table{font-variant-numeric:tabular-nums lining-nums}
code{font-family:'JetBrains Mono',monospace}
.card{border:1px solid #bcd;border-radius:10px;padding:1rem;margin:.6rem 0;background:#f7fbff}
input[type=range]{width:220px} canvas{border:1px solid #9ab;background:#fff;max-width:100%}
button{background:#0b5394;color:#fff;border:0;border-radius:6px;padding:.45rem .9rem;cursor:pointer}
.opt{display:block;margin:.35rem 0;padding:.4rem;border:1px solid #cdd;border-radius:6px;cursor:pointer}
.opt:hover{background:#eef6ff} .ok{background:#e2f4e2!important} .bad{background:#fbe4e4!important}
.readout{font-family:'JetBrains Mono',monospace;font-weight:600;background:#fff7e6;border:1px solid #e6cf9a;border-radius:8px;padding:.6rem}
a{color:#0b5394} .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:.7rem}
"""


def page(title: str, body: str, js: str) -> str:
    return (f"<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            f"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            f"<title>{title}</title><style>{CSS.replace('__FP__', '../assets/fonts')}</style></head><body>"
            f"<h1>{title}</h1>{body}"
            f"<p><a href=\"../index.html\">Back to portal</a> · BEE 2027 companion (offline)</p>"
            f"<script>{js}</script></body></html>")


def num(id_, label, val, mn, mx, step=1):
    return (f"<label>{label} <input type=\"number\" id=\"{id_}\" value=\"{val}\" min=\"{mn}\" max=\"{mx}\" step=\"{step}\"></label> ")


def slider(id_, label, val, mn, mx, step=1):
    return (f"<div><label>{label} <span id=\"{id_}v\">{val}</span></label><br>"
            f"<input type=\"range\" id=\"{id_}\" min=\"{mn}\" max=\"{mx}\" step=\"{step}\" value=\"{val}\"></div>")


SIMS: dict[str, str] = {}


def sim_complex_adder() -> str:
    body = (num("a1", "z1 real", 1.93, -10, 10, 0.01) + num("b1", "z1 imag", 2.30, -10, 10, 0.01)
            + num("a2", "z2 real", 3.46, -10, 10, 0.01) + num("b2", "z2 imag", -2.0, -10, 10, 0.01)
            + '<br><button onclick="draw()">Add</button><canvas id="cv" width="640" height="360"></canvas>'
            + '<div class="readout" id="out"></div>')
    js = """
function draw(){const a1=+el('a1').value,b1=+el('b1').value,a2=+el('a2').value,b2=+el('b2').value;
const s=[a1+a2,b1+b2];const cv=el('cv'),x=cv.getContext('2d');x.clearRect(0,0,640,360);
const ox=120,oy=180,sc=32;x.strokeStyle='#999';x.beginPath();x.moveTo(ox,10);x.lineTo(ox,350);x.moveTo(10,oy);x.lineTo(630,oy);x.stroke();
vec(x,ox,oy,a1*sc,b1*sc,'blue','z1');vec(x,ox,oy,a2*sc,b2*sc,'orange','z2');vec(x,ox,oy,s[0]*sc,s[1]*sc,'green','sum');
const mag=Math.hypot(s[0],s[1]),ang=Math.atan2(s[1],s[0])*180/Math.PI;
el('out').textContent=`sum = ${s[0].toFixed(4)} + j${s[1].toFixed(4)} = ${mag.toFixed(4)} angle ${ang.toFixed(2)} deg`;}
function el(i){return document.getElementById(i)}
function vec(x,ox,oy,dx,dy,c,lab){x.strokeStyle=c;x.lineWidth=2;x.beginPath();x.moveTo(ox,oy);x.lineTo(ox+dx,oy-dy);x.stroke();
x.fillStyle=c;x.fillText(lab,ox+dx+6,oy-dy-6);}
draw();"""
    return page("Complex-number adder (Ch0)", body, js)


def sim_mesh_solver() -> str:
    body = (num("v1", "V1 (left)", 12, -50, 50) + num("r1", "R1 left (ohm)", 3, 0.1, 100, 0.1)
            + num("r2", "R2 shared (ohm)", 2, 0.1, 100, 0.1) + num("r3", "R3 right (ohm)", 6, 0.1, 100, 0.1)
            + num("v2", "V2 right (opposing)", 4, -50, 50)
            + '<br><button onclick="solve()">Solve meshes</button><div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function solve(){const V1=+el('v1').value,R1=+el('r1').value,R2=+el('r2').value,R3=+el('r3').value,V2=+el('v2').value;
const A=R1+R2,B=-R2,C=-R2,D=R2+R3,E=V1,F=-V2,det=A*D-B*C;
const i1=(E*D-B*F)/det,i2=(A*F-E*C)/det;
el('out').textContent=`i1 = ${i1.toFixed(4)} A, i2 = ${i2.toFixed(4)} A, shared-resistor current = ${(i1-i2).toFixed(4)} A`;}
solve();"""
    return page("Two-mesh solver (Ch1)", body, js)


def sim_thevenin() -> str:
    body = (num("vs1", "Source1 V", 12, 0, 100) + num("rs1", "R source1 ohm", 2, 0.1, 100, 0.1)
            + num("vs2", "Source2 V", 6, 0, 100) + num("rs2", "R source2 ohm", 1, 0.1, 100, 0.1)
            + slider("rl", "Load RL (ohm)", 4, 0.2, 50, 0.2)
            + '<div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function upd(){const v1=+el('vs1').value,r1=+el('rs1').value,v2=+el('vs2').value,r2=+el('rs2').value,rl=+el('rl').value;
el('rlv').textContent=rl;
const gm=1/r1+1/r2,vth=(v1/r1+v2/r2)/gm,rth=1/gm,il=vth/(rth+rl),va=il*rl;
el('out').textContent=`Vth = ${vth.toFixed(4)} V, Rth = ${rth.toFixed(4)} ohm, I_load = ${il.toFixed(4)} A, V_load = ${va.toFixed(4)} V`;}
['vs1','rs1','vs2','rs2','rl'].forEach(i=>el(i).addEventListener('input',upd));upd();"""
    return page("Thevenin explorer (Ch2)", body, js)


def sim_rc_transient() -> str:
    body = (slider("R", "R (ohm)", 2000, 100, 10000, 100) + slider("C", "C (uF)", 100, 1, 500, 1)
            + slider("Vs", "Vs (V)", 10, 1, 50, 1)
            + '<canvas id="cv" width="640" height="320"></canvas><div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function draw(){const R=+el('R').value,C=+el('C').value*1e-6,Vs=+el('Vs').value;
['R','C','Vs'].forEach(i=>el(i+'v').textContent=el(i).value);
const tau=R*C,cv=el('cv'),x=cv.getContext('2d');x.clearRect(0,0,640,320);
x.strokeStyle='#bbb';x.beginPath();x.moveTo(50,290);x.lineTo(630,290);x.moveTo(50,20);x.lineTo(50,290);x.stroke();
x.strokeStyle='blue';x.lineWidth=2;x.beginPath();
for(let px=0;px<=580;px+=3){const t=px/580*5*tau,v=Vs*(1-Math.exp(-t/tau));
const py=290-(v/(Vs*1.15))*270;px===0?x.moveTo(50,py):x.lineTo(50+px,py);}
x.stroke();
const vt=Vs*(1-Math.exp(-1));x.fillStyle='red';x.beginPath();
x.arc(50+580/5,290-(vt/(Vs*1.15))*270,4,0,7);x.fill();
el('out').textContent=`tau = ${tau.toFixed(4)} s, v_C(tau) = ${vt.toFixed(4)} V (${(100*(1-Math.exp(-1))).toFixed(2)}% of Vs), i_C(0) = ${(Vs/R*1000).toFixed(3)} mA`;}
['R','C','Vs'].forEach(i=>el(i).addEventListener('input',draw));draw();"""
    return page("RC / RL transient explorer (Ch3)", body, js)


def sim_phasor_adder() -> str:
    body = (num("m1", "Z1 mag", 3, 0, 20, 0.1) + num("a1", "Z1 deg", 50, -180, 180)
            + num("m2", "Z2 mag", 4, 0, 20, 0.1) + num("a2", "Z2 deg", -30, -180, 180)
            + '<br><button onclick="draw()">Add phasors</button><canvas id="cv" width="640" height="360"></canvas>'
            + '<div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function draw(){const m1=+el('m1').value,a1=+el('a1').value*Math.PI/180,m2=+el('m2').value,a2=+el('a2').value*Math.PI/180;
const z1=[m1*Math.cos(a1),m1*Math.sin(a1)],z2=[m2*Math.cos(a2),m2*Math.sin(a2)],s=[z1[0]+z2[0],z1[1]+z2[1]];
const cv=el('cv'),x=cv.getContext('2d');x.clearRect(0,0,640,360);const ox=160,oy=180,sc=26;
x.strokeStyle='#999';x.beginPath();x.moveTo(ox,10);x.lineTo(ox,350);x.moveTo(10,oy);x.lineTo(630,oy);x.stroke();
vec(x,ox,oy,z1[0]*sc,z1[1]*sc,'blue','Z1');vec(x,ox,oy,z2[0]*sc,z2[1]*sc,'orange','Z2');vec(x,ox,oy,s[0]*sc,s[1]*sc,'green','sum');
const mag=Math.hypot(s[0],s[1]),ang=Math.atan2(s[1],s[0])*180/Math.PI;
el('out').textContent=`sum = ${s[0].toFixed(4)} + j${s[1].toFixed(4)} = ${mag.toFixed(4)} angle ${ang.toFixed(2)} deg`;}
function vec(x,ox,oy,dx,dy,c,lab){x.strokeStyle=c;x.lineWidth=2;x.beginPath();x.moveTo(ox,oy);x.lineTo(ox+dx,oy-dy);x.stroke();x.fillStyle=c;x.fillText(lab,ox+dx+6,oy-dy-6);}
draw();"""
    return page("Phasor adder (Ch4)", body, js)


def sim_resonance() -> str:
    body = (slider("R", "R (ohm)", 20, 1, 100, 1) + slider("L", "L (mH)", 100, 10, 500, 5)
            + slider("C", "C (uF)", 10, 1, 100, 1) + slider("V", "Source V rms", 10, 1, 100, 1)
            + '<canvas id="cv" width="640" height="320"></canvas><div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function draw(){const R=+el('R').value,L=+el('L').value*1e-3,C=+el('C').value*1e-6,V=+el('V').value;
['R','L','C','V'].forEach(i=>el(i+'v').textContent=el(i).value);
const w0=1/Math.sqrt(L*C),f0=w0/(2*Math.PI),Q=w0*L/R,bw=f0/Q;
const imax=V/R,cv=el('cv'),x=cv.getContext('2d');x.clearRect(0,0,640,320);
x.strokeStyle='#bbb';x.beginPath();x.moveTo(50,290);x.lineTo(630,290);x.moveTo(50,20);x.lineTo(50,290);x.stroke();
x.strokeStyle='blue';x.lineWidth=2;x.beginPath();
const flo=f0*0.4,fhi=f0*1.8;
for(let px=0;px<=580;px+=3){const fr=flo+px/580*(fhi-flo),w=2*Math.PI*fr;
const Z=Math.hypot(R,w*L-1/(w*C)),cur=V/Z,py=290-(cur/(imax*1.15))*270;
px===0?x.moveTo(50,py):x.lineTo(50+px,py);}
x.stroke();
el('out').textContent=`f0 = ${f0.toFixed(2)} Hz, Q = ${Q.toFixed(3)}, BW = ${bw.toFixed(2)} Hz, I_max = ${imax.toFixed(4)} A, V_L(res) = ${(Q*V).toFixed(2)} V`;}
['R','L','C','V'].forEach(i=>el(i).addEventListener('input',draw));draw();"""
    return page("Series resonance sweep (Ch5)", body, js)


def sim_pf_correction() -> str:
    body = (num("P", "Load P (W)", 5000, 100, 50000, 100) + num("pf", "Initial pf lagging", 0.8, 0.3, 0.99, 0.01)
            + num("V", "Supply (V)", 230, 50, 1000) + num("fr", "Frequency (Hz)", 50, 40, 400)
            + '<br><button onclick="calc()">Size capacitor</button><div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function calc(){const P=+el('P').value,pf=+el('pf').value,V=+el('V').value,f=+el('fr').value;
const phi=Math.acos(pf),Qc=P*Math.tan(phi),C=Qc/(2*Math.PI*f*V*V)*1e6;
const I0=P/(V*pf),I1=P/V;
el('out').textContent=`Q_C = ${Qc.toFixed(2)} var, C = ${C.toFixed(3)} uF, I_before = ${I0.toFixed(4)} A, I_after(unity) = ${I1.toFixed(4)} A`;}
calc();"""
    return page("Power-factor correction sizer (Ch5)", body, js)


def sim_threephase() -> str:
    body = (num("vph", "Phase voltage (V rms)", 230, 1, 1000)
            + '<br><button onclick="draw()">Draw waves</button><canvas id="cv" width="640" height="320"></canvas>'
            + '<div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function draw(){const V=+el('vph').value,cv=el('cv'),x=cv.getContext('2d');x.clearRect(0,0,640,320);
x.strokeStyle='#bbb';x.beginPath();x.moveTo(40,160);x.lineTo(630,160);x.stroke();
const cols=['red','green','blue'],labs=['R','Y','B'],ph=[0,-120,120];
for(let k=0;k<3;k++){x.strokeStyle=cols[k];x.lineWidth=2;x.beginPath();
for(let px=0;px<=590;px+=3){const a=px/590*360+ph[k],py=160-Math.sin(a*Math.PI/180)*(V*0.35);
px===0?x.moveTo(40,py):x.lineTo(40+px,py);}x.stroke();x.fillStyle=cols[k];x.fillText(labs[k],45+k*18,30);}
el('out').textContent=`Star: V_L = ${(Math.sqrt(3)*V).toFixed(4)} V (I_L = I_ph). Delta: V_ph = V_L, I_L = sqrt(3) x I_ph.`;}
draw();"""
    return page("Three-phase waves (Ch6)", body, js)


def sim_bh_saturation() -> str:
    body = (slider("H", "H (A/m)", 1000, 0, 6000, 50)
            + '<canvas id="cv" width="640" height="320"></canvas><div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function draw(){const H=+el('H').value,cv=el('cv'),x=cv.getContext('2d');x.clearRect(0,0,640,320);
x.strokeStyle='#bbb';x.beginPath();x.moveTo(50,290);x.lineTo(630,290);x.moveTo(50,20);x.lineTo(50,290);x.stroke();
x.strokeStyle='blue';x.lineWidth=2;x.beginPath();
for(let px=0;px<=580;px+=4){const hh=px/580*6000,B=1.8*Math.tanh(hh/900);
const py=290-(B/2.0)*270;px===0?x.moveTo(50,py):x.lineTo(50+px,py);}
x.stroke();
const B=1.8*Math.tanh(H/900),px=50+H/6000*580,py=290-(B/2.0)*270;
x.fillStyle='red';x.beginPath();x.arc(px,py,5,0,7);x.fill();
el('out').textContent=`H = ${H} A/m -> B = ${B.toFixed(4)} T (schematic tanh model, saturation ~1.8 T)`;}
el('H').addEventListener('input',draw);draw();"""
    return page("B-H saturation explorer (Ch7)", body, js)


def sim_transformer() -> str:
    body = (num("v1", "V1 (V)", 2300, 1, 50000) + num("n1", "N1 turns", 500, 1, 10000)
            + num("n2", "N2 turns", 50, 1, 10000) + num("i2", "Load I2 (A)", 10, 0, 1000, 0.1)
            + num("pcore", "Core loss (W)", 80, 0, 5000) + num("pf", "Load pf", 0.8, 0.1, 1, 0.01)
            + '<br><button onclick="calc()">Compute</button><div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function calc(){const V1=+el('v1').value,N1=+el('n1').value,N2=+el('n2').value,I2=+el('i2').value,Pc=+el('pcore').value,pf=+el('pf').value;
const V2=V1*N2/N1,I1=I2*N2/N1,Pout=V2*I2*pf,Pin=Pout+Pc;
el('out').textContent=`V2 = ${V2.toFixed(2)} V, I1(ideal) = ${I1.toFixed(4)} A, Pout = ${Pout.toFixed(2)} W, Pin(core-loss only) = ${Pin.toFixed(2)} W. Add copper loss via Ch8 SC test for full efficiency.`;}
calc();"""
    return page("Transformer ratio explorer (Ch8)", body, js)


def sim_dc_motor() -> str:
    body = (num("V", "Supply V (V)", 250, 10, 1000) + num("Eb", "Back EMF (V)", 190, 0, 1000)
            + num("Ra", "Armature R (ohm)", 12, 0.1, 100, 0.1) + num("Nrpm", "Speed (rpm)", 1000, 10, 6000, 10)
            + '<br><button onclick="calc()">Compute</button><div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function calc(){const V=+el('V').value,Eb=+el('Eb').value,Ra=+el('Ra').value,N=+el('Nrpm').value;
const Ia=(V-Eb)/Ra,Pm=Eb*Ia,w=N*2*Math.PI/60,T=w>0?Pm/w:0,Pcu=Ia*Ia*Ra;
el('out').textContent=`Ia = ${Ia.toFixed(4)} A, P_mech(dev) = ${Pm.toFixed(2)} W, torque = ${T.toFixed(4)} N*m, armature Cu loss = ${Pcu.toFixed(2)} W`;}
calc();"""
    return page("DC motor torque explorer (Ch9)", body, js)


def sim_induction_slip() -> str:
    body = (num("poles", "Poles P", 4, 2, 24, 2) + num("fr", "Supply f (Hz)", 50, 20, 400)
            + slider("nr", "Rotor speed (rpm)", 1440, 0, 3000, 5)
            + num("pg", "Gap power Pg (W)", 10000, 0, 200000, 100)
            + '<div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function calc(){const P=+el('poles').value,f=+el('fr').value,nr=+el('nr').value,Pg=+el('pg').value;
el('nrv').textContent=nr;
const ns=120*f/P,s=(ns-nr)/ns,ws=ns*2*Math.PI/60,T=ws>0?Pg/ws:0;
el('out').textContent=`ns = ${ns.toFixed(1)} rpm, slip s = ${s.toFixed(4)} (${(100*s).toFixed(2)}%), rotor freq = ${(s*f).toFixed(3)} Hz, Pm = ${(Pg*(1-s)).toFixed(2)} W, rotor Cu = ${(Pg*s).toFixed(2)} W, T = ${T.toFixed(4)} N*m`;}
['poles','fr','nr','pg'].forEach(i=>el(i).addEventListener('input',calc));calc();"""
    return page("Induction slip explorer (Ch10)", body, js)


def sim_two_wattmeter() -> str:
    body = (num("VL", "Line voltage (V)", 400, 1, 5000) + num("IL", "Line current (A)", 20, 0.1, 1000, 0.1)
            + slider("pf", "Power factor (lagging)", 0.8, 0.2, 1, 0.01)
            + '<div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function calc(){const VL=+el('VL').value,IL=+el('IL').value,pf=+el('pf').value;
el('pfv').textContent=pf;
const phi=Math.acos(pf)*180/Math.PI,p1=VL*IL*Math.cos((30-phi)*Math.PI/180),p2=VL*IL*Math.cos((30+phi)*Math.PI/180);
el('out').textContent=`phi = ${phi.toFixed(2)} deg, W1 = ${p1.toFixed(2)} W, W2 = ${p2.toFixed(2)} W, P = ${(p1+p2).toFixed(2)} W (negative W2 means pf below 0.5; reverse connections and subtract)`;}
['VL','IL','pf'].forEach(i=>el(i).addEventListener('input',calc));calc();"""
    return page("Two-wattmeter explorer (Ch12)", body, js)


def sim_diode_opamp() -> str:
    body = (num("vs", "Series supply (V)", 12, 0, 50) + num("rs", "Series R (ohm)", 560, 1, 10000)
            + num("vf", "Diode drop (V)", 0.7, 0, 5, 0.1)
            + '<br><button onclick="calcD()">Diode current</button> '
            + num("rf", "Rf (kohm)", 100, 1, 1000) + num("rin", "Rin (kohm)", 10, 1, 1000) + num("vin", "Vin (V)", 0.5, -15, 15, 0.1)
            + ' <button onclick="calcO()">Op-amp gain</button>'
            + '<div class="readout" id="out"></div>')
    js = """
function el(i){return document.getElementById(i)}
function calcD(){const Vs=+el('vs').value,R=+el('rs').value,Vf=+el('vf').value;
const I=Math.max(0,(Vs-Vf)/R*1000);
el('out').textContent=`Diode current = ${I.toFixed(4)} mA (0 if Vs<=Vf)`;}
function calcO(){const Rf=+el('rf').value,Ri=+el('rin').value,Vin=+el('vin').value;
const g=-Rf/Ri;
el('out').textContent=`Inverting gain = ${g.toFixed(4)}, Vout = ${(g*Vin).toFixed(4)} V (before saturation at rails)`;}
calcD();"""
    return page("Diode and op-amp bridge (App A)", body, js)


SIM_BUILDERS = {
    "sim_complex_adder.html": sim_complex_adder,
    "sim_mesh_solver.html": sim_mesh_solver,
    "sim_thevenin.html": sim_thevenin,
    "sim_rc_transient.html": sim_rc_transient,
    "sim_phasor_adder.html": sim_phasor_adder,
    "sim_resonance.html": sim_resonance,
    "sim_pf_correction.html": sim_pf_correction,
    "sim_threephase.html": sim_threephase,
    "sim_bh_saturation.html": sim_bh_saturation,
    "sim_transformer.html": sim_transformer,
    "sim_dc_motor.html": sim_dc_motor,
    "sim_induction_slip.html": sim_induction_slip,
    "sim_two_wattmeter.html": sim_two_wattmeter,
    "sim_diode_opamp.html": sim_diode_opamp,
}


QUIZZES = {
    "ch00": ("Chapter 0 — Toolkit", [
        ("100 angle 30 deg in rectangular form is:", ["86.60 + j50.00", "50.00 + j86.60", "100 + j30", "-86.60 + j50.00"], 0),
        ("RMS of a 50 V peak sine wave is closest to:", ["50.00 V", "35.36 V", "31.83 V", "70.71 V"], 1),
        ("Cramer's rule for 3x+2y=12, x+4y=12 gives:", ["x=2, y=3", "x=y=2.4", "x=3, y=1.5", "x=4, y=0"], 1),
        ("After one RC time constant, charging completes about:", ["36.8%", "50%", "63.2%", "95%"], 2),
        ("Dimensions of voltage are:", ["energy/time", "energy/charge", "charge/time", "power x time"], 1),
    ]),
    "ch01": ("Chapter 1 — DC laws", [
        ("A 12 V source across 4 ohm (Ohm's law) gives current:", ["2 A", "3 A", "4 A", "48 A"], 1),
        ("KCL expresses conservation of:", ["energy", "charge", "flux", "power"], 1),
        ("Current division: 3 A into 6 ohm || 3 ohm gives through 6 ohm:", ["2 A", "1 A", "1.5 A", "3 A"], 1),
        ("Copper resistivity is about:", ["1.72e-8 ohm·m", "1.72e-6 ohm·m", "1.72 ohm·m", "172e-8 ohm·m"], 0),
        ("Voltage division favours the:", ["smaller resistor", "larger resistor", "supply", "source resistance"], 1),
    ]),
    "ch02": ("Chapter 2 — Theorems", [
        ("In superposition, dependent sources are:", ["shorted", "opened", "kept active", "removed"], 2),
        ("Powers can be superposed:", ["always", "never", "only for resistors", "only DC"], 1),
        ("Maximum power transfer needs:", ["RL = 0", "RL = Rth", "RL infinite", "RL = 2Rth"], 1),
        ("Efficiency at maximum power transfer is:", ["100%", "75%", "50%", "depends only on load"], 2),
        ("Delta 30 ohm arms convert to star arms of:", ["90 ohm", "30 ohm", "10 ohm", "15 ohm"], 2),
    ]),
    "ch03": ("Chapter 3 — Transients", [
        ("RC time constant is:", ["R/C", "RC", "C/R", "sqrt(RC)"], 1),
        ("RL time constant is:", ["L/R", "R/L", "LR", "1/(LR)"], 0),
        ("Capacitor voltage at switch instant:", ["jumps freely", "is continuous", "becomes zero", "equals supply always"], 1),
        ("Underdamped means:", ["alpha > omega0", "alpha = omega0", "alpha < omega0", "R = 0"], 2),
        ("After 5 time constants a transient is:", ["at 63%", "essentially over (<1% left)", "exactly zero", "maximal"], 1),
    ]),
    "ch04": ("Chapter 4 — Phasors", [
        ("Sine form factor is:", ["1.4142", "1.1107", "0.7071", "0.6366"], 1),
        ("Inductor current relative to voltage:", ["leads 90 deg", "in phase", "lags 90 deg", "lags 45 deg"], 2),
        ("Series RL |Z| for R=30, XL=40 is:", ["70 ohm", "50 ohm", "10 ohm", "49 ohm"], 1),
        ("Pure capacitor average power is:", ["maximal", "zero", "negative always", "equal to Q"], 1),
        ("Phasors of different frequencies:", ["add directly", "never combine directly", "add magnitudes", "cancel"], 1),
    ]),
    "ch05": ("Chapter 5 — Power and resonance", [
        ("Complex power is:", ["VI", "V I* = P+jQ", "V/I", "P+Q"], 1),
        ("Series resonance frequency is:", ["1/(2pi LC)", "1/(2pi sqrt(LC))", "sqrt(LC)/2pi", "1/(LC)"], 1),
        ("Q for series RLC (R=20,L=0.1,C=10uF at resonance) is:", ["2", "5", "10", "0.2"], 1),
        ("Power-factor correction uses:", ["series resistor", "parallel capacitor for lagging load", "series inductor", "shunt resistor"], 1),
        ("Bandwidth BW = f0/Q. Higher Q means:", ["wider BW", "narrower BW", "no change", "lower f0"], 1),
    ]),
    "ch06": ("Chapter 6 — Three phase", [
        ("Star: line voltage vs phase voltage:", ["VL = Vph", "VL = sqrt(3) Vph", "VL = Vph/3", "VL = 3 Vph"], 1),
        ("Delta: line current vs phase current:", ["IL = Iph", "IL = sqrt(3) Iph", "IL = Iph/3", "IL = 3 Iph"], 1),
        ("Balanced power formula:", ["3 VL IL cos(phi)", "sqrt(3) VL IL cos(phi)", "VL IL cos(phi)", "3 VL IL"], 1),
        ("Two-wattmeter sum gives:", ["reactive power", "total active power", "apparent power", "pf directly"], 1),
        ("One wattmeter reads negative when pf is below:", ["1.0", "0.866", "0.707", "0.5 lagging"], 3),
    ]),
}

QUIZZES.update({
    "ch07": ("Chapter 7 — Magnetics", [
        ("Reluctance unit is:", ["ohm", "A-t/Wb", "tesla", "henry"], 1),
        ("A 1 mm air gap in an iron core:", ["barely matters", "dominates reluctance", "shorts the flux", "doubles flux"], 1),
        ("Inductance from geometry is:", ["mu A / (N l)", "N^2 mu A / l", "N mu l / A", "l/(mu A)"], 1),
        ("Coefficient of coupling k = 1 means:", ["no coupling", "partial coupling", "perfect coupling", "short circuit"], 2),
        ("Series opposing coupled coils give:", ["L1+L2+2M", "L1+L2-2M", "L1 L2", "M only"], 1),
    ]),
    "ch08": ("Chapter 8 — Transformers", [
        ("EMF equation is:", ["E = 2 f Phi N", "E = 4.44 f Phi_m N", "E = f Phi / N", "E = N/(4.44 f Phi)"], 1),
        ("OC test measures mainly:", ["copper loss", "core loss", "regulation", "ratio"], 1),
        ("SC test at rated current gives:", ["core loss", "full-load copper loss", "magnetising reactance alone", "ratio"], 1),
        ("Maximum efficiency occurs when:", ["core loss = copper loss", "load is zero", "load is full", "pf = 0"], 0),
        ("Autotransformer winding VA is:", ["full load VA", "S(1 - Vlow/Vhigh)", "zero", "twice load VA"], 1),
    ]),
    "ch09": ("Chapter 9 — DC machines", [
        ("Force on a conductor is:", ["B/i l", "B i l", "B l / i", "i/(B l)"], 1),
        ("At standstill a DC motor needs a starter because:", ["back EMF is zero", "flux is zero", "brushes spark", "speed is zero"], 0),
        ("Generator EMF grows with:", ["speed and flux", "load current only", "armature resistance", "brush drop"], 0),
        ("Electromechanical power is:", ["V Ia", "Eb Ia", "Ia^2 Ra", "V^2/Ra"], 1),
        ("Field weakening in a shunt motor:", ["raises speed", "lowers speed", "reverses direction", "stops the motor"], 0),
    ]),
    "ch10": ("Chapter 10 — Induction motors", [
        ("Synchronous speed for 4 poles, 50 Hz is:", ["3000 rpm", "1500 rpm", "1000 rpm", "750 rpm"], 1),
        ("Slip s = 0.04 with ns=1500 gives rotor speed:", ["1440 rpm", "1500 rpm", "1560 rpm", "60 rpm"], 0),
        ("Rotor copper loss equals:", ["Pg", "s Pg", "(1-s) Pg", "2s Pg"], 1),
        ("Star-delta starting torque is DOL torque times:", ["3", "1", "1/3", "2"], 2),
        ("A single-phase induction motor at standstill has:", ["full torque", "zero net starting torque", "reverse torque only", "double torque"], 1),
    ]),
    "ch11": ("Chapter 11 — Synchronous machines", [
        ("f = P N / 120. For P=6, N=1000 rpm, f is:", ["60 Hz", "50 Hz", "25 Hz", "100 Hz"], 1),
        ("Synchronous motor speed under load:", ["falls with load", "stays locked to field speed", "rises with load", "depends on slip"], 1),
        ("V-curve minimum armature current is near:", ["zero pf", "unity pf", "full overload", "underexcitation"], 1),
        ("Stepper step angle (24 teeth, 3 phases) is:", ["15 deg", "10 deg", "5 deg", "3 deg"], 2),
        ("Universal motor runs on:", ["DC only", "AC only", "AC or DC", "neither"], 2),
    ]),
    "ch12": ("Chapter 12 — Measurements and safety", [
        ("PMMC instrument works accurately on:", ["AC only", "DC", "both equally", "neither"], 1),
        ("Moving-iron torque is proportional to:", ["i", "i squared (rms)", "v", "frequency"], 1),
        ("Ammeter range extension uses a:", ["series multiplier", "parallel shunt", "series fuse", "parallel capacitor"], 1),
        ("Energy meter constant K units are:", ["rev/W", "rev/kWh", "kWh/rev/s", "rpm"], 1),
        ("Lower earth resistance gives:", ["higher touch voltage", "lower touch voltage", "no change", "higher fault current only"], 1),
    ]),
})


def quiz_page(title: str, questions: list) -> str:
    body = ['<div id="quiz"></div><button onclick="grade()">Grade me</button><div class="readout" id="out"></div>']
    js = ("const QS=" + json.dumps(questions) + ";\n"
          "let H='<ol>';QS.forEach((q,qi)=>{H+='<li>'+q[0]+'<div>';q[1].forEach((o,oi)=>{H+=`<label class=\"opt\"><input type=\"radio\" name=\"q${qi}\" value=\"${oi}\"> ${o}</label>`;});H+='</div></li>';});H+='</ol>';\n"
          "document.getElementById('quiz').innerHTML=H;\n"
          "function grade(){let s=0;QS.forEach((q,qi)=>{const sel=document.querySelector(`input[name=q${qi}]:checked`);"
          "if(sel&&+sel.value===q[2])s++;});document.getElementById('out').textContent=`Score ${s} / ${QS.length}`;}")
    return page(title + " quiz", "".join(body), js)


AUDIO = {
    "ch00": ("Chapter 0 revision (5 min)", "Welcome to the toolkit chapter. Everything later leans on five tools. First, units and dimensions: if both sides of an equation do not carry the same dimension, the equation is wrong, full stop. Second, complex numbers: rectangular form adds easily, polar form multiplies easily, and j always means a ninety-degree turn. Third, phasors freeze a sine wave into magnitude and angle so differentiation becomes multiplication by j omega. Fourth, Cramer's rule solves two-by-two systems, always checked by substitution. Fifth, exponentials: after one time constant, about sixty-three percent of the journey is done. Pitfall of the chapter: mixing degrees and radians. Say the unit of every angle, every time."),
    "ch01": ("Chapter 1 revision (5 min)", "Direct current obeys two conservation laws. Charge cannot pile up, so currents at a node sum to zero. Energy cannot appear, so voltages around a loop sum to zero. Ohm law, V equals I R, gives every resistor its voltage. Series resistances add. Parallel conductances add. Voltage divides with resistance; current divides against it, favouring the easy path. Mesh currents solve loops; node voltages solve junctions. Remember the sign discipline: one reference direction per mesh, checked by substitution at the end. Magnetic definitions close the chapter: mmf drives flux through reluctance, just as voltage drives current through resistance."),
    "ch02": ("Chapter 2 revision (5 min)", "Theorems shorten work; they never replace understanding. Superposition: one independent source at a time, dependent sources always alive, powers never superposed. Thevenin: open-circuit voltage in series with equivalent resistance. Norton: the same network as a current source in parallel. Maximum power transfer needs load equal to Thevenin resistance, at only fifty percent efficiency, so power systems avoid it. Source transformation swaps series and parallel forms freely. Delta-star conversion divides or multiplies by three for balanced groups. Golden check: solve one circuit two ways; agreement is verification."),
    "ch03": ("Chapter 3 revision (5 min)", "Inductors and capacitors remember energy, so their current or voltage cannot jump. Switching therefore starts a transient, never a jump. RC circuits charge with time constant R times C. RL circuits rise with L over R. The resistance is always the Thevenin resistance seen by the storage element. Complete response equals final value plus a decaying gap. Two storage elements give second-order behaviour: overdamped, critically damped, or underdamped ringing. Compare alpha with omega-zero to name the regime. Pitfall: using the wrong resistance after switching. Redraw the circuit after the switch moves, every time."),
    "ch04": ("Chapter 4 revision (5 min)", "Sinusoids are the natural language of AC. Peak, rms, and average are three different numbers: rms is peak over root two, average over a half cycle is two peak over pi. Phasors turn calculus into algebra. Resistor impedance is R. Inductor is j omega L, current lags ninety degrees. Capacitor is minus j over omega C, current leads ninety degrees. Series impedances add as vectors; parallel admittances add. Power factor is R over resistance magnitude for series circuits. Golden rule: phasors of different frequencies never combine. Solve each frequency alone."),
    "ch05": ("Chapter 5 revision (5 min)", "AC power has three faces: average power does work, reactive power shuttles energy, apparent power sizes equipment. Complex power, V times I-star, packs all three into one symbol. Power-factor correction adds parallel capacitance to supply lagging vars locally, shrinking line current. Resonance is cancellation: inductive and capacitive reactances annul each other. Series resonance maximises current and magnifies element voltages by Q. Parallel resonance maximises impedance and minimises line current. Bandwidth is f-zero over Q. Pitfall: operating power apparatus at maximum power transfer. Efficiency there is only fifty percent."),
    "ch06": ("Chapter 6 revision (5 min)", "Three waves, one hundred twenty degrees apart, deliver constant total power. In star, line voltage is root three times phase voltage, line current equals phase current. In delta, line voltage equals phase voltage, line current is root three times phase current. Balanced power is root three VL IL cos phi, or three times per-phase power. Solve one phase, multiply by three. Two wattmeters read three-phase power for any connection: their sum is power, and their difference gives power factor through tan phi. When power factor drops below point five, one meter reads backwards; reverse it and subtract."),
    "ch07": ("Chapter 7 revision (5 min)", "Magnetic circuits mimic electric ones, with limits. mmf is NI. Flux is mmf over reluctance. Reluctance is length over mu times area. The shock of the chapter: one millimetre of air gap outweighs hundreds of millimetres of iron. Whoever controls the gap controls the flux. Inductance is N squared mu A over l, and stored energy is half L i squared. Coupled coils share flux through mutual inductance M equals k root L1 L2; aiding adds two M, opposing subtracts it. Saturation flattens the B-H curve near one point five to two tesla. Beyond the knee, extra mmf buys almost no flux."),
    "ch08": ("Chapter 8 revision (5 min)", "A transformer is Faraday's law with a turns ratio. EMF equals four point four four f Phi N. Voltage ratio equals turns ratio. The open-circuit test at rated voltage measures core loss and the magnetising branch. The short-circuit test at rated current measures copper loss and leakage impedance. Regulation is approximated by R percent cosine phi plus or minus X percent sine phi. Efficiency peaks when copper loss equals core loss. Autotransformers share winding turns and save copper near unity ratios, at the cost of isolation. Three-phase units follow the per-phase rules of Chapter six."),
}
AUDIO.update({
    "ch09": ("Chapter 9 revision (5 min)", "One identity runs every DC machine: force B i l times velocity v equals motional emf B l v times current. Driven mechanically, the machine generates: EMF grows with flux and speed. Driven electrically, it motors against back EMF. Armature current is supply minus back EMF over resistance. Electromechanical power is back EMF times current, and torque is that power over angular speed. At standstill back EMF is zero, so a starter limits current. Speed follows back EMF over flux: weaken the field and speed rises."),
    "ch10": ("Chapter 10 revision (5 min)", "The stator field rotates at synchronous speed, one hundred twenty f over P. The rotor must slip behind it, or no emf is induced and no torque exists. Slip splits gap power exactly: s times gap power heats the rotor, one minus s becomes mechanical power. Torque is gap power over synchronous angular speed. Cage rotors are rugged but cannot add starting resistance. Star-delta starting cuts line current and torque each to one third. Single-phase motors cannot start alone because pulsation is two equal counter-rotating fields; auxiliary windings break the tie."),
    "ch11": ("Chapter 11 revision (5 min)", "Synchronous machines lock rotor to field: frequency equals poles times speed over one hundred twenty. Alternators hold voltage with field regulation; governors hold frequency with speed. Synchronous motors run at exactly synchronous speed under every load, trading load angle instead. Overexcitation supplies vars; underexcitation absorbs them; V-curves show the minimum-current point near unity power factor. Special motors survey: universal motors run AC or DC with brushes; steppers step by three sixty over teeth times phases; reluctance and brushless designs remove rotor windings entirely."),
    "ch12": ("Chapter 12 revision (5 min)", "Moving-coil instruments read DC linearly because torque follows current. Moving-iron instruments read AC and DC because torque follows current squared. Extend ranges with a parallel shunt for current and a series multiplier for voltage. A wattmeter reads V I cosine phi; an energy meter counts revolutions per kilowatt-hour. Protection sizing is two-sided: above load current, below conductor damage current. Earthing keeps touch voltage low when insulation fails; residual-current devices watch imbalance directly. Measure carefully, earth deliberately, and never trust a meter burden you have not considered."),
})


def build_portal(manifest: list[dict]) -> str:
    sims = "\n".join(f'<div class="card"><a href="sims/{n}">{n.replace("sim_","").replace(".html","").replace("_"," ")}</a></div>' for n in sorted(SIM_BUILDERS))
    quizzes = "\n".join(f'<div class="card"><a href="quizzes/quiz_{k}.html">{v[0]}</a></div>' for k, v in QUIZZES.items())
    audios = "\n".join(f'<div class="card"><a href="audio_scripts/{k}.md">{v[0]}</a></div>' for k, v in AUDIO.items())
    qrs = "\n".join(
        f'<div class="card" data-code="{m["shortcode"].lower()}"><b>{m["shortcode"]}</b> — {m["title"]}'
        f'<br><a href="{m["target_file"].split("07_DIGITAL_COMPANION_PORTAL/")[-1]}">open</a></div>'
        for m in manifest)
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>BEE 2027 Companion Portal</title><style>{CSS.replace('__FP__', 'assets/fonts')}</style></head><body>
<h1>Basic Electrical Engineering 2027 — Companion Portal</h1>
<p>Offline DIKSHA-style companion. Search QR shortcodes (e.g. BEE04-PHASOR), browse chapters, run simulators, take quizzes, read 5-minute audio revision scripts.</p>
<label>Search shortcode or title: <input id="q" oninput="filterCards()" placeholder="BEE04-PHASOR"></label>
<h2>Chapters &amp; quizzes</h2><div class="grid">{quizzes}</div>
<h2>Simulators (14)</h2><div class="grid">{sims}</div>
<h2>Audio revision scripts</h2><div class="grid">{audios}</div>
<h2>QR shortcode directory</h2><div class="grid" id="qrs">{qrs}</div>
<p>Printed QR codes encode <code>{HOST}/?qr=&lt;SHORTCODE&gt;</code>. Change the host here and regenerate with 09_GITHUB_PUBLISH_BUNDLE/update_qr_and_rebuild.py after any publishing move. All content originally authored for this book.</p>
<script>
function filterCards(){{const q=document.getElementById('q').value.toLowerCase();
document.querySelectorAll('#qrs .card').forEach(c=>{{c.style.display=c.textContent.toLowerCase().includes(q)?'':'none';}});}}
</script></body></html>"""
    (PORTAL / "index.html").write_text(html, encoding="utf-8")
    return html


def main() -> None:
    (PORTAL / "sims").mkdir(parents=True, exist_ok=True)
    (PORTAL / "quizzes").mkdir(parents=True, exist_ok=True)
    (PORTAL / "audio_scripts").mkdir(parents=True, exist_ok=True)
    manifest = build_qrcodes()
    for fname, builder in SIM_BUILDERS.items():
        (PORTAL / "sims" / fname).write_text(builder(), encoding="utf-8")
        print("sim", fname, flush=True)
    for key, (title, qs) in QUIZZES.items():
        (PORTAL / "quizzes" / f"quiz_{key}.html").write_text(quiz_page(title, qs), encoding="utf-8")
        print("quiz", key, flush=True)
    for key, (title, script) in AUDIO.items():
        (PORTAL / "audio_scripts" / f"{key}.md").write_text(
            f"# {title}\n\nNarration script (original). Read aloud at a steady pace, pausing at formulae.\n\n{script}\n", encoding="utf-8")
    build_portal(manifest)
    print(f"DONE qr={len(manifest)} sims={len(SIM_BUILDERS)} quizzes={len(QUIZZES)} audio={len(AUDIO)}", flush=True)


if __name__ == "__main__":
    main()


