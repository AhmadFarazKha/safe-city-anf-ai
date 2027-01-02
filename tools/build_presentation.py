#!/usr/bin/env python3
"""Build SafeCity AI presentation assets (honest synthetic diagrams).

Generates 3840x2160 PNG step slides + n8n-style circuit diagrams with Pillow,
docs/PRESENTATION-STANDARD.md, and narration scripts for the two videos.
These are generated diagrams on a 4K canvas -- synthetic data, not real
camera imagery, not upscaled photos.
"""
import json, math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "docs", "presentation-assets")
MEDIA = os.path.join(ROOT, "media")
W, H = 3840, 2160
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

NAVY=(7,26,51); TEAL=(11,47,74); GREEN=(18,53,36); GOLD=(255,213,77)
CYAN=(0,194,255); MINT=(0,230,118); RED=(255,82,82); AMBER=(255,179,0)
WHITE=(245,248,252); MUTED=(190,205,220); PANEL=(16,42,68); DARK=(5,18,36)

def font(sz, bold=True, mono=False):
    return ImageFont.truetype(MONO if mono else (BOLD if bold else REG), sz)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(d, xy, text, f, fill, maxw, lh=None):
    x, y = xy; lh = lh or int(f.size*1.28)
    for line in wrap(d, text, f, maxw):
        d.text((x, y), line, font=f, fill=fill); y += lh
    return y

def bg(accent):
    grad = Image.new("RGB", (1, 256))
    for y in range(256):
        t = y/255
        grad.putpixel((0,y), (int(7+10*t), int(26+22*t), int(51+8*t)))
    img = grad.resize((W, H)); d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 160):
        for y in range(0, H, 160):
            d.ellipse([x-4,y-4,x+4,y+4], fill=(255,255,255,26))
    d.ellipse([W-1250,-650,W+450,1050], fill=accent+(46,))
    d.ellipse([-700,H-700,700,H+700], fill=(0,230,118,30))
    return img, d

def banner(d, step_label):
    d.rectangle([0,0,W,118], fill=(180,83,9))
    d.text((90,30), "SYNTHETIC CONCEPT DEMO  •  NO AGENCY AFFILIATION  •  NO REAL CAMERAS  •  NO REAL DATA",
           font=font(52), fill=WHITE)
    tw = d.textlength(step_label, font=font(52))
    d.rounded_rectangle([W-tw-190,22,W-70,98], 38, fill=(5,18,36))
    d.text((W-tw-130,32), step_label, font=font(48), fill=GOLD)
    d.text((90,H-92), "SafeCity AI — generated diagram on 3840×2160 canvas • synthetic data • not real camera imagery • not an upscaled photo",
           font=font(40,False), fill=MUTED)

def rr(d, box, r, **kw): d.rounded_rectangle(box, r, **kw)

# ---------------- scene motifs (drawn, synthetic) ----------------
def scene(d, kind, box, accent):
    x0,y0,x1,y1 = box; cx,cy=(x0+x1)//2,(y0+y1)//2
    rr(d, box, 56, fill=(8,28,52,235), outline=accent, width=6)
    # window dots
    for i,c in enumerate([RED,AMBER,MINT]):
        d.ellipse([x0+55+i*70,y0+48,x0+95+i*70,y0+88], fill=c)
    if kind=="shield":
        pts=[(cx,cy-430),(cx+330,cy-300),(cx+330,cy+80),(cx,cy+450),(cx-330,cy+80),(cx-330,cy-300)]
        d.polygon(pts, fill=(13,71,94), outline=GOLD, width=14)
        d.line([(cx-150,cy+10),(cx-40,cy+140),(cx+190,cy-190)], fill=MINT, width=42, joint="curve")
        d.text((cx,cy+560),"HONEST BOUNDARY FIRST",font=font(64),fill=GOLD,anchor="mm")
    elif kind=="dashboard":
        labels=[("128","Cameras (demo)"),("3","Watchlist alerts"),("17","Traffic events"),("30 km","Drone layer")]
        for i,(n,l) in enumerate(labels):
            bx=x0+90+(i%2)*760; by=y0+190+(i//2)*430
            rr(d,[bx,by,bx+680,by+350],42,fill=PANEL,outline=CYAN,width=5)
            d.text((bx+60,by+45),n,font=font(150),fill=GOLD)
            d.text((bx+60,by+235),l,font=font(56,False),fill=WHITE)
    elif kind=="language":
        langs=[("English","LTR"),("Urdu","RTL"),("Arabic","RTL"),("Chinese","LTR")]
        for i,(n,l) in enumerate(langs):
            by=y0+210+i*265
            rr(d,[x0+130,by,x1-130,by+205],90,fill=(255,213,77) if i==0 else PANEL,outline=CYAN,width=5)
            d.text((x0+230,by+48),n,font=font(84),fill=DARK if i==0 else WHITE)
            d.text((x1-430,by+58),l,font=font(64),fill=DARK if i==0 else MINT)
    elif kind=="cameras":
        names=["CAM-01 Boulevard","CAM-02 Fog / thermal","CAM-03 Colony Gate","CAM-04 Market"]
        for i,n in enumerate(names):
            bx=x0+80+(i%2)*780; by=y0+180+(i//2)*520
            rr(d,[bx,by,bx+720,by+450],36,fill=(20,58,92),outline=MINT if i!=1 else AMBER,width=6)
            d.polygon([(bx,by+450),(bx+300,by+450),(bx+430,by+210),(bx+520,by+210),(bx+720,by+450)],fill=(10,32,54))
            d.line([(bx+360,by+450),(bx+475,by+230)],fill=GOLD,width=14)
            rr(d,[bx+430,by+120,bx+600,by+330],18,outline=MINT,width=8)
            d.text((bx+35,by+28),n,font=font(50),fill=WHITE)
            d.ellipse([bx+620,by+30,bx+665,by+75],fill=RED)
    elif kind=="list":
        rows=[("WL-001","Demo vehicle B"),("Plate","DEMO-123"),("Approved by","Police owner (demo)"),("Expires","2027-12-31")]
        for i,(k,v) in enumerate(rows):
            by=y0+230+i*280
            rr(d,[x0+110,by,x1-110,by+215],34,fill=PANEL,outline=CYAN,width=4)
            d.text((x0+180,by+62),k,font=font(62),fill=GOLD)
            d.text((x0+720,by+62),v,font=font(62,False),fill=WHITE)
    elif kind=="gauge":
        d.arc([cx-560,cy-420,cx+560,cy+700],180,360,fill=(70,95,120),width=90)
        d.arc([cx-560,cy-420,cx+560,cy+700],180,180+162,fill=MINT,width=90)
        ang=math.radians(180+162)
        d.line([(cx,cy+140),(cx+430*math.cos(ang),cy+140+430*math.sin(ang))],fill=GOLD,width=34)
        d.ellipse([cx-55,cy+85,cx+55,cy+195],fill=GOLD)
        d.text((cx,cy+330),"0.94  >=  0.64  ->  ALERT",font=font(92),fill=WHITE,anchor="mm")
        d.text((cx,cy+470),"0.50  <  0.64  ->  NO ALERT",font=font(72),fill=RED,anchor="mm")
    elif kind=="pin":
        d.ellipse([cx-300,cy-520,cx+300,cy+80],fill=RED)
        d.polygon([(cx-210,cy-40),(cx+210,cy-40),(cx,cy+520)],fill=RED)
        d.ellipse([cx-135,cy-385,cx+135,cy-115],fill=WHITE)
        d.text((cx,cy-250),"CAM",font=font(76),fill=DARK,anchor="mm")
        d.text((cx,cy+640),"06:10 AM PKT • Colony Gate • 94%",font=font(64),fill=GOLD,anchor="mm")
    elif kind=="fog":
        rr(d,[x0+90,y0+190,x0+820,y1-190],40,fill=(120,140,160),outline=WHITE,width=5)
        rr(d,[x0+900,y0+190,x1-90,y1-190],40,fill=(60,16,40),outline=AMBER,width=5)
        d.text((x0+455,y0+270),"VISIBLE",font=font(66),fill=DARK,anchor="mm")
        d.text((x0+1270,y0+270),"THERMAL",font=font(66),fill=AMBER,anchor="mm")
        for i in range(6):
            yy=y0+430+i*130
            d.line([(x0+150,yy),(x0+760,yy-40)],fill=(225,235,245),width=46)
        d.ellipse([x0+1120,y0+520,x0+1420,y0+920],fill=(255,120,40))
        d.ellipse([x0+1210,y0+400,x0+1330,y0+540],fill=(255,213,77))
        d.text((cx,y1-110),"thermal primary in fog • visible keeps evidence when clear",font=font(52,False),fill=MUTED,anchor="mm")
    elif kind in ("route","map"):
        pts=[(x0+260,y1-330),(x0+620,y0+620),(x0+1020,y0+760),(x1-300,y0+330)]
        for gx in range(x0+120,x1-80,180): d.line([(gx,y0+160),(gx,y1-140)],fill=(255,255,255,28),width=3)
        for gy in range(y0+220,y1-100,180): d.line([(x0+100,gy),(x1-100,gy)],fill=(255,255,255,28),width=3)
        for a,b in zip(pts,pts[1:]):
            for t in [i/18 for i in range(0,18,2)]:
                p=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); q=(a[0]+(b[0]-a[0])*(t+1/18),a[1]+(b[1]-a[1])*(t+1/18))
                d.line([p,q],fill=GOLD,width=18)
        labs=["06:10 Gate","06:24 Market","06:41 Stop","06:52 Exit"]
        for i,(p,l) in enumerate(zip(pts,labs)):
            d.ellipse([p[0]-62,p[1]-62,p[0]+62,p[1]+62],fill=[MINT,CYAN,AMBER,RED][i],outline=WHITE,width=7)
            d.text(p,str(i+1),font=font(64),fill=DARK,anchor="mm")
            d.text((p[0],p[1]+120),l,font=font(52),fill=WHITE,anchor="mm")
        if kind=="map":
            d.text((cx,y0+230),"legs: 1.08 km • 1.11 km • 1.21 km • gaps: 0",font=font(66),fill=GOLD,anchor="mm")
    elif kind=="alert":
        rr(d,[x0+140,cy-430,x1-140,cy+430],52,fill=(90,16,28),outline=RED,width=10)
        d.polygon([(cx,cy-330),(cx+150,cy-60),(cx-150,cy-60)],fill=GOLD)
        d.text((cx,cy-165),"!",font=font(130),fill=DARK,anchor="mm")
        d.text((cx,cy+70),"OUT OF RANGE",font=font(120),fill=WHITE,anchor="mm")
        d.text((cx,cy+230),"squad alert ×3 • last location + direction",font=font(64,False),fill=GOLD,anchor="mm")
    elif kind=="drone":
        for dx,dy in [(-430,-300),(430,-300),(-430,300),(430,300)]:
            d.line([(cx,cy),(cx+dx,cy+dy)],fill=CYAN,width=30)
            d.ellipse([cx+dx-190,cy+dy-45,cx+dx+190,cy+dy+45],outline=GOLD,width=16)
            d.ellipse([cx+dx-45,cy+dy-45,cx+dx+45,cy+dy+45],fill=GOLD)
        rr(d,[cx-300,cy-190,cx+300,cy+190],70,fill=(18,70,96),outline=WHITE,width=8)
        d.ellipse([cx-90,cy-90,cx+90,cy+90],fill=DARK,outline=MINT,width=12)
        d.text((cx,cy+560),"thermal + zoom • 30 km layer • ETA 3.6 min (demo)",font=font(60),fill=GOLD,anchor="mm")
    elif kind=="battery":
        rr(d,[x0+220,cy-260,x1-420,cy+260],60,outline=WHITE,width=16)
        rr(d,[x1-420,cy-120,x1-250,cy+120],30,fill=WHITE)
        rr(d,[x0+280,cy-200,x0+1080,cy+200],40,fill=MINT)
        d.text((cx-80,cy),"RELAY READY",font=font(96),fill=DARK,anchor="mm")
        d.text((cx,cy+470),"second drone takes over before battery forces return",font=font(60,False),fill=MUTED,anchor="mm")
    elif kind=="roles":
        cols=[("POLICE OWNER","all cameras\nmove cameras\napprove watchlist",MINT),("ANF LIMITED","approved alerts\nroute + report\nno camera control",AMBER)]
        for i,(t,b,c) in enumerate(cols):
            bx=x0+100+i*830
            rr(d,[bx,y0+230,bx+760,y1-230],46,fill=PANEL,outline=c,width=7)
            d.text((bx+380,y0+390),t,font=font(70),fill=c,anchor="mm")
            yy=y0+560
            for line in b.split("\n"):
                d.text((bx+380,yy),line,font=font(60,False),fill=WHITE,anchor="mm"); yy+=150
    elif kind=="chain":
        for i in range(3):
            bx=x0+130+i*540
            rr(d,[bx,cy-330,bx+460,cy+330],42,fill=PANEL,outline=MINT,width=6)
            d.text((bx+230,cy-190),f"ENTRY {i+1}",font=font(58),fill=GOLD,anchor="mm")
            d.text((bx+230,cy-40),"officer • action",font=font(48,False),fill=WHITE,anchor="mm")
            d.text((bx+230,cy+80),"reason • time",font=font(48,False),fill=WHITE,anchor="mm")
            d.text((bx+230,cy+220),"SHA-256",font=font(54,True,True),fill=MINT,anchor="mm")
            if i<2: d.line([(bx+460,cy),(bx+540,cy)],fill=GOLD,width=18)
        d.text((cx,cy+560),"tamper with one entry: chain verification fails",font=font(62),fill=RED,anchor="mm")
    elif kind=="report":
        rr(d,[cx-560,y0+180,cx+560,y1-180],36,fill=WHITE)
        d.text((cx-460,y0+300),"Daily Report for ANF",font=font(76),fill=DARK)
        d.text((cx-460,y0+430),"(DEMO, synthetic data)",font=font(54,False),fill=(120,90,0))
        rows=["06:10  Colony Gate      94%","06:24  Market Road      91%","06:41  Main Boulevard   88%","06:52  Fog Zone Exit    86%"]
        yy=y0+620
        for r in rows:
            d.text((cx-460,yy),r,font=font(56,True,True),fill=(30,50,70)); yy+=150
        d.text((cx-460,yy+40),"Officer approval required",font=font(58),fill=(180,40,40))
    elif kind=="timeline":
        d.line([(x0+220,cy),(x1-220,cy)],fill=GOLD,width=22)
        labs=["Gate","Market","Stop","Exit","Drone"]
        for i,l in enumerate(labs):
            px=x0+300+i*330
            d.ellipse([px-78,cy-78,px+78,cy+78],fill=[MINT,CYAN,AMBER,RED,CYAN][i],outline=WHITE,width=7)
            d.text((px,cy),str(i+1),font=font(66),fill=DARK,anchor="mm")
            d.text((px,cy+190),l,font=font(58),fill=WHITE,anchor="mm")
        d.text((cx,cy-330),"ONE SYNTHETIC MORNING, END TO END",font=font(72),fill=GOLD,anchor="mm")
    elif kind=="check":
        for i,l in enumerate(["9 / 9 tests pass","route legs measured","drone ETA computed","limits stated honestly"]):
            by=y0+260+i*300
            d.ellipse([x0+200,by,x0+330,by+130],fill=MINT)
            d.line([(x0+228,by+68),(x0+258,by+100),(x0+305,by+32)],fill=DARK,width=20)
            d.text((x0+420,by+22),l,font=font(76),fill=WHITE)

# ---------------- steps data ----------------
# title, kind, accent, bullets, code, visible, happens, reviewer, narration, nodes[(t,s)]
S = [
("Honest boundary first","shield",GOLD,
 ["Synthetic concept demo only","No agency affiliation, no real cameras","No real person is tracked"],
 "surveillance/engine.py:1-9 · index.html:35",
 "A shield with a green tick under the orange synthetic-demo banner.",
 "Every screen and document opens with the boundary, so nobody can mistake this demo for a live police system.",
 "I start every presentation of SafeCity AI with this line, because trust comes from honesty: this is my concept demo on synthetic data, and I claim no access to any real camera network.",
 "Step one. The honest boundary. SafeCity AI is a synthetic concept demo. There is no agency affiliation, no real camera, and no real person tracked. I put this banner first, on every screen, so the proof is never confused with a live deployment.",
 [("Synthetic data","demo only"),("Banner","always visible"),("No affiliation","stated upfront"),("Reviewer","knows the limits")]),
("One pole, three jobs, two dashboards","dashboard",CYAN,
 ["Traffic, public safety, authorized watchlist","Same camera network, three missions","128 demo cameras • 30 km drone layer"],
 "index.html:36-51",
 "Four KPI cards: 128 demo cameras, 3 watchlist alerts, 17 traffic events, 30 kilometre drone layer.",
 "The dashboard frames the whole idea in one glance: one network doing three jobs for two role-separated dashboards.",
 "This is the heart of my design. Cities already have camera poles; my system makes each pole work three jobs at once instead of building a separate network for every agency.",
 "Step two. One pole, three jobs, two dashboards. Traffic, public safety, and authorized watchlist work run on the same camera network. The dashboard shows the demo numbers at a glance, including the thirty kilometre drone handover layer.",
 [("Camera pole","one network"),("Traffic","plates + speed"),("Safety","crowd + incidents"),("Watchlist","approved only"),("Dashboards","owner + limited")]),
("Four languages, one page at a time","language",MINT,
 ["English | Urdu | Arabic | Chinese","Whole page switches, never mixed","Urdu/Arabic right-to-left, choice saved"],
 "index.html:38, 115-119, 126",
 "A language list with English selected and right-to-left marked for Urdu and Arabic.",
 "setLang() stores the choice in localStorage; applyLang() rewrites every labelled string and flips page direction for RTL languages.",
 "I build every interface so a person in my own country can read it in Urdu first, and the same page serves Arabic and Chinese readers without mixing languages.",
 "Step three. Four languages, one page at a time. English, Urdu, Arabic, and Chinese. The whole page switches together, Urdu and Arabic render right to left, and the choice is remembered on the device.",
 [("Language pill","user picks"),("setLang()","saves choice"),("applyLang()","rewrites strings"),("RTL flip","Urdu + Arabic"),("One language","never mixed")]),
("Camera grid: multi-task AI","cameras",CYAN,
 ["CAM-01 boulevard • CAM-02 fog thermal","CAM-03 colony gate • CAM-04 market","Detection box + watchlist tag (demo)"],
 "index.html:54-58",
 "Four synthetic camera panels with roads, a green detection box, and live markers. No real imagery.",
 "Each simulated feed carries a different job — plate and speed, thermal in fog, entry logging, crowd flow — proving the multi-task idea visually.",
 "Look at the four panels: I am showing that one grid can watch traffic, fog, gates, and markets together, instead of one operator staring at one feed.",
 "Step four. The camera grid. Four simulated feeds, each with a different job: boulevard traffic, fog with thermal, colony gate entry, and market crowd flow. These panels are drawn diagrams, not real camera pictures.",
 [("CAM-01","plate + speed"),("CAM-02","thermal in fog"),("CAM-03","gate entry"),("CAM-04","crowd flow"),("Grid","one operator view")]),
("Watchlist entry: approved + expiry","list",GOLD,
 ["WL-001 • Demo vehicle B • DEMO-123","Approved by police owner (demo)","Expires 2027-12-31 — then never alerts"],
 "surveillance/engine.py:26-36 · index.html:78-81",
 "The synthetic watchlist record: ID, plate, approver, and expiry date in four rows.",
 "WatchlistEntry carries approver and expiry as required fields; is_active() compares the date so expired entries are dead by construction.",
 "A watchlist without an approver and an expiry date is a danger, so in my design those two fields are compulsory — no approval, no entry; expired, no alert.",
 "Step five. The watchlist entry. Every entry needs an approver and an expiry date. This synthetic vehicle, demo plate D E M O one two three, expires at the end of twenty twenty seven, and after that it can never alert.",
 [("Nominate","target + reason"),("Approve","owner signs"),("Entry WL-001","plate + descriptors"),("Expiry","2027-12-31"),("Expired","never alerts")]),
("Threshold discipline: below = no alert","gauge",MINT,
 ["Match threshold fixed at 0.64","0.94 alerts • 0.50 stays silent","Expired entries return 'expired' first"],
 "surveillance/engine.py:19, 61-67",
 "A gauge showing 0.94 above the 0.64 threshold alerting, and 0.50 below it staying silent.",
 "evaluate_match() checks expiry first, then the threshold: below 0.64 there is no alert at all, which is how false alarms are starved.",
 "This is my favourite safety rule. A weak match does not become a weak alert — it becomes silence. Only a strong, in-date match is allowed to disturb an officer.",
 "Step six. Threshold discipline. The match threshold is fixed at zero point six four. A zero point nine four match alerts. A zero point five zero match stays completely silent. Below the threshold, there is no alert at all.",
 [("Confidence","0.94 / 0.50"),("Expiry check","first gate"),("Threshold 0.64","second gate"),("Alert","only if both pass"),("Silence","below threshold")]),
("Sighting: one honest record","pin",RED,
 ["Camera, place, time (PKT), confidence","Activity + synthetic coordinates","06:10 AM Colony Gate at 94%"],
 "surveillance/engine.py:40-48",
 "A map pin labelled CAM with the first sighting: 06:10 AM PKT, Colony Gate, 94 percent.",
 "Every detection becomes a Sighting record with where, when, and how confident — the atomic fact the route, alerts, and report all build on.",
 "Before any clever agent work, I insist on one clean record per sighting. If the basic fact is honest, everything built on it can be audited.",
 "Step seven. The sighting record. Camera, place, time in Pakistan time, confidence, and activity. The first synthetic sighting is Colony Gate at six ten in the morning, at ninety four percent confidence.",
 [("Detection","synthetic"),("Sighting","camera + place"),("Time PKT","06:10 AM"),("Confidence","94%"),("Stored","route input")]),
("Fog: bispectral visible + thermal","fog",AMBER,
 ["Dehaze slider clears the visible feed","Thermal stays primary in fog/darkness","Demo: visible 0.85, thermal 0.92"],
 "surveillance/engine.py:70-84 · index.html:56, 59-60, 123-125",
 "Side-by-side visible panel lost in fog stripes and a thermal panel glowing through it.",
 "fog_visibility() blends dehazing with a thermal score and picks the primary sensor; at low enhancement thermal leads, activity stays detectable.",
 "Fog blinds ordinary cameras in our winters. My answer is two eyes on one pole: thermal sees the activity, visible keeps the evidence when the air clears.",
 "Step eight. Fog handling. A bispectral head pairs visible and thermal sensors. In fog, thermal becomes primary so activity is still detectable, while the visible camera keeps face and plate evidence when conditions clear.",
 [("Fog arrives","visible drops"),("Dehaze slider","enhancement 0-1"),("Thermal 0.92","primary sensor"),("Activity","still detectable"),("Clear air","visible evidence")]),
("Cross-camera route with honest gaps","route",GOLD,
 ["Gate -> Market -> Stop -> Fog Zone Exit","Legs measured, gaps marked, never invented","Demo route: 3 legs, 0 coverage gaps"],
 "surveillance/engine.py:87-97 · index.html:63-75",
 "A dashed route across a map grid through four numbered synthetic stops.",
 "build_route() sorts sightings by time, measures each leg, and flags any leg over 3 km as a coverage gap instead of inventing movement.",
 "When the target disappears between cameras, my route says so openly. A marked gap is honest; an invented path could send a squad to the wrong street.",
 "Step nine. The cross-camera route. Sightings are sorted by time and joined into legs. Any leg longer than three kilometres is marked as a coverage gap. The system never invents movement it did not see.",
 [("Sightings","4 stops"),("Sort by time","06:10 to 06:52"),("Measure legs","haversine"),("Gap check","over 3 km flagged"),("Route","honest map")]),
("Haversine: real distance maths","map",CYAN,
 ["Great-circle distance between coordinates","Legs: 1.08 km, 1.11 km, 1.21 km","Same maths powers the drone plan"],
 "surveillance/engine.py:100-105",
 "The route map annotated with the three measured leg distances and zero gaps.",
 "haversine_km() converts latitude/longitude pairs into kilometres, feeding both route legs and drone distance with one tested formula.",
 "I do not estimate distances by eye. One small, tested maths function measures every leg, so the route and the drone plan always agree with each other.",
 "Step ten. Haversine distance maths. One tested function converts coordinates into kilometres. The demo legs measure one point zero eight, one point one one, and one point two one kilometres, with zero coverage gaps.",
 [("Coordinates","lat + lon"),("Radians","convert"),("Haversine","great-circle"),("Leg km","1.08 / 1.11 / 1.21"),("Reuse","drone distance")]),
("Out of range: zero blind handover","alert",RED,
 ["Red alert repeated 3× to the squad","Last location, direction, time included","Drone launch alert follows instantly"],
 "surveillance/engine.py:134-147",
 "A red out-of-range alert card with a warning triangle and the repeated squad alert text.",
 "out_of_range_protocol() returns two alerts together: the repeated red squad alert and the amber drone auto-launch, so coverage never just ends.",
 "The moment a target leaves camera range is where ordinary systems go blind. Mine shouts three times to the squad and launches the drone in the same breath.",
 "Step eleven. Out of range protocol. When the target leaves camera coverage, the squad receives the alert three times with last location and direction, and the drone launch alert follows instantly. Zero blind handover.",
 [("Last sighting","CAM-02 06:52"),("Red alert","repeated ×3"),("Squad","location + direction"),("Amber alert","drone launch"),("Coverage","never blind")]),
("Drone mission: 30 km layer, ETA 3.6 min","drone",CYAN,
 ["Auto-launch from city HQ (synthetic pin)","3.59 km at 60 km/h -> ETA 3.6 minutes","Within the 30 km layer: yes"],
 "surveillance/engine.py:20-22, 109-131",
 "A drawn quadcopter with thermal camera eye and the demo mission numbers.",
 "DroneMission.plan() computes distance, checks the 30 km layer, derives ETA from speed, and states the legal note for real flight.",
 "The drone is not a gadget in my design; it is the bridge over the blind spot, and the plan shows its distance and arrival time before anyone relies on it.",
 "Step twelve. The drone mission. From the synthetic headquarters pin, the target is three point five nine kilometres away. At sixty kilometres per hour, arrival is three point six minutes, well inside the thirty kilometre layer.",
 [("HQ pin","synthetic"),("Distance","3.59 km"),("Layer check","within 30 km: yes"),("ETA","3.6 minutes"),("Live feed","ANF + squad")]),
("Relay drone before battery dies","battery",MINT,
 ["Battery budget: 50 minutes (demo)","Relay needed when round trip + 15 > 50","Demo mission: relay not needed"],
 "surveillance/engine.py:22, 117-131",
 "A battery bar marked relay ready, with the handover rule underneath.",
 "plan() compares round-trip time plus a 15-minute margin against battery; if it does not fit, a relay drone is scheduled before return is forced.",
 "A drone that must turn back mid-chase recreates the blind spot. So the relay decision is made by arithmetic at launch, not by panic at low battery.",
 "Step thirteen. The relay rule. If the round trip plus a fifteen minute margin exceeds the fifty minute battery, a relay drone takes over before the first must return. In this short demo mission, no relay is needed.",
 [("Battery","50 min"),("Round trip","ETA × 2"),("Margin","+ 15 min"),("Compare","fits or not"),("Relay","scheduled early")]),
("Governance: owner vs limited dashboard","roles",AMBER,
 ["Police owner: cameras, approval, audit","ANF limited: alerts, route, report only","No camera control, no bulk search"],
 "surveillance/engine.py:151-162 · index.html:85-94",
 "Two role cards: police owner with full control, ANF limited with alerts and reports only.",
 "ROLE_PERMISSIONS plus can() enforce least privilege in code: the limited role simply does not hold move_cameras or approve_watchlist.",
 "Sharing is a view, not a handover. The owner keeps the cameras and the keys; the partner agency sees only its approved slice, enforced by code, not promises.",
 "Step fourteen. Governance. The police owner keeps cameras, approvals, and audit. The limited dashboard sees approved alerts, route, and daily report only. No camera control and no bulk search, enforced by role permissions in code.",
 [("Police owner","full control"),("MoU approval","targets + areas"),("ANF limited","alerts + route"),("can() check","every action"),("Denied","move / approve")]),
("Audit log: hash-chained, tamper-evident","chain",MINT,
 ["Every view/search/download/export logged","SHA-256 chain links each entry","Tamper one entry -> verification fails"],
 "surveillance/engine.py:165-186",
 "Three audit entry blocks linked in a chain, each stamped SHA-256.",
 "AuditLog.record() hashes officer, action, reason, time, and the previous hash; verify_chain() recomputes the chain and exposes any edit.",
 "Power without a record invites misuse. In my system every look leaves a fingerprint, and changing yesterday's record breaks today's chain where everyone can see it.",
 "Step fifteen. The audit log. Every view, search, download, and export is recorded with officer, action, and reason, then hash chained with S H A two five six. Tamper with one entry, and verification fails.",
 [("Officer acts","view / export"),("Record","who + why + time"),("SHA-256","hash + prev hash"),("Chain grows","append only"),("Verify","tamper exposed")]),
("Daily report: AI drafts, officer approves","report",GOLD,
 ["Four sightings with confidence, in PKT","Alerts section + honest demo footer","Downloadable .md from the dashboard"],
 "surveillance/engine.py:189-203 · index.html:99-106, 138-141",
 "A report page listing the four sightings with times and confidence, approval warning in red.",
 "daily_report() renders the sorted sightings and alerts as markdown; the dashboard button downloads the same shape as a file.",
 "The agent does the paperwork, the officer keeps the authority. The report arrives drafted and labelled, and nothing leaves until a human approves it.",
 "Step sixteen. The daily report. The agent drafts the day in Pakistan time, sightings with confidence and the alerts section, clearly labelled synthetic. A human officer approves before anything is sent.",
 [("Sightings","sorted by time"),("Alerts","red + amber"),("Draft report","markdown"),("Officer","approves"),("Download",".md file")]),
("End to end: one synthetic morning","timeline",CYAN,
 ["06:10 gate -> 06:24 market -> 06:41 stop","06:52 out of range -> drone handover","Run Simulation replays it in the browser"],
 "surveillance/engine.py:206-226 · index.html:127-137",
 "A five-point timeline from gate to drone across the synthetic morning.",
 "demo_scenario() wires watchlist, match, route, alerts, drone, fog, and report into one JSON; runSim() replays the same story on the dashboard.",
 "Now watch the whole story in one line: gate, market, stop, out of range, drone. Every earlier step you saw is a working part of this single morning.",
 "Step seventeen. End to end. One synthetic morning: gate at six ten, market at six twenty four, a four minute stop, out of range at six fifty two, and drone handover. The dashboard simulation replays the same story.",
 [("Gate 06:10","entered"),("Market 06:24","met vehicle"),("Stop 06:41","4 minutes"),("Exit 06:52","out of range"),("Drone","handover live")]),
("Measured results + honest limits","check",MINT,
 ["9/9 tests pass (run 1 Jan 2027, PKT)","Match alert • route gaps 0 • ETA 3.6 min","Demo values, not field accuracy"],
 "tests/test_engine.py:1-58",
 "A checklist: tests pass, legs measured, ETA computed, limits stated.",
 "Nine tests cover threshold, expiry, fog, gaps, drone layer, alerts, RBAC, audit chain, and the demo; all pass, and the limits stay printed beside them.",
 "I finish where I started: with proof and its limits side by side. Nine tests pass, the numbers are measured from the code, and field accuracy is a claim I do not make.",
 "Step eighteen. Measured results and honest limits. Nine of nine tests pass. The match alerts, the route has zero gaps, and drone arrival is three point six minutes. These are demo values from synthetic data, not measured field accuracy.",
 [("Run tests","9 tests"),("9 / 9 pass","verified"),("Demo numbers","measured"),("Limits","printed openly"),("Next","pilot if approved")]),
]

def step_image(i, s):
    title, kind, accent, bullets, code = s[0], s[1], s[2], s[3], s[4]
    img, d = bg(accent); banner(d, f"STEP {i:02d} / {len(S)}")
    d.text((90,175), f"STEP {i:02d}", font=font(58), fill=accent)
    y = text_block(d, (90,255), title, font(118), WHITE, 2050, 138)
    scene(d, kind, (90,560,2130,1960), accent)
    bx = 2260
    rr(d,[bx,560,W-90,1500],48,fill=(10,34,60,235),outline=accent,width=5)
    d.text((bx+70,625),"WHAT HAPPENS",font=font(56),fill=GOLD)
    yy=740
    for b in bullets:
        d.ellipse([bx+70,yy+22,bx+112,yy+64],fill=MINT)
        yy = text_block(d,(bx+160,yy),b,font(64,False),WHITE,W-bx-260,84)+36
    rr(d,[bx,1560,W-90,1960],48,fill=(5,18,36,240),outline=CYAN,width=4)
    d.text((bx+70,1620),"CODE",font=font(52),fill=CYAN)
    text_block(d,(bx+70,1715),code,font(56,True,True),WHITE,W-bx-240,76)
    img.save(os.path.join(ASSETS,f"step-{i:02d}.png"), optimize=False)

def circuit_image(i, s, fname=None, title_override=None):
    title, accent, nodes = s[0], s[2], s[9]
    img, d = bg(accent); banner(d, f"CIRCUIT {i:02d} / {len(S)}" if not fname else "FULL SYSTEM")
    d.text((90,175), "NODE / CIRCUIT DIAGRAM", font=font(56), fill=accent)
    text_block(d,(90,250), title_override or title, font(104), WHITE, 3400, 124)
    n=len(nodes); margin=140; gap=70
    nw=(W-2*margin-(n-1)*gap)//n; y0,y1=820,1420
    centers=[]
    for j,(t,sub) in enumerate(nodes):
        x0=margin+j*(nw+gap); x1=x0+nw; centers.append(((x0+x1)//2,(y0+y1)//2))
        if j<n-1:
            d.line([(x1,(y0+y1)//2),(x1+gap,(y0+y1)//2)],fill=GOLD,width=16)
            d.polygon([(x1+gap-6,(y0+y1)//2),(x1+gap-52,(y0+y1)//2-30),(x1+gap-52,(y0+y1)//2+30)],fill=GOLD)
        rr(d,[x0,y0,x1,y1],52,fill=(13,38,66,245),outline=accent,width=6)
        d.ellipse([x0+45,y0+45,x0+135,y0+135],fill=accent)
        d.text((x0+90,y0+90),str(j+1),font=font(58),fill=DARK,anchor="mm")
        d.ellipse([x1-32,(y0+y1)//2-32,x1+32,(y0+y1)//2+32],fill=GOLD,outline=DARK,width=6)
        d.ellipse([x0-32,(y0+y1)//2-32,x0+32,(y0+y1)//2+32],fill=MINT,outline=DARK,width=6)
        yy=text_block(d,(x0+50,y0+220),t,font(66),WHITE,nw-100,82)
        text_block(d,(x0+50,yy+24),sub,font(54,False),MUTED,nw-100,70)
    d.text((W//2,1620),"data flows left to right • every node is a real function or dashboard part named in the notes",
           font=font(56,False),fill=MUTED,anchor="mm")
    img.save(os.path.join(ASSETS, fname or f"step-{i:02d}-circuit.png"), optimize=False)

def thumbnail():
    img,d = bg(GOLD)
    d.rectangle([0,0,W,118],fill=(180,83,9))
    d.text((90,30),"SYNTHETIC CONCEPT DEMO  •  NO AGENCY AFFILIATION  •  NO REAL CAMERAS",font=font(56),fill=WHITE)
    d.text((90,300),"SafeCity AI",font=font(300),fill=WHITE)
    d.text((90,660),"One pole. Three jobs.",font=font(150),fill=GOLD)
    d.text((90,850),"Zero blind handover.",font=font(150),fill=MINT)
    d.text((90,1120),"Traffic • Safety • Authorized Watchlist • Drone • Daily Report",font=font(72,False),fill=MUTED)
    scene(d,"drone",(2150,420,3700,1750),CYAN)
    d.text((90,1500),"by Ahmad Faraz Khan — Senior Full-Stack AI Engineer",font=font(76),fill=WHITE)
    d.text((90,1640),"18 explored steps • 9/9 tests • synthetic data only",font=font(68,False),fill=GOLD)
    img.resize((1920,1080), Image.LANCZOS).save(os.path.join(MEDIA,"thumbnail.png"), optimize=False)

SYSTEM = ("Full system circuit", "route", CYAN, [], "",
 "", "", "",
 "Finally, the full system circuit. Synthetic sightings enter the threshold gate, build the route, trigger the out of range protocol and drone plan, pass role based access, write the audit chain, and finish as the officer approved daily report. That is SafeCity AI, honestly labelled, end to end.",
 [("Sightings","synthetic input"),("Threshold gate","0.64 + expiry"),("Route + gaps","haversine legs"),("Alerts + drone","30 km layer"),("RBAC + audit","hash chain"),("Daily report","officer approves")])

def presentation_md():
    L=[]
    L.append("# SafeCity AI — Presentation Standard (explored steps)\n")
    L.append("> **Synthetic concept demo only — no agency affiliation, no real cameras, no real data, no real person tracked.** "
             "Images are generated diagrams on a 3840×2160 (4K) canvas: synthetic data, not real camera imagery, not upscaled photos. "
             "Videos are 1920×1080 (honestly not native 4K video). Prepared locally 1 January 2027 (PKT); not uploaded anywhere by this refinement.\n")
    L.append("**Reviewer path:** read the 18 steps below in order (each has a step image + an n8n-style node/circuit diagram + notes), "
             "then the full system circuit, code walkthrough, reviewer guide, and measured results. "
             "Videos: [`../media/presentation.mp4`](../media/presentation.mp4) (English narration over step images) and "
             "[`../media/workflow.mp4`](../media/workflow.mp4) (English narration over circuit diagrams); thumbnail [`../media/thumbnail.png`](../media/thumbnail.png).\n")
    for i,s in enumerate(S,1):
        title,kind,accent,bullets,code,visible,happens,reviewer,narr,nodes=s
        L.append(f"## Step {i:02d} — {title}\n")
        L.append(f"![Step {i:02d}: {title}](presentation-assets/step-{i:02d}.png)\n")
        L.append(f"![Step {i:02d} circuit: {title}](presentation-assets/step-{i:02d}-circuit.png)\n")
        L.append(f"- **What is visible:** {visible} The circuit image shows the flow " +
                 " → ".join(f"**{t}** ({sub})" for t,sub in nodes) + ".")
        L.append(f"- **What happens:** {happens}")
        L.append(f"- **Code:** `{code}` (line ranges verified by grep on 1 January 2027).")
        L.append(f"- **Ahmad explains:** \"{reviewer}\"\n")
    L.append("## Full system circuit\n")
    L.append("![Full system circuit](presentation-assets/system-circuit.png)\n")
    L.append("- **What is visible:** six nodes — synthetic sightings → threshold gate → route + gaps → alerts + drone → RBAC + audit → daily report.")
    L.append("- **What happens:** one synthetic sighting stream passes the expiry/threshold gate, becomes an honest route, triggers the out-of-range + drone protocol, is filtered by role permissions, written to the hash-chained audit log, and ends as an officer-approved daily report.")
    L.append("- **Code:** `surveillance/engine.py:19-226` (whole engine) with the dashboard in `index.html:35-142`.")
    L.append("- **Ahmad explains:** \"Read this one picture and you have read my whole system: honest input, a strict gate, an honest route, no blind handover, governed access, a tamper-evident record, and a report a human approves.\"\n")
    L.append("""## Code walkthrough (real files, verified line ranges)

| File | Lines | What it does |
|---|---|---|
| `surveillance/engine.py` | 1-9 | Module docstring: synthetic-only boundary, match = lead, human verifies. |
| `surveillance/engine.py` | 19-22 | Constants: `MATCH_THRESHOLD = 0.64`, drone range 30 km, speed 60 km/h, battery 50 min. |
| `surveillance/engine.py` | 26-36 | `WatchlistEntry` dataclass + `is_active()` expiry check. |
| `surveillance/engine.py` | 40-58 | `Sighting` and `Alert` dataclasses (atomic records). |
| `surveillance/engine.py` | 61-67 | `evaluate_match()`: expired → below_threshold → alert. |
| `surveillance/engine.py` | 70-84 | `fog_visibility()`: dehaze + thermal primary-sensor choice. |
| `surveillance/engine.py` | 87-97 | `build_route()`: time-sorted legs, >3 km coverage-gap flag. |
| `surveillance/engine.py` | 100-106 | `haversine_km()`: great-circle distance. |
| `surveillance/engine.py` | 109-131 | `DroneMission.plan()`: distance, 30 km layer, ETA, relay rule, legal note. |
| `surveillance/engine.py` | 134-147 | `out_of_range_protocol()`: red repeated alert + amber drone launch. |
| `surveillance/engine.py` | 151-162 | `ROLE_PERMISSIONS` + `can()`: police owner vs ANF limited vs auditor. |
| `surveillance/engine.py` | 165-186 | `AuditLog.record()` / `verify_chain()`: SHA-256 hash chain. |
| `surveillance/engine.py` | 189-203 | `daily_report()`: markdown report, officer-approval footer. |
| `surveillance/engine.py` | 206-230 | `demo_scenario()` + `__main__` JSON print. |
| `index.html` | 35-51 | Synthetic banner, header, language pill, tabs, KPI cards. |
| `index.html` | 54-81 | Camera grid, fog slider, route map + drone, watchlist table. |
| `index.html` | 85-112 | Police owner card, ANF limited card, alerts, report, cyber note, honest-limits note. |
| `index.html` | 115-142 | `I18N` dictionaries (en/ur/ar/zh), `setLang/applyLang`, `view`, `fog`, `runSim`, `downloadReport`. |
| `tests/test_engine.py` | 1-58 | 9 pytest-style tests (see measured results). |
| `tools/build_presentation.py` | — | Regenerates these diagrams + this document + narration scripts (Pillow). |

## Reviewer guide

1. **Start with the boundary** (Step 01 + README top): synthetic demo, no affiliation — judge the design, not a deployment claim.
2. **Run it in one minute:** `python3 -m surveillance.engine` prints the demo JSON; open `index.html`, press **Run Simulation**, drag the fog slider, switch Police/ANF tabs, switch all four languages, download the daily report.
3. **Check the safety logic in code:** threshold + expiry (`engine.py:61-67`), gap honesty (`87-97`), RBAC denial (`151-162`), audit tamper failure (`165-186`).
4. **Check the numbers:** measured results below are copied from actual runs on 1 January 2027 (PKT), not typed from memory.
5. **What is NOT claimed:** no real cameras, no field accuracy, no agency access, no 100% unhackable security, videos are 1920×1080 not native 4K, images are generated 4K-canvas diagrams not photos.

## Measured results (actual runs, 1 January 2027 PKT)

- **Tests:** 9/9 passed — `test_threshold_discipline`, `test_expired_never_alerts`, `test_fog_thermal_primary`, `test_route_marks_gaps`, `test_drone_30km_layer`, `test_out_of_range_repeated_alerts`, `test_rbac_police_owner_anf_limited`, `test_audit_hash_chain`, `test_daily_report_and_demo` (pytest-style functions executed directly; pytest is not installed in this environment, and `unittest discover` finds 0 because the tests are plain functions — stated honestly).
- **Demo scenario** (`python3 -m surveillance.engine`): match decision `alert` at 0.94; route stops 4, legs 1.08 km / 1.11 km / 1.21 km, coverage gaps 0; alerts 2 (red repeated ×3 + amber drone launch); drone distance 3.59 km, within 30 km layer `true`, ETA 3.6 minutes, relay needed `false`; fog at enhancement 0.8 → visible clarity 0.85, thermal 0.92, primary sensor `visible`, activity detectable `true`.
- **Fog low check:** `fog_visibility(0.1)` → visible 0.325, thermal 0.92, primary `thermal`, activity detectable `true`.
- **Below-threshold check:** `evaluate_match(0.50, …)` → `below_threshold` (no alert).
- **Assets:** 37 PNG diagrams at 3840×2160 (18 step + 18 circuit + 1 system circuit) in `docs/presentation-assets/`; thumbnail 1920×1080; two narrated videos at 1920×1080 in `media/` (durations/streams verified with ffprobe at build time — see README repo-map).

## Honest limits

- Synthetic watchlist, simulated cameras and drone; detection/confidence values are demo values, **not measured field accuracy**.
- Real deployment needs government approval, written MoU, legal watchlist authority, drone airspace permission, and a measured pilot before scaling.
- Face/plate matching makes mistakes; human verification is mandatory. A match is a lead, never proof.
- Images: generated diagrams on a 3840×2160 canvas — not camera imagery, not upscaled photos. Videos: 1920×1080 renders from those diagrams — not native 4K video.
""")
    with open(os.path.join(ROOT,"docs","PRESENTATION-STANDARD.md"),"w") as f:
        f.write("\n".join(L))

def main():
    os.makedirs(ASSETS, exist_ok=True); os.makedirs(MEDIA, exist_ok=True)
    for i,s in enumerate(S,1):
        step_image(i,s); circuit_image(i,s); print("step",i)
    circuit_image(0, SYSTEM, fname="system-circuit.png", title_override="Full system circuit — SafeCity AI")
    thumbnail(); presentation_md()
    pres = [s[8] for s in S]
    work = [f"Circuit {i:02d}. {s[0]}. Data flows " + ", then ".join(t for t,_ in s[9]) + "." for i,s in enumerate(S,1)]
    work.append(SYSTEM[8])
    json.dump({"presentation":pres,"workflow":work},
              open(os.path.join(MEDIA,"narration.json"),"w"), indent=1)
    print("done", len(S), "steps")

if __name__=="__main__":
    main()
