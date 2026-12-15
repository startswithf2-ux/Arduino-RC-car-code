import sys
import serial
import serial.tools.list_ports
from PySide6.QtCore import QObject, QTimer, QUrl, Slot
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QApplication, QMainWindow

HTML = """<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
:root{--bg:#0f172a;--card:#1e293b;--border:#334155;--text:#f8fafc;--muted:#94a3b8;--accent:#38bdf8;--active:#22c55e;--danger:#ef4444;--warn:#f59e0b}
*{box-sizing:border-box;user-select:none;font-family:'Segoe UI',system-ui,sans-serif}
body{margin:0;background:var(--bg);color:var(--text);display:flex;align-items:center;justify-content:center;height:100vh}
.panel{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:28px;width:480px;box-shadow:0 20px 40px rgba(0,0,0,.4)}
.hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;padding-bottom:12px;border-bottom:1px solid var(--border)}
.hdr-right{display:flex;align-items:center;gap:8px}
.badge{font-size:12px;font-weight:700;padding:5px 12px;border-radius:99px;background:rgba(239,68,68,.15);color:var(--danger)}
.badge.ok{background:rgba(34,197,94,.15);color:var(--active)}.badge.wait{background:rgba(245,158,11,.15);color:var(--warn)}
.bar{display:flex;gap:8px;margin-bottom:10px}
select,button{background:var(--bg);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:8px 12px;cursor:pointer}
select{flex:1}button.c{background:var(--accent);color:#0f172a;font-weight:700;border:none}
button.exit{background:rgba(239,68,68,.15);color:var(--danger);border:1px solid rgba(239,68,68,.3);padding:4px 10px;font-weight:700}
button.exit:hover{background:var(--danger);color:#fff}
.err{font-size:12px;color:var(--danger);min-height:18px;margin-bottom:12px;text-align:center}
.inds{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:20px}
.ind{background:var(--bg);border:1px solid var(--border);border-radius:10px;padding:14px;text-align:center}
.ind.on{border-color:var(--active);color:var(--active)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;max-width:300px;margin:0 auto 16px auto}
.k{background:var(--bg);border:2px solid var(--border);border-radius:12px;height:78px;display:flex;flex-direction:column;align-items:center;justify-content:center;cursor:pointer}
.k.w{grid-column:2}.k.a{grid-column:1;grid-row:2}.k.d{grid-column:3;grid-row:2}
.k.go{background:rgba(56,189,248,.15);border-color:var(--accent)}
.hint{text-align:center;font-size:12px;color:var(--muted)}
</style><script src="qrc:///qtwebchannel/qwebchannel.js"></script></head><body>
<div class="panel">
  <div class="hdr">
    <b>Arduino Pin Controller</b>
    <div class="hdr-right">
      <span id="st" class="badge">Init...</span>
      <button class="exit" onclick="if(b)b.quit_app()" title="Exit (ESC)">&#x2715;</button>
    </div>
  </div>
  <div class="bar"><select id="sel"></select><button onclick="ref()">&#x21bb;</button><button class="c" onclick="con()">Connect</button></div>
  <div id="err" class="err"></div>
  <div class="inds"><div id="i10" class="ind">PIN 10: <b id="s10">OFF</b></div><div id="i9" class="ind">PIN 9: <b id="s9">OFF</b></div></div>
  <div class="grid">
    <div id="bw" class="k w" data-k="w"><b>W</b><small>BOTH</small></div>
    <div id="ba" class="k a" data-k="a"><b>A</b><small>PIN 10</small></div>
    <div id="bd" class="k d" data-k="d"><b>D</b><small>PIN 9</small></div>
  </div>
  <div class="hint">Hold <b>W</b>, <b>A</b>, or <b>D</b> &bull; Press <b>ESC</b> to exit fullscreen</div>
</div>
<script>
let b=null,h=new Set();
function setSt(c,t,e=""){let x=document.getElementById("st");x.className="badge "+c;x.textContent=t;document.getElementById("err").textContent=e}
function ref(a){if(!b)return;b.get_ports(ps=>{let s=document.getElementById("sel"),c=s.value;s.innerHTML="";ps.forEach(p=>{let o=document.createElement("option");o.value=p;o.textContent=p;if(p===(c||"COM5"))o.selected=true;s.appendChild(o)});if(a)con()})}
function con(){if(!b)return;let p=document.getElementById("sel").value||"COM5";setSt("wait","Connecting...");b.connect_port(p,r=>r.ok?setSt("ok","Connected ("+p+")"):setSt("","Disconnected",r.error))}
window.onload=()=>new QWebChannel(qt.webChannelTransport,c=>{b=c.objects.bridge;ref(true)});
function sync(){let p9=h.has("d")||h.has("w"),p10=h.has("a")||h.has("w");["w","a","d"].forEach(k=>document.getElementById("b"+k).classList.toggle("go",h.has(k)));document.getElementById("i9").classList.toggle("on",p9);document.getElementById("s9").textContent=p9?"ON (HIGH)":"OFF (LOW)";document.getElementById("i10").classList.toggle("on",p10);document.getElementById("s10").textContent=p10?"ON (LOW)":"OFF (HIGH)";if(b)b.set_pins(p9,p10)}
function dn(k){if(["w","a","d"].includes(k)&&!h.has(k)){h.add(k);sync()}}
function up(k){if(h.has(k)){h.delete(k);sync()}}
onkeydown=e=>{if(e.key==="Escape"&&b){b.quit_app();return}if(!e.repeat)dn(e.key.toLowerCase())};
onkeyup=e=>up(e.key.toLowerCase());
onblur=()=>{h.clear();sync()};
document.querySelectorAll(".k").forEach(el=>{let k=el.dataset.k;el.onpointerdown=e=>{e.preventDefault();dn(k)};el.onpointerup=()=>up(k);el.onpointerleave=()=>up(k)});
</script></body></html>"""

class Bridge(QObject):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.ser = None
        self.ready = False
        self.p9 = False
        self.p10 = False

    @Slot(result=list)
    def get_ports(self):
        ps = [p.device for p in serial.tools.list_ports.comports()]
        return ps if "COM5" in ps else ["COM5"] + ps

    @Slot(str, result="QVariantMap")
    def connect_port(self, port):
        self.close()
        try:
            self.ser = serial.Serial(port, 9600, timeout=1)
            QTimer.singleShot(2000, lambda: setattr(self, "ready", True))
            return {"ok": True, "error": ""}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    @Slot(bool, bool)
    def set_pins(self, t9, t10):
        if self.ser and self.ser.is_open and self.ready:
            try:
                if t9 != self.p9:
                    self.p9 = t9
                    self.ser.write(b"D" if t9 else b"d")
                if t10 != self.p10:
                    self.p10 = t10
                    self.ser.write(b"A" if t10 else b"a")
            except Exception:
                pass

    @Slot()
    def quit_app(self):
        self.close()
        self.app.quit()

    def close(self):
        self.ready = False
        if self.ser and self.ser.is_open:
            try:
                self.ser.write(b"ad")
                self.ser.close()
            except Exception:
                pass
        self.ser = None
        self.p9 = self.p10 = False

app = QApplication(sys.argv)
w = QMainWindow()
w.setWindowTitle("Arduino Pin Controller")
b = Bridge(app)
c = QWebChannel()
c.registerObject("bridge", b)
v = QWebEngineView()
v.page().setWebChannel(c)
v.setHtml(HTML, QUrl("qrc:///"))
w.setCentralWidget(v)
app.aboutToQuit.connect(b.close)
w.showFullScreen()
sys.exit(app.exec())
