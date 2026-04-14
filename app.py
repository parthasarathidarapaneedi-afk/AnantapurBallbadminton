# ═══════════════════════════════════════════════════════
#  🏸 BALL BADMINTON — FINAL APP
#  · Admin login (no hint shown)
#  · No GitHub icon, no toolbar, no Streamlit branding
#  · Mobile + landscape responsive
#  · Data saved to JSON (survives restarts)
#  · Empty default fields (no A1/B1 placeholders)
#  · Score works beyond 10 points
# ═══════════════════════════════════════════════════════
import streamlit as st
import json, os, random, string
from dataclasses import dataclass, asdict
from typing import List, Dict, Any, Optional
from datetime import datetime

# ── CONSTANTS ────────────────────────────────────────
SET_POINTS       = 35
COURT_CHG        = [9, 18, 27]
PLAYERS          = 5
ALL_PLAYERS      = 10
DATA_FILE        = "bb_save.json"
ADMIN_USER       = "Ballbadminton"
ADMIN_PASS       = "partha@2025"

# ── PAGE CONFIG (must be first) ───────────────────────
st.set_page_config(
    page_title="🏸 Ball Badminton",
    page_icon="🏸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── CSS — hides all Streamlit chrome, full responsive ─
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700;800&display=swap');

/* ── HIDE STREAMLIT CHROME ── */
#MainMenu            { display:none !important; }
header               { display:none !important; }
footer               { display:none !important; }
[data-testid="stToolbar"]       { display:none !important; }
[data-testid="stDecoration"]    { display:none !important; }
[data-testid="stStatusWidget"]  { display:none !important; }
.viewerBadge_container__1QSob  { display:none !important; }
.styles_viewerBadge__1yB5_     { display:none !important; }
#stDecoration                   { display:none !important; }
a[href*="streamlit.io"]         { display:none !important; }
a[href*="github.com"]           { display:none !important; }
.stDeployButton                 { display:none !important; }
[data-testid="stSidebarNav"]    { display:none !important; }
section[data-testid="stSidebar"]{ display:none !important; }

/* ── BASE ── */
:root {
  --bg:      #07101f;
  --surf:    #0d1a2e;
  --card:    #112038;
  --bdr:     rgba(255,255,255,0.07);
  --acc:     #f97316;
  --acc2:    #fb923c;
  --blue:    #3b82f6;
  --grn:     #22c55e;
  --red:     #ef4444;
  --gold:    #f59e0b;
  --txt:     #f0f4f8;
  --muted:   #5a7090;
  --r:       13px;
}
html,body,.stApp {
  background: var(--bg) !important;
  color: var(--txt) !important;
  font-family: 'Inter', sans-serif !important;
}
.block-container { max-width:100% !important; padding:0.7rem 1rem !important; }

/* ── BUTTONS ── */
.stButton > button {
  background: linear-gradient(135deg,#f97316,#c2410c) !important;
  color:#fff !important; border:none !important;
  font-weight:700 !important; font-size:14px !important;
  padding:11px 14px !important; border-radius:10px !important;
  width:100% !important; cursor:pointer !important;
  transition:all .15s !important;
  box-shadow:0 3px 10px rgba(249,115,22,.25) !important;
}
.stButton > button:hover { transform:translateY(-2px) !important; box-shadow:0 5px 16px rgba(249,115,22,.4) !important; }
.stButton > button:active { transform:translateY(0) !important; }
.stButton > button:disabled { opacity:0.4 !important; transform:none !important; }

/* Blue button override */
div[data-testid="column"].btn-blue .stButton > button,
.btn-blue .stButton > button {
  background: linear-gradient(135deg,#3b82f6,#1d4ed8) !important;
  box-shadow:0 3px 10px rgba(59,130,246,.25) !important;
}

/* Big point buttons */
.pbig .stButton > button {
  font-size:20px !important; padding:22px 10px !important;
  border-radius:14px !important; font-weight:800 !important;
  letter-spacing:1px !important;
  box-shadow:0 6px 20px rgba(249,115,22,.35) !important;
}
.pbig-b .stButton > button {
  background: linear-gradient(135deg,#3b82f6,#1d4ed8) !important;
  box-shadow:0 6px 20px rgba(59,130,246,.35) !important;
}

/* ── INPUTS ── */
.stTextInput input {
  background:var(--card) !important; border:1px solid var(--bdr) !important;
  color:var(--txt) !important; border-radius:10px !important;
  padding:10px 14px !important; font-size:14px !important;
}
.stTextInput input:focus { border-color:var(--acc) !important; box-shadow:0 0 0 3px rgba(249,115,22,.15) !important; }
.stTextInput input::placeholder { color:var(--muted) !important; }

/* ── SELECTBOX ── */
.stSelectbox > div > div {
  background:var(--card) !important; border:1px solid var(--bdr) !important;
  color:var(--txt) !important; border-radius:10px !important;
}

/* ── MULTISELECT ── */
.stMultiSelect > div { background:var(--card) !important; border-radius:10px !important; }

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] {
  background:var(--surf) !important; border-radius:10px !important; padding:4px !important; gap:3px !important;
}
.stTabs [data-baseweb="tab"] {
  background:transparent !important; color:var(--muted) !important;
  border-radius:8px !important; font-weight:600 !important;
  padding:8px 14px !important; font-size:13px !important;
}
.stTabs [aria-selected="true"] { background:var(--acc) !important; color:#fff !important; }

/* ── CONTAINER ── */
[data-testid="stContainer"] {
  background:var(--card) !important; border:1px solid var(--bdr) !important;
  border-radius:var(--r) !important; padding:16px !important;
}

/* ── METRICS ── */
[data-testid="stMetricValue"] { color:var(--txt) !important; font-weight:800 !important; font-size:18px !important; }
[data-testid="stMetricLabel"] { color:var(--muted) !important; font-size:11px !important; }

/* ── RADIO ── */
.stRadio label { color:var(--txt) !important; }
.stRadio > div { gap:12px !important; }

/* ── PROGRESS ── */
.stProgress > div > div { background:var(--acc) !important; border-radius:3px !important; }
.stProgress > div { background:var(--surf) !important; border-radius:3px !important; }

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width:3px; height:3px; }
::-webkit-scrollbar-thumb { background:var(--acc); border-radius:3px; }

/* ── SCORE DISPLAY ── */
.scoreboard {
  background:linear-gradient(135deg,var(--surf),var(--card));
  border:1px solid rgba(249,115,22,.15);
  border-radius:18px; padding:20px 16px 14px;
  position:relative; overflow:hidden;
}
.scoreboard::before {
  content:''; position:absolute; top:0; left:0; right:0; height:3px;
  background:linear-gradient(90deg,var(--acc),var(--gold),var(--acc));
}
.score-num {
  font-family:'Bebas Neue',sans-serif;
  font-size:96px; line-height:1; color:#fff;
  text-shadow:0 2px 20px rgba(0,0,0,.5);
}
.score-num.hot { color:var(--acc); text-shadow:0 0 30px rgba(249,115,22,.4); }
.t-name {
  font-size:17px; font-weight:800; letter-spacing:.3px;
  white-space:nowrap; overflow:hidden; text-overflow:ellipsis;
}
.t-sets { font-size:13px; color:var(--muted); margin-top:3px; }

/* ── SERVE PILL ── */
.serve-pill {
  display:inline-flex; align-items:center; gap:5px;
  background:rgba(249,115,22,.12); border:1px solid rgba(249,115,22,.3);
  border-radius:20px; padding:3px 10px;
  font-size:11px; font-weight:700; color:var(--acc);
  animation:blink 1.6s ease-in-out infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:.5} }

/* ── BADGE ── */
.badge {
  display:inline-block; padding:2px 9px; border-radius:12px;
  font-size:10px; font-weight:700; letter-spacing:.4px; text-transform:uppercase;
}
.b-o { background:rgba(249,115,22,.15); color:var(--acc);  border:1px solid rgba(249,115,22,.25); }
.b-b { background:rgba(59,130,246,.15);  color:#60a5fa;     border:1px solid rgba(59,130,246,.25); }
.b-g { background:rgba(34,197,94,.15);   color:#4ade80;     border:1px solid rgba(34,197,94,.25); }
.b-r { background:rgba(239,68,68,.15);   color:#f87171;     border:1px solid rgba(239,68,68,.25); }
.b-gold { background:rgba(245,158,11,.15); color:#fbbf24;   border:1px solid rgba(245,158,11,.25); }

/* ── WINNER BANNER ── */
.winner-wrap {
  background:linear-gradient(135deg,#f59e0b,#d97706);
  border-radius:16px; padding:16px; text-align:center;
  font-family:'Bebas Neue',sans-serif; font-size:26px; letter-spacing:2px;
  box-shadow:0 6px 24px rgba(245,158,11,.4); margin-bottom:12px;
}

/* ── SET CARD ── */
.set-card {
  background:var(--surf); border:1px solid var(--bdr);
  border-radius:10px; padding:10px; text-align:center;
}

/* ── EVENT ITEM ── */
.ev { font-size:11px; padding:5px 6px; border-bottom:1px solid var(--bdr); color:var(--muted); }
.ev:first-child { color:var(--txt); font-weight:600; }

/* ── STAT BOX ── */
.sbox {
  background:var(--surf); border:1px solid var(--bdr);
  border-radius:10px; padding:14px; text-align:center;
}
.sbox-n { font-family:'Bebas Neue',sans-serif; font-size:32px; color:var(--acc); }
.sbox-l { font-size:10px; color:var(--muted); text-transform:uppercase; letter-spacing:1px; margin-top:2px; }

/* ── LOGIN ── */
.login-wrap {
  background:var(--card); border:1px solid rgba(249,115,22,.2);
  border-radius:20px; padding:32px;
}

/* ── NAV BAR (top tabs replacement) ── */
.nav-bar {
  display:flex; gap:6px; flex-wrap:wrap;
  background:var(--surf); border-radius:12px;
  padding:6px; margin-bottom:14px;
  border:1px solid var(--bdr);
}

/* ── MOBILE ── */
@media (max-width:768px) {
  .block-container { padding:0.4rem 0.5rem !important; }
  .score-num { font-size:72px !important; }
  .t-name { font-size:14px !important; }
  .pbig .stButton > button { font-size:17px !important; padding:18px 8px !important; }
  [data-testid="stContainer"] { padding:10px !important; }
  .stTabs [data-baseweb="tab"] { padding:6px 10px !important; font-size:12px !important; }
}

/* ── LANDSCAPE MOBILE ── */
@media (max-width:900px) and (orientation:landscape) {
  .score-num { font-size:60px !important; }
  .scoreboard { padding:10px 12px !important; }
  .block-container { padding:0.3rem 0.5rem !important; }
  .pbig .stButton > button { font-size:15px !important; padding:14px 6px !important; }
}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════
#  DATA PERSISTENCE
# ═══════════════════════════════════════════════════════
def disk_load() -> dict:
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE) as f:
                return json.load(f)
    except Exception:
        pass
    return {"match": None, "history": [], "otp": None, "tournament": [], "t_info": {}}

def disk_save():
    try:
        m = st.session_state.get("match")
        d = asdict(m) if m else None
        if d:
            d["history"] = []  # never save nested history
        with open(DATA_FILE, "w") as f:
            json.dump({
                "match": d,
                "setup_done": st.session_state.get("setup_done", False),
                "history": st.session_state.get("mhistory", []),
                "otp": st.session_state.get("otp"),
                "tournament": st.session_state.get("t_bracket", []),
                "t_info": st.session_state.get("t_info", {}),
            }, f)
    except Exception:
        pass

def gen_otp():
    return "".join(random.choices(string.digits, k=6))


# ═══════════════════════════════════════════════════════
#  MATCH DATACLASS
# ═══════════════════════════════════════════════════════
@dataclass
class M:
    tA: str; tB: str
    allA: List[str]; allB: List[str]
    onA: List[str]; onB: List[str]
    ordA: List[str]; ordB: List[str]
    setno: int; sA: int; sB: int
    scA: int; scB: int
    srv: str; hand: str; swapped: bool
    curA: Optional[str]; curB: Optional[str]
    nxtA: int; nxtB: int
    subA: int; subB: int
    toA: int; toB: int
    ms: Dict[int, bool]
    history: List[Dict]; events: List[str]
    over: bool; winner: Optional[str]
    psA: List[int]; psB: List[int]
    ppA: Dict[str, int]; ppB: Dict[str, int]
    started: str; ended: Optional[str]; mid: str
    tnm: Optional[str]; trd: Optional[str]

# ── helpers ──
def _dflt(px): return [""] * ALL_PLAYERS   # empty by default
def _safe(s, fb): s=(s or "").strip(); return s if s else fb
def _uniq(lst): return len(set(lst)) == len(lst)
def _clamp(i, n): return i if 0 <= i < n else 0
def _nxt(i, n): return (i+1) % n

def _build_ord(p5, idxs):
    if len(p5) != PLAYERS or len(idxs) != PLAYERS: return []
    out = []
    for idx in idxs:
        if not (1 <= idx <= PLAYERS): return []
        out.append(p5[idx-1])
    return out

def _mhit(sA, sB, done):
    for p in COURT_CHG:
        if not done.get(p, False) and (sA==p or sB==p): return p
    return None

def _snap(m):
    d = asdict(m)
    d["history"] = []  # ← KEY: no nested history
    return d

def _restore(d): return M(**d)

def new_match(tA, tB, allA, allB, pA, pB, oA, oB, first, tnm=None, trd=None):
    if len(oA)!=PLAYERS: oA=pA[:]
    if len(oB)!=PLAYERS: oB=pB[:]
    cA,cB,nA,nB = (oA[0],None,1,0) if first=="A" else (None,oB[0],0,1)
    return M(
        tA=tA, tB=tB, allA=allA, allB=allB, onA=pA, onB=pB, ordA=oA, ordB=oB,
        setno=1, sA=0, sB=0, scA=0, scB=0,
        srv=first, hand="R", swapped=False,
        curA=cA, curB=cB, nxtA=nA, nxtB=nB,
        subA=3, subB=3, toA=1, toB=1,
        ms={9:False,18:False,27:False},
        history=[], events=[f"Match started · {tA if first=='A' else tB} serves first"],
        over=False, winner=None,
        psA=[], psB=[], ppA={p:0 for p in pA}, ppB={p:0 for p in pB},
        started=datetime.now().strftime("%d %b %Y %H:%M"),
        ended=None, mid=datetime.now().strftime("%Y%m%d%H%M%S"),
        tnm=tnm, trd=trd
    )


# ═══════════════════════════════════════════════════════
#  SESSION INIT
# ═══════════════════════════════════════════════════════
_disk = disk_load()

_defs = {
    "role": None,           # "admin" or None
    "setup_done": False,
    "match": None,
    "tab": "score",
    "mhistory": _disk.get("history", []),
    "t_bracket": _disk.get("tournament", []),
    "t_info": _disk.get("t_info", {}),
    "otp": _disk.get("otp"),
    "_booted": False,
    "setup": {
        "tA":"","tB":"",
        "allA":_dflt("A"),"allB":_dflt("B"),
        "ordA":[1,2,3,4,5],"ordB":[1,2,3,4,5],
        "first":"A","tnm":"","trd":""
    }
}
for k, v in _defs.items():
    if k not in st.session_state:
        st.session_state[k] = v

# Restore match from disk on first boot
if not st.session_state._booted:
    if _disk.get("match") and _disk.get("setup_done"):
        try:
            st.session_state.match = _restore(_disk["match"])
            st.session_state.setup_done = True
        except Exception:
            pass
    st.session_state._booted = True

if st.session_state.setup_done and st.session_state.match is None:
    st.session_state.setup_done = False


# ═══════════════════════════════════════════════════════
#  LOGIN PAGE
# ═══════════════════════════════════════════════════════
if st.session_state.role is None:
    st.markdown("""
    <div style='text-align:center;padding:40px 0 20px'>
      <div style='font-size:68px'>🏸</div>
      <div style='font-family:Bebas Neue,sans-serif;font-size:44px;letter-spacing:3px;margin-top:4px'>BALL BADMINTON</div>
      <div style='color:#5a7090;font-size:13px;margin-top:4px'>Live Scoreboard</div>
    </div>
    """, unsafe_allow_html=True)

    _, c, _ = st.columns([1, 1.2, 1])
    with c:
        with st.container(border=True):
            st.markdown("<div style='font-size:17px;font-weight:700;margin-bottom:14px'>🔐 Admin Login</div>", unsafe_allow_html=True)
            # NO hint/caption showing credentials
            u = st.text_input("Username", placeholder="Username", key="lu", label_visibility="collapsed")
            p = st.text_input("Password", placeholder="Password", type="password", key="lp", label_visibility="collapsed")
            if st.button("Login →", use_container_width=True, key="login_btn"):
                if u == ADMIN_USER and p == ADMIN_PASS:
                    st.session_state.role = "admin"
                    st.rerun()
                else:
                    st.error("Invalid credentials")
    st.stop()


# ═══════════════════════════════════════════════════════
#  TOP NAV BAR (replaces sidebar)
# ═══════════════════════════════════════════════════════
m_active = st.session_state.setup_done and st.session_state.match is not None

nc = st.columns([1,1,1,1,1,1,1,2])
tabs_map = [
    ("score",      "🏸 Score"),
    ("stats",      "📊 Stats"),
    ("tournament", "🏆 Tournament"),
    ("history",    "📜 History"),
    ("admin",      "⚙️ Admin"),
]
for i, (key, label) in enumerate(tabs_map):
    with nc[i]:
        active = st.session_state.tab == key
        style = "background:rgba(249,115,22,0.2);border:1px solid rgba(249,115,22,0.4);" if active else ""
        if st.button(label, key=f"nav_{key}", use_container_width=True):
            st.session_state.tab = key
            st.rerun()

with nc[5]:
    if m_active:
        if st.button("🔄 New", key="new_m", use_container_width=True):
            st.session_state.setup_done = False
            st.session_state.match = None
            st.session_state.tab = "score"
            st.session_state.setup = {
                "tA":"","tB":"",
                "allA":_dflt("A"),"allB":_dflt("B"),
                "ordA":[1,2,3,4,5],"ordB":[1,2,3,4,5],
                "first":"A","tnm":"","trd":""
            }
            disk_save()
            st.rerun()

with nc[6]:
    if st.button("🚪 Logout", key="logout_btn", use_container_width=True):
        st.session_state.role = None
        st.rerun()

st.markdown("<hr style='border-color:rgba(255,255,255,0.06);margin:4px 0 10px'>", unsafe_allow_html=True)

tab = st.session_state.tab


# ═══════════════════════════════════════════════════════
#  SETUP PAGE
# ═══════════════════════════════════════════════════════
if not st.session_state.setup_done:
    if tab != "score":
        st.info("Start a match first to access this section.")
        st.stop()

    st.markdown("<div style='font-family:Bebas Neue,sans-serif;font-size:28px;letter-spacing:2px;margin-bottom:12px'>MATCH SETUP</div>", unsafe_allow_html=True)
    setup = st.session_state.setup

    with st.expander("🏆 Tournament (optional)"):
        tnm = st.text_input("Tournament Name", value=setup.get("tnm",""), placeholder="e.g. State Championship")
        trd = st.text_input("Round", value=setup.get("trd",""), placeholder="e.g. Semi Final, Final")

    c1, c2 = st.columns(2)
    with c1: tA = st.text_input("Team A Name", value=setup.get("tA",""), placeholder="Enter Team A name")
    with c2: tB = st.text_input("Team B Name", value=setup.get("tB",""), placeholder="Enter Team B name")

    st.markdown("### 👥 Players (enter all 10)")
    ca, cb = st.columns(2)
    allA, allB = [], []
    with ca:
        st.markdown(f"**{tA or 'Team A'}**")
        for i in range(ALL_PLAYERS):
            v = st.text_input(f"Player {i+1}", value=setup["allA"][i], placeholder=f"Player {i+1} name", key=f"pA{i}")
            allA.append(v.strip())
    with cb:
        st.markdown(f"**{tB or 'Team B'}**")
        for i in range(ALL_PLAYERS):
            v = st.text_input(f"Player {i+1}", value=setup["allB"][i], placeholder=f"Player {i+1} name", key=f"pB{i}")
            allB.append(v.strip())

    # Fill blanks with fallback names
    allA_f = [_safe(x, f"A{i+1}") for i, x in enumerate(allA)]
    allB_f = [_safe(x, f"B{i+1}") for i, x in enumerate(allB)]

    st.markdown("### ⭐ Select 5 Starting Players")
    c1, c2 = st.columns(2)
    with c1:
        mpA = st.multiselect(f"{tA or 'Team A'} – pick 5", allA_f, default=allA_f[:PLAYERS], max_selections=PLAYERS, key="mpA")
    with c2:
        mpB = st.multiselect(f"{tB or 'Team B'} – pick 5", allB_f, default=allB_f[:PLAYERS], max_selections=PLAYERS, key="mpB")

    if len(mpA) == PLAYERS and len(mpB) == PLAYERS:
        st.markdown("### 🔁 Service Order")
        c1, c2 = st.columns(2)
        oAi, oBi = [], []
        saved_oa = setup.get("ordA", [1,2,3,4,5])
        saved_ob = setup.get("ordB", [1,2,3,4,5])
        with c1:
            st.markdown(f"**{tA or 'Team A'}**")
            for k in range(PLAYERS):
                opts = [f"{i+1}. {mpA[i]}" for i in range(PLAYERS)]
                sel = st.selectbox(f"Serve {k+1}", opts, index=_clamp(saved_oa[k]-1, PLAYERS), key=f"oA{k}")
                oAi.append(int(sel.split(".")[0]))
        with c2:
            st.markdown(f"**{tB or 'Team B'}**")
            for k in range(PLAYERS):
                opts = [f"{i+1}. {mpB[i]}" for i in range(PLAYERS)]
                sel = st.selectbox(f"Serve {k+1}", opts, index=_clamp(saved_ob[k]-1, PLAYERS), key=f"oB{k}")
                oBi.append(int(sel.split(".")[0]))

        fs = st.radio("First serve →", [tA or "Team A", tB or "Team B"], horizontal=True)
        fs_l = "A" if fs == (tA or "Team A") else "B"

        errs = []
        if not _uniq(oAi): errs.append(f"❌ {tA} service order must be unique")
        if not _uniq(oBi): errs.append(f"❌ {tB} service order must be unique")
        oA2 = _build_ord(list(mpA), oAi)
        oB2 = _build_ord(list(mpB), oBi)
        if not oA2 or not oB2: errs.append("❌ Invalid service order")
        for e in errs: st.error(e)

        st.markdown("")
        if st.button("▶️  START MATCH", use_container_width=True, disabled=bool(errs)):
            otp = gen_otp()
            st.session_state.otp = otp
            st.session_state.setup.update({
                "tA":tA,"tB":tB,"allA":allA,"allB":allB,
                "ordA":oAi,"ordB":oBi,"first":fs_l,"tnm":tnm,"trd":trd
            })
            st.session_state.match = new_match(
                _safe(tA,"Team A"), _safe(tB,"Team B"),
                allA_f, allB_f, list(mpA), list(mpB), oA2, oB2, fs_l,
                tnm or None, trd or None
            )
            st.session_state.setup_done = True
            st.session_state.tab = "score"
            disk_save()
            st.rerun()
    else:
        st.warning("⚠️ Select exactly 5 players per team to continue")
    st.stop()


# ═══════════════════════════════════════════════════════
#  MATCH ACTIONS
# ═══════════════════════════════════════════════════════
def cur_srv(m):
    return (m.curA if m.srv=="A" else m.curB) or "—"

def do_point(winner):
    m = st.session_state.match
    if m.over: return

    # Snapshot for undo (max 20, no nested history)
    m.history.append(_snap(m))
    if len(m.history) > 20: m.history.pop(0)

    # Score
    if winner == "A":
        m.scA += 1
        srv = m.curA
        if srv: m.ppA[srv] = m.ppA.get(srv, 0) + 1
    else:
        m.scB += 1
        srv = m.curB
        if srv: m.ppB[srv] = m.ppB.get(srv, 0) + 1

    # Service change
    if winner != m.srv:
        m.srv = winner
        if winner == "A":
            m.curA = m.ordA[m.nxtA]
            m.nxtA = _nxt(m.nxtA, PLAYERS)
        else:
            m.curB = m.ordB[m.nxtB]
            m.nxtB = _nxt(m.nxtB, PLAYERS)

    m.events.insert(0, f"▸ {m.tA if winner=='A' else m.tB}  {m.scA}–{m.scB}  srv:{cur_srv(m)}")
    if len(m.events) > 50: m.events = m.events[:50]

    # Court change check
    hit = _mhit(m.scA, m.scB, m.ms)
    if hit:
        m.ms[hit] = True
        st.toast(f"🔄 Court change! (at {hit})", icon="🔄")

    # Set win check
    if max(m.scA, m.scB) >= SET_POINTS and abs(m.scA - m.scB) >= 2:
        sw = "A" if m.scA > m.scB else "B"
        if sw=="A": m.sA+=1
        else: m.sB+=1
        m.psA.append(m.scA); m.psB.append(m.scB)
        m.events.insert(0, f"✅ Set {m.setno} → {m.tA if sw=='A' else m.tB} ({m.scA}–{m.scB})")

        # Match win
        if m.sA==2 or m.sB==2:
            m.over = True
            m.winner = "A" if m.sA==2 else "B"
            m.ended = datetime.now().strftime("%d %b %Y %H:%M")
            m.events.insert(0, f"🏆 {m.tA if m.winner=='A' else m.tB} wins!")
            st.session_state.mhistory.append({
                "id": m.mid, "date": m.started,
                "tA": m.tA, "tB": m.tB,
                "sA": m.sA, "sB": m.sB,
                "sets": list(zip(m.psA, m.psB)),
                "winner": m.tA if m.winner=="A" else m.tB,
                "tnm": m.tnm, "trd": m.trd,
                "ppA": dict(m.ppA), "ppB": dict(m.ppB),
            })
            st.session_state.match = m
            disk_save()
            st.rerun()
            return

        # Next set
        m.setno+=1; m.scA=0; m.scB=0; m.swapped=False
        m.ms={9:False,18:False,27:False}
        m.subA=3; m.subB=3; m.toA=1; m.toB=1
        m.events.insert(0, f"▶️ Set {m.setno} begins")

    st.session_state.match = m
    disk_save()
    st.rerun()

def do_undo():
    m = st.session_state.match
    if not m.history: return
    st.session_state.match = _restore(m.history.pop())
    disk_save()

def do_hand():
    m = st.session_state.match
    m.hand = "L" if m.hand=="R" else "R"
    m.events.insert(0, f"✋ Hand → {'Left' if m.hand=='L' else 'Right'}")
    st.session_state.match = m; disk_save()

def do_court():
    m = st.session_state.match
    m.swapped = not m.swapped
    m.events.insert(0, "🔄 Court sides changed")
    st.session_state.match = m; disk_save()

def do_sub(team, on, off):
    m = st.session_state.match
    if not on or not off: return
    if team=="A":
        if m.subA<=0: st.warning("No subs left for Team A"); return
        if on in m.onA: st.error("Player already on court"); return
        m.onA[m.onA.index(off)] = on
        m.ppA[on] = 0; m.subA -= 1
        m.events.insert(0, f"🔄 {m.tA}: {off} → {on}")
    else:
        if m.subB<=0: st.warning("No subs left for Team B"); return
        if on in m.onB: st.error("Player already on court"); return
        m.onB[m.onB.index(off)] = on
        m.ppB[on] = 0; m.subB -= 1
        m.events.insert(0, f"🔄 {m.tB}: {off} → {on}")
    st.session_state.match = m; disk_save()

def do_timeout(team):
    m = st.session_state.match
    if team=="A":
        if m.toA<=0: return
        m.toA-=1; m.events.insert(0, f"⏱️ Timeout: {m.tA}")
    else:
        if m.toB<=0: return
        m.toB-=1; m.events.insert(0, f"⏱️ Timeout: {m.tB}")
    st.session_state.match = m; disk_save()


match = st.session_state.match


# ═══════════════════════════════════════════════════════
#  TAB: SCORE
# ═══════════════════════════════════════════════════════
if tab == "score":
    m = match

    if m.over:
        st.markdown(f"<div class='winner-wrap'>🏆 {m.tA if m.winner=='A' else m.tB} WINS THE MATCH!</div>", unsafe_allow_html=True)

    if m.tnm:
        st.markdown(f"<div style='text-align:center;color:#5a7090;font-size:12px;margin-bottom:8px'>🏆 {m.tnm} {('· '+m.trd) if m.trd else ''}</div>", unsafe_allow_html=True)

    left, right = st.columns([2.4, 1], gap="medium")

    with left:
        # ── SCOREBOARD ──
        lt = "B" if m.swapped else "A"
        rt = "A" if m.swapped else "B"
        tn = lambda t: m.tA if t=="A" else m.tB
        sc = lambda t: m.scA if t=="A" else m.scB
        ss = lambda t: m.sA if t=="A" else m.sB

        st.markdown(f"""
        <div class='scoreboard'>
          <div style='display:flex;justify-content:space-between;align-items:flex-end;gap:10px'>
            <div style='flex:1;min-width:0'>
              <div class='t-name'>{'🟠 ' if m.srv==lt else ''}{tn(lt)}<span style='opacity:.4;font-size:11px;margin-left:6px'>(Left)</span></div>
              <div class='score-num {"hot" if m.srv==lt else ""}'>{sc(lt)}</div>
              <div class='t-sets'>Sets: {ss(lt)}</div>
            </div>
            <div style='text-align:center;padding:0 8px;opacity:.35;font-size:20px;font-weight:700;flex-shrink:0'>vs</div>
            <div style='flex:1;min-width:0;text-align:right'>
              <div class='t-name'>{'🟠 ' if m.srv==rt else ''}{tn(rt)}<span style='opacity:.4;font-size:11px;margin-left:6px'>(Right)</span></div>
              <div class='score-num {"hot" if m.srv==rt else ""}'>{sc(rt)}</div>
              <div class='t-sets'>Sets: {ss(rt)}</div>
            </div>
          </div>
          <div style='text-align:center;color:#3a5070;font-size:11px;margin-top:10px;letter-spacing:.8px'>
            SET {m.setno}/3 &nbsp;·&nbsp; TARGET {SET_POINTS} &nbsp;·&nbsp; COURT CHANGE: 9 · 18 · 27
          </div>
        </div>
        """, unsafe_allow_html=True)

        # ── SET HISTORY ──
        if m.psA:
            scols = st.columns(len(m.psA))
            for i, (a, b) in enumerate(zip(m.psA, m.psB)):
                with scols[i]:
                    st.markdown(f"<div class='set-card'><div style='font-size:10px;color:#5a7090;margin-bottom:3px'>SET {i+1}</div><div style='font-size:20px;font-weight:800'>{a}–{b}</div><div style='font-size:10px;color:#f97316'>{m.tA if a>b else m.tB}</div></div>", unsafe_allow_html=True)

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        # ── SERVE INFO ──
        with st.container(border=True):
            c1,c2,c3,c4 = st.columns(4)
            with c1: st.metric("Serving", m.tA if m.srv=="A" else m.tB)
            with c2: st.metric("Server", cur_srv(m))
            with c3: st.metric("Hand", "Right ✋" if m.hand=="R" else "Left 🤚")
            with c4:
                if st.button("🔁 Hand", key="hand_btn", use_container_width=True): do_hand(); st.rerun()
            c5,c6,c7 = st.columns(3)
            with c5:
                if st.button("🔄 Court", key="crt_btn", use_container_width=True): do_court(); st.rerun()
            with c6:
                if st.button("↩️ Undo", key="undo_btn", use_container_width=True, disabled=not m.history): do_undo(); st.rerun()
            with c7:
                ms_str = " ".join([f"{p}{'✅' if m.ms.get(p) else '⏳'}" for p in COURT_CHG])
                st.caption(ms_str)

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        # ── POINT BUTTONS (big, mobile-friendly) ──
        pb1, pb2 = st.columns(2)
        with pb1:
            st.markdown("<div class='pbig'>", unsafe_allow_html=True)
            if st.button(f"＋ {m.tA}", key="ptA", use_container_width=True, disabled=m.over):
                do_point("A")
            st.markdown("</div>", unsafe_allow_html=True)
        with pb2:
            st.markdown("<div class='pbig pbig-b'>", unsafe_allow_html=True)
            if st.button(f"＋ {m.tB}", key="ptB", use_container_width=True, disabled=m.over):
                do_point("B")
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        # ── SUBS & TIMEOUTS ──
        with st.container(border=True):
            st.markdown("<div style='font-size:12px;font-weight:700;opacity:.6;margin-bottom:10px;letter-spacing:.5px'>SUBSTITUTIONS & TIMEOUTS</div>", unsafe_allow_html=True)
            sc1, sc2 = st.columns(2)
            for team, col in [("A", sc1), ("B", sc2)]:
                tname  = m.tA if team=="A" else m.tB
                subs   = m.subA if team=="A" else m.subB
                tos    = m.toA  if team=="A" else m.toB
                p_on   = m.onA  if team=="A" else m.onB
                all_p  = m.allA if team=="A" else m.allB
                with col:
                    sb_c = "b-g" if subs>0 else "b-r"
                    to_c = "b-b" if tos>0  else "b-r"
                    st.markdown(f"**{tname}** &nbsp;<span class='badge {sb_c}'>Subs {subs}</span> <span class='badge {to_c}'>T/O {tos}</span>", unsafe_allow_html=True)
                    bench = [p for p in all_p if p and p not in p_on]
                    if subs > 0 and bench:
                        on  = st.selectbox("In ▲", bench, key=f"on{team}")
                        off = st.selectbox("Out ▼", p_on,  key=f"off{team}")
                        if st.button("Substitute", key=f"sub{team}", use_container_width=True):
                            do_sub(team, on, off); st.rerun()
                    else:
                        st.caption("No subs available" if subs==0 else "No bench players")
                    if tos > 0:
                        if st.button("⏱️ Timeout", key=f"to{team}_s{m.setno}", use_container_width=True):
                            do_timeout(team); st.rerun()

    with right:
        # ── SERVICE ORDER ──
        st.markdown("<div style='font-size:11px;font-weight:700;opacity:.5;letter-spacing:.8px;margin-bottom:6px'>SERVICE ORDER</div>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown(f"<div style='font-weight:700;margin-bottom:6px'>{m.tA}</div>", unsafe_allow_html=True)
            for i, p in enumerate(m.ordA):
                active = m.srv=="A" and m.curA==p
                st.markdown(f"<div style='font-size:12px;padding:2px 0;{'color:#f97316;font-weight:700' if active else 'color:#5a7090'}'>{'🟠' if active else str(i+1)+'.'} {p}</div>", unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown(f"<div style='font-weight:700;margin-bottom:6px'>{m.tB}</div>", unsafe_allow_html=True)
            for i, p in enumerate(m.ordB):
                active = m.srv=="B" and m.curB==p
                st.markdown(f"<div style='font-size:12px;padding:2px 0;{'color:#f97316;font-weight:700' if active else 'color:#5a7090'}'>{'🟠' if active else str(i+1)+'.'} {p}</div>", unsafe_allow_html=True)

        # ── ON COURT ──
        st.markdown("<div style='font-size:11px;font-weight:700;opacity:.5;letter-spacing:.8px;margin:10px 0 6px'>ON COURT</div>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown(f"<div style='font-size:12px;margin-bottom:4px'><b>{m.tA}</b></div><div style='font-size:11px;color:#5a7090'>{', '.join(m.onA)}</div>", unsafe_allow_html=True)
            st.markdown(f"<div style='font-size:12px;margin:8px 0 4px'><b>{m.tB}</b></div><div style='font-size:11px;color:#5a7090'>{', '.join(m.onB)}</div>", unsafe_allow_html=True)

        # ── EVENTS ──
        st.markdown("<div style='font-size:11px;font-weight:700;opacity:.5;letter-spacing:.8px;margin:10px 0 6px'>LIVE EVENTS</div>", unsafe_allow_html=True)
        with st.container(border=True):
            for e in m.events[:18]:
                st.markdown(f"<div class='ev'>{e}</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════
#  TAB: STATS
# ═══════════════════════════════════════════════════════
elif tab == "stats":
    m = match
    st.markdown("<div style='font-family:Bebas Neue,sans-serif;font-size:26px;letter-spacing:2px;margin-bottom:14px'>MATCH STATISTICS</div>", unsafe_allow_html=True)

    total = m.scA + m.scB + sum(m.psA) + sum(m.psB)
    c1,c2,c3,c4 = st.columns(4)
    for col, val, lbl in [(c1,f"Set {m.setno}","Current Set"),(c2,f"{m.sA}–{m.sB}","Sets"),(c3,f"{m.scA}–{m.scB}","Score"),(c4,total,"Total Points")]:
        with col:
            st.markdown(f"<div class='sbox'><div class='sbox-n'>{val}</div><div class='sbox-l'>{lbl}</div></div>", unsafe_allow_html=True)

    if m.psA:
        st.markdown("### 📈 Set Breakdown")
        hcols = st.columns(len(m.psA)+1)
        with hcols[0]:
            st.markdown("**Team**"); st.markdown(m.tA); st.markdown(m.tB)
        for i,(a,b) in enumerate(zip(m.psA,m.psB)):
            with hcols[i+1]:
                st.markdown(f"**Set {i+1}**")
                st.markdown(f"{'🏆 ' if a>b else ''}{a}")
                st.markdown(f"{'🏆 ' if b>a else ''}{b}")

    st.markdown("### 🏅 Points by Player")
    pc1,pc2 = st.columns(2)
    with pc1:
        st.markdown(f"**{m.tA}**")
        for p,pts in sorted(m.ppA.items(),key=lambda x:-x[1]):
            st.markdown(f"{p}: **{pts}**")
            st.progress(min(pts,SET_POINTS)/SET_POINTS)
    with pc2:
        st.markdown(f"**{m.tB}**")
        for p,pts in sorted(m.ppB.items(),key=lambda x:-x[1]):
            st.markdown(f"{p}: **{pts}**")
            st.progress(min(pts,SET_POINTS)/SET_POINTS)

    c1,c2,c3,c4 = st.columns(4)
    with c1: st.metric(f"{m.tA} Subs Used", 3-m.subA)
    with c2: st.metric(f"{m.tB} Subs Used", 3-m.subB)
    with c3: st.metric(f"{m.tA} T/O Used", 1-m.toA)
    with c4: st.metric(f"{m.tB} T/O Used", 1-m.toB)

    with st.expander("🧾 Full Event Log"):
        for e in m.events:
            st.markdown(f"<div style='font-size:12px;padding:4px 0;border-bottom:1px solid rgba(255,255,255,.04)'>{e}</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════
#  TAB: TOURNAMENT
# ═══════════════════════════════════════════════════════
elif tab == "tournament":
    st.markdown("<div style='font-family:Bebas Neue,sans-serif;font-size:26px;letter-spacing:2px;margin-bottom:14px'>TOURNAMENT BRACKET</div>", unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("**Create New Bracket**")
        tn2 = st.text_input("Tournament Name", placeholder="e.g. District Championship", key="tn2")
        ntm = st.selectbox("Teams", [4,8,16], key="ntm")
        tcols = st.columns(2)
        tnames = []
        for i in range(ntm):
            with tcols[i%2]:
                tv = st.text_input(f"Team {i+1}", placeholder=f"Team {i+1}", key=f"tnm{i}")
                tnames.append(tv.strip() or f"Team {i+1}")
        if st.button("🎯 Generate Bracket", use_container_width=True):
            import random as rnd
            sh = tnames[:]
            rnd.shuffle(sh)
            br = [{"r":"Round 1","tA":sh[i],"tB":sh[i+1],"w":None} for i in range(0,len(sh)-1,2)]
            st.session_state.t_bracket = br
            st.session_state.t_info = {"name":tn2,"teams":tnames}
            disk_save(); st.rerun()

    if st.session_state.t_bracket:
        ti = st.session_state.t_info
        st.markdown(f"### 🎯 {ti.get('name','Tournament')}")
        for i,mb in enumerate(st.session_state.t_bracket):
            with st.container(border=True):
                c1,c2,c3 = st.columns([2,.4,2])
                with c1: st.markdown(f"**{mb['tA']}**")
                with c2: st.markdown("<div style='text-align:center;opacity:.3;font-size:14px'>vs</div>", unsafe_allow_html=True)
                with c3: st.markdown(f"**{mb['tB']}**")
                if not mb["w"]:
                    w = st.radio("Winner", [mb["tA"],mb["tB"]], key=f"bw{i}", horizontal=True)
                    if st.button("✅ Confirm", key=f"bc{i}"):
                        st.session_state.t_bracket[i]["w"] = w
                        disk_save(); st.rerun()
                else:
                    st.markdown(f"<span class='badge b-gold'>🏆 {mb['w']}</span>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════
#  TAB: HISTORY
# ═══════════════════════════════════════════════════════
elif tab == "history":
    st.markdown("<div style='font-family:Bebas Neue,sans-serif;font-size:26px;letter-spacing:2px;margin-bottom:14px'>MATCH HISTORY</div>", unsafe_allow_html=True)
    hist = st.session_state.mhistory

    if not hist:
        st.info("No completed matches yet.")
    else:
        st.markdown(f"**{len(hist)} match(es) recorded**")
        for h in reversed(hist):
            with st.container(border=True):
                c1,c2 = st.columns([3,1])
                with c1:
                    st.markdown(f"### {h['tA']} vs {h['tB']}")
                    if h.get("tnm"): st.caption(f"🏆 {h['tnm']} {h.get('trd','')}")
                    st.caption(f"📅 {h['date']}")
                    sets_str = " · ".join([f"Set {j+1}: {a}–{b}" for j,(a,b) in enumerate(h.get("sets",[]))])
                    st.markdown(f"Sets: **{h['sA']}–{h['sB']}** &nbsp; {sets_str}")
                with c2:
                    st.markdown(f"<div class='winner-wrap' style='font-size:14px;padding:12px'>🏆<br>{h['winner']}</div>", unsafe_allow_html=True)

        st.markdown("")
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.mhistory = []
            disk_save(); st.rerun()


# ═══════════════════════════════════════════════════════
#  TAB: ADMIN
# ═══════════════════════════════════════════════════════
elif tab == "admin":
    st.markdown("<div style='font-family:Bebas Neue,sans-serif;font-size:26px;letter-spacing:2px;margin-bottom:14px'>ADMIN PANEL</div>", unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### 📊 Match Status")
        if st.session_state.setup_done and match:
            m = match
            c1,c2,c3 = st.columns(3)
            with c1: st.metric("Match", f"{m.tA} vs {m.tB}")
            with c2: st.metric("Set", f"{m.setno}/3")
            with c3: st.metric("Score", f"{m.scA}–{m.scB}")
        else:
            st.info("No active match.")

    with st.container(border=True):
        st.markdown("### 💾 Data")
        if st.session_state.mhistory:
            export = {
                "history": st.session_state.mhistory,
                "tournament": st.session_state.t_bracket,
                "t_info": st.session_state.t_info,
                "exported": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            st.download_button(
                "⬇️ Export All Data (JSON)",
                data=json.dumps(export, indent=2),
                file_name=f"ballbadminton_{datetime.now().strftime('%Y%m%d')}.json",
                mime="application/json",
                use_container_width=True
            )
        else:
            st.caption("No match history to export yet.")

    with st.container(border=True):
        st.markdown("### ℹ️ App Info")
        st.markdown("""
        - **Data:** Saved automatically to `bb_save.json` after every point
        - **Undo:** Up to 20 moves per match  
        - **Sets:** Best of 3, target 35 points, lead by 2
        - **Court change:** Auto-alert at 9, 18, 27
        - **Subs:** 3 per set per team · **Timeouts:** 1 per set per team
        """)
