"""Generate the ORIGINAL inline-SVG diagram library for the public DP-700 guide.

Clean-room: these are original schematic diagrams in our own visual style, expressing
well-documented, factual Microsoft Fabric data-engineering concepts (OneLake, Spark pools,
medallion, shortcuts, mirroring, streaming, Delta optimization, security layers, etc.).
No Microsoft images/slides are used or reproduced. Each diagram is saved to
assets/diagrams/<id>.svg with a responsive viewBox.
"""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "diagrams")
os.makedirs(OUT, exist_ok=True)

# palette
NAVY="#0b3d63"; BLUE="#0f6cbd"; BLUEL="#3a9bdc"; PALE="#eaf3fb"; INK="#1b2733"
MUTE="#5b6b7a"; OK="#107c41"; WARN="#b45309"; LINE="#c9d6e2"; WHITE="#ffffff"; PALE2="#dcebf8"
FONT="font-family='Segoe UI,Arial,sans-serif'"

def esc(s): return html.escape(str(s), quote=True)

def svg(w, h, body, title=""):
    t = f"<title>{esc(title)}</title>" if title else ""
    return (f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' "
            f"role='img' aria-label='{esc(title)}' {FONT}>{t}"
            f"<rect x='0' y='0' width='{w}' height='{h}' fill='{WHITE}'/>{body}</svg>")

def box(x,y,w,h,fill=BLUE,txt="",sub="",tc=WHITE,r=10,fs=17,sfs=12.5,stroke="none",tcsub=None):
    o=f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
    if txt and sub:
        o+=f"<text x='{x+w/2}' y='{y+h/2-4}' text-anchor='middle' fill='{tc}' font-size='{fs}' font-weight='600'>{esc(txt)}</text>"
        o+=f"<text x='{x+w/2}' y='{y+h/2+15}' text-anchor='middle' fill='{tcsub or tc}' font-size='{sfs}'>{esc(sub)}</text>"
    elif txt:
        o+=f"<text x='{x+w/2}' y='{y+h/2+6}' text-anchor='middle' fill='{tc}' font-size='{fs}' font-weight='600'>{esc(txt)}</text>"
    return o

def txt(x,y,s,fill=INK,fs=13,w="400",anchor="start",italic=False):
    st=" font-style='italic'" if italic else ""
    return f"<text x='{x}' y='{y}' text-anchor='{anchor}' fill='{fill}' font-size='{fs}' font-weight='{w}'{st}>{esc(s)}</text>"

def defs_arrow():
    return (f"<defs><marker id='ah' markerWidth='10' markerHeight='10' refX='8' refY='3' orient='auto' markerUnits='strokeWidth'>"
            f"<path d='M0,0 L8,3 L0,6 Z' fill='{MUTE}'/></marker>"
            f"<marker id='ahb' markerWidth='10' markerHeight='10' refX='8' refY='3' orient='auto' markerUnits='strokeWidth'>"
            f"<path d='M0,0 L8,3 L0,6 Z' fill='{BLUE}'/></marker></defs>")

def arrow(x1,y1,x2,y2,color=MUTE,dash=False,w=2):
    d=" stroke-dasharray='6 5'" if dash else ""
    mk="ahb" if color==BLUE else "ah"
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{w}'{d} marker-end='url(#{mk})'/>"

def chip(x,y,w,h,s,fill=PALE,tc=NAVY,fs=12.5,r=6,stroke=LINE):
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='1'/>"
            + txt(x+w/2,y+h/2+4,s,fill=tc,fs=fs,w="600",anchor="middle"))

D={}

# ── 1) Fabric + OneLake overview ─────────────────────────────
def d_onelake():
    b=defs_arrow()
    b+=txt(400,34,"Microsoft Fabric on OneLake",NAVY,20,"700","middle")
    b+=txt(400,56,"One unified SaaS platform \u2014 one copy of data for every workload",MUTE,13,"400","middle")
    wls=["Data\nEngineering","Data\nFactory","Real-Time\nIntelligence","Data\nWarehouse","Data\nScience"]
    xs=[40,190,340,490,640]
    for x,w in zip(xs,wls):
        line1,line2=w.split("\n")
        b+=box(x,86,130,64,BLUE,"","",r=9)
        b+=txt(x+65,116,line1,WHITE,13.5,"600","middle")
        b+=txt(x+65,134,line2,WHITE,13.5,"600","middle")
        b+=arrow(x+65,150,x+65,182,BLUE)
    b+=box(40,186,730,74,NAVY,"","",r=12)
    b+=txt(405,218,"OneLake",WHITE,20,"700","middle")
    b+=txt(405,240,"Single tenant-wide data lake \u2014 open Delta Parquet, governed once",PALE,12.5,"400","middle")
    return svg(800,280,b,"Microsoft Fabric workloads on a single OneLake")
D["fabric-onelake-overview"]=d_onelake

# ── 2) Spark pools ───────────────────────────────────────────
def d_spark_pools():
    b=defs_arrow()
    b+=txt(400,30,"Fabric Spark pools",NAVY,19,"700","middle")
    b+=box(50,60,330,150,BLUEL,"",r=12)
    b+=txt(215,86,"Starter pool",WHITE,15,"700","middle")
    b+=chip(75,100,270,28,"Prehydrated \u2014 sessions in ~5\u201310 s",WHITE,NAVY,11)
    b+=chip(75,134,270,28,"Medium nodes \u00b7 autoscale on",WHITE,NAVY,11)
    b+=chip(75,168,270,28,"Default for a new workspace",WHITE,NAVY,11)
    b+=box(420,60,330,150,BLUE,"",r=12)
    b+=txt(585,86,"Custom pool",WHITE,15,"700","middle")
    b+=chip(445,100,270,28,"Pick node family & size",WHITE,NAVY,11)
    b+=chip(445,134,270,28,"Min/max nodes \u00b7 autoscale",WHITE,NAVY,11)
    b+=chip(445,168,270,28,"Dynamic executor allocation",WHITE,NAVY,11)
    b+=txt(400,232,"Workspace admins set pool, runtime version, and the default environment",MUTE,12.5,"400","middle")
    return svg(800,250,b,"Fabric Spark starter pool versus custom pool")
D["spark-pools"]=d_spark_pools

# ── 3) Fabric domains ────────────────────────────────────────
def d_domains():
    b=defs_arrow()
    b+=txt(400,30,"Fabric domains group workspaces",NAVY,19,"700","middle")
    b+=box(300,58,200,48,NAVY,"Tenant",r=10,fs=15)
    doms=[("Sales domain",110),("Finance domain",340),("Marketing domain",570)]
    for name,dx in doms:
        b+=box(dx,150,160,46,BLUE,name,r=9,fs=12.5)
        b+=arrow(400,106,dx+80,150,MUTE)
        for i in range(2):
            b+=chip(dx+10+i*78,214,70,30,f"WS {i+1}",PALE,NAVY,11)
            b+=arrow(dx+80,196,dx+45+i*78,214,MUTE)
    b+=txt(400,272,"Domains/subdomains organize workspaces by business area; domain admins set defaults",MUTE,12,"400","middle")
    return svg(800,290,b,"Fabric domains and subdomains grouping workspaces")
D["fabric-domains"]=d_domains

# ── 4) Git integration ───────────────────────────────────────
def d_git():
    b=defs_arrow()
    b+=txt(400,30,"Workspace Git integration",NAVY,18,"700","middle")
    b+=box(60,72,200,70,BLUEL,"","",r=10)
    b+=txt(160,100,"Git repo",WHITE,13.5,"700","middle")
    b+=txt(160,120,"Azure DevOps / GitHub",PALE,10.5,"400","middle")
    b+=box(300,72,200,70,BLUE,"","",r=10)
    b+=txt(400,100,"Fabric workspace",WHITE,13.5,"700","middle")
    b+=txt(400,120,"Commit / Update",PALE,11,"400","middle")
    b+=box(540,72,200,70,NAVY,"","",r=10)
    b+=txt(640,100,"Items serialized",WHITE,13.5,"700","middle")
    b+=txt(640,120,"as source files",PALE,11,"400","middle")
    b+=arrow(260,90,300,90,BLUE); b+=arrow(300,126,260,126,MUTE)
    b+=arrow(500,98,540,98,BLUE)
    b+=txt(400,168,"Commit workspace changes; Update pulls repo changes; branch per developer",MUTE,12,"400","middle")
    return svg(800,188,b,"Git integration commit update branch")
D["git-integration"]=d_git

# ── 5) Deployment pipelines ──────────────────────────────────
def d_pipelines():
    b=defs_arrow()
    b+=txt(400,30,"Deployment pipelines",NAVY,18,"700","middle")
    stages=[("Development","Author & iterate",BLUEL),("Test","Validate & review",BLUE),("Production","Live for users",NAVY)]
    x=90
    for i,(name,desc,col) in enumerate(stages):
        b+=box(x,66,180,74,col,"",r=10)
        b+=txt(x+90,98,name,WHITE,15,"700","middle")
        b+=txt(x+90,120,desc,PALE,11,"400","middle")
        if i<2: b+=arrow(x+180,103,x+210,103,BLUE)
        x+=210
    b+=txt(400,164,"Promote stage to stage; deployment rules swap connections / parameters per stage",MUTE,12,"400","middle")
    return svg(800,184,b,"Deployment pipeline dev test prod")
D["deployment-pipelines"]=d_pipelines

# ── 6) Database projects ─────────────────────────────────────
def d_dbproj():
    b=defs_arrow()
    b+=txt(400,30,"SQL database projects",NAVY,18,"700","middle")
    b+=box(60,74,190,64,BLUEL,"","",r=10)
    b+=txt(155,100,"Warehouse schema",WHITE,13,"700","middle")
    b+=txt(155,120,"tables, views, procs",PALE,10.5,"400","middle")
    b+=box(305,74,190,64,BLUE,"","",r=10)
    b+=txt(400,100,"Database project",WHITE,13,"700","middle")
    b+=txt(400,120,".sql files in Git",PALE,10.5,"400","middle")
    b+=box(550,74,190,64,NAVY,"","",r=10)
    b+=txt(645,100,"Publish / deploy",WHITE,13,"700","middle")
    b+=txt(645,120,"SqlPackage / CI",PALE,10.5,"400","middle")
    b+=arrow(250,106,305,106,BLUE); b+=arrow(495,106,550,106,BLUE)
    b+=txt(400,166,"Version-control warehouse schema as code; deploy declaratively across stages",MUTE,12,"400","middle")
    return svg(800,186,b,"SQL database projects for warehouse schema")
D["database-projects"]=d_dbproj

# ── 7) Security layers ───────────────────────────────────────
def d_seclayers():
    b=""
    b+=txt(400,28,"Layers of access control",NAVY,19,"700","middle")
    layers=[("Workspace roles","Admin / Member / Contributor / Viewer",BLUEL,720),
            ("Item permissions","Share individual items",BLUE,600),
            ("Row / Column / Object security","RLS, CLS, OLS, dynamic masking",NAVY,480),
            ("OneLake data-access roles","Folder/file security on /Tables & /Files","#062338",360)]
    y=58
    for name,sub,col,w in layers:
        x=(800-w)/2
        b+=box(x,y,w,52,col,"","",r=9)
        b+=txt(400,y+24,name,WHITE,14,"700","middle")
        b+=txt(400,y+42,sub,PALE,11,"400","middle")
        y+=62
    b+=txt(400,y+8,"Broad \u2192 narrow: combine layers for defense in depth",MUTE,12,"400","middle")
    return svg(800,y+24,b,"Workspace item row column object and file access layers")
D["security-layers"]=d_seclayers

# ── 8) Workspace roles ───────────────────────────────────────
def d_roles():
    b=""
    b+=txt(400,28,"Workspace roles (most \u2192 least privilege)",NAVY,18,"700","middle")
    roles=[("Admin","Full control + manage access & settings",NAVY),
           ("Member","Add members, share, edit all items",BLUE),
           ("Contributor","Create, run, and edit items",BLUEL),
           ("Viewer","Read / consume only",MUTE)]
    y=56
    for i,(name,desc,col) in enumerate(roles):
        w=640-i*70; x=(800-w)/2
        b+=box(x,y,w,48,col,"",r=8)
        b+=txt(x+16,y+30,name,WHITE,14.5,"700")
        b+=txt(x+w-16,y+30,desc,PALE,11.5,"400","end")
        y+=58
    return svg(800,y+8,b,"Workspace role hierarchy")
D["workspace-roles"]=d_roles

# ── 9) Access granularity (RLS/CLS/OLS/file) ─────────────────
def d_granularity():
    b=""
    b+=txt(400,28,"Fine-grained data security",NAVY,19,"700","middle")
    items=[("Row-level (RLS)","SECURITY POLICY + predicate","filters visible rows",BLUEL),
           ("Column-level (CLS)","GRANT on columns","hides sensitive columns",BLUE),
           ("Object-level (OLS)","permissions per object","hides whole tables/views",NAVY),
           ("Dynamic masking","MASKED WITH function","obscures values in results","#062338")]
    x=20
    for name,t,s,col in items:
        b+=box(x,58,185,96,col,"",r=10)
        b+=txt(x+92,86,name,WHITE,13,"700","middle")
        b+=txt(x+92,110,t,PALE,10.3,"600","middle")
        b+=txt(x+92,130,s,PALE,10,"400","middle")
        x+=193
    b+=txt(400,176,"Enforced in Warehouse and the SQL analytics endpoint; independent of workspace role",MUTE,11.5,"400","middle")
    return svg(800,196,b,"Row column object security and dynamic masking")
D["access-granularity"]=d_granularity

# ── 10) Dynamic data masking ─────────────────────────────────
def d_masking():
    b=defs_arrow()
    b+=txt(400,30,"Dynamic data masking",NAVY,18,"700","middle")
    b+=box(60,70,200,60,NAVY,"","",r=10)
    b+=txt(160,94,"Stored value",WHITE,13,"700","middle")
    b+=txt(160,114,"jane@contoso.com",PALE,11,"400","middle")
    b+=box(300,60,200,40,BLUE,"Masking rule",r=8,fs=12.5)
    b+=txt(400,118,"email() / partial()",MUTE,11,"400","middle")
    b+=box(540,52,220,36,BLUEL,"Privileged user \u2192 real",r=8,fs=12)
    b+=box(540,102,220,36,MUTE,"Unprivileged \u2192 jXXX@XXX.com",r=8,fs=11.5)
    b+=arrow(260,100,300,90,BLUE)
    b+=arrow(500,80,540,70,MUTE); b+=arrow(500,90,540,118,MUTE)
    b+=txt(400,168,"Data is unchanged on disk; masking is applied at query time by user permission",MUTE,12,"400","middle")
    return svg(800,188,b,"Dynamic data masking applied at query time")
D["dynamic-masking"]=d_masking

# ── 11) OneLake security ─────────────────────────────────────
def d_onelake_sec():
    b=defs_arrow()
    b+=txt(400,30,"OneLake data-access roles",NAVY,18,"700","middle")
    b+=box(60,66,240,120,NAVY,"",r=12)
    b+=txt(180,90,"Lakehouse (OneLake)",WHITE,13.5,"700","middle")
    b+=chip(80,102,200,28,"/Tables/sales",PALE,NAVY,11)
    b+=chip(80,136,200,28,"/Files/raw",PALE,NAVY,11)
    b+=box(360,66,180,52,BLUE,"Role: Analysts",r=9,fs=12.5)
    b+=box(360,134,180,52,BLUEL,"Role: Engineers",r=9,fs=12.5)
    b+=arrow(300,120,360,92,MUTE)
    b+=arrow(300,132,360,160,MUTE)
    b+=chip(590,74,170,36,"Read /Tables/sales",WHITE,OK,11)
    b+=chip(590,142,170,36,"Read all folders",WHITE,OK,11)
    b+=arrow(540,92,590,92,BLUE); b+=arrow(540,160,590,160,BLUE)
    b+=txt(400,214,"Roles grant folder-level read; enforced through Spark, SQL endpoint, and shortcuts",MUTE,12,"400","middle")
    return svg(800,232,b,"OneLake security roles grant folder-level access")
D["onelake-security"]=d_onelake_sec

# ── 12) Endorsement tiers ────────────────────────────────────
def d_endorse():
    b=defs_arrow()
    b+=txt(400,30,"Endorsement \u2014 trust signals",NAVY,18,"700","middle")
    tiers=[("Promoted","Any editor can set \u2014 team-ready",BLUEL),
           ("Certified","Authorized reviewers \u2014 org gold standard",BLUE),
           ("Master data","Authoritative single source of truth",NAVY)]
    x=40
    for i,(name,desc,col) in enumerate(tiers):
        b+=box(x,66,230,80,col,"",r=10)
        b+=txt(x+115,98,name,WHITE,15,"700","middle")
        b+=txt(x+115,122,desc,PALE,11,"400","middle")
        if i<2: b+=arrow(x+230,106,x+250,106,BLUE)
        x+=250
    b+=txt(400,170,"Higher tiers rank higher in the OneLake catalog and search",MUTE,12,"400","middle")
    return svg(800,190,b,"Endorsement tiers promoted certified master data")
D["endorsement-tiers"]=d_endorse

# ── 13) Sensitivity label propagation ────────────────────────
def d_labels():
    b=defs_arrow()
    b+=txt(400,30,"Sensitivity label propagation",NAVY,18,"700","middle")
    stages=[("Lakehouse",BLUEL),("Semantic model",BLUE),("Report",NAVY),("Export (xlsx/pdf)",MUTE)]
    x=40
    for i,(name,col) in enumerate(stages):
        b+=box(x,70,165,56,col,name,r=9,fs=13.5)
        if i<3: b+=arrow(x+165,98,x+188,98,BLUE)
        x+=188
    b+=f"<rect x='40' y='150' width='688' height='36' rx='8' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(400,173,"\U0001F512 A 'Confidential' label + encryption flows downstream automatically",NAVY,12.5,"600","middle")
    return svg(800,200,b,"Sensitivity label propagates downstream")
D["sensitivity-labels"]=d_labels

# ── 14) Orchestration choice ─────────────────────────────────
def d_orch_choice():
    b=""
    b+=txt(400,30,"Dataflow vs pipeline vs notebook",NAVY,18,"700","middle")
    cols=[("Dataflow Gen2",BLUEL,["Low-code Power Query","Analysts / light ETL","Many connectors","Staging + destination"]),
          ("Pipeline",BLUE,["Orchestration + Copy","Move & schedule","Control flow activities","No heavy transforms"]),
          ("Notebook",NAVY,["Code (PySpark/SQL)","Complex transforms","Full flexibility","Best at scale"])]
    x0=60; colw=230; y0=58; rh=44
    for j,(name,col,cells) in enumerate(cols):
        x=x0+j*colw
        b+=box(x,y0,colw-16,36,col,name,"",r=8,fs=13.5)
        for i,c in enumerate(cells):
            yy=y0+40+rh*i; fill=PALE if i%2 else WHITE
            b+=f"<rect x='{x}' y='{yy}' width='{colw-16}' height='{rh}' fill='{fill}' stroke='{LINE}' stroke-width='1'/>"
            b+=txt(x+(colw-16)/2,yy+rh/2+4,c,INK,11.5,"400","middle")
    return svg(800,y0+40+rh*4+14,b,"Choosing dataflow pipeline or notebook")
D["orchestration-choice"]=d_orch_choice

# ── 15) Triggers: schedule vs event ──────────────────────────
def d_triggers():
    b=defs_arrow()
    b+=txt(400,30,"Schedules vs event-based triggers",NAVY,18,"700","middle")
    b+=box(60,64,300,120,BLUEL,"",r=12)
    b+=txt(210,90,"Scheduled",WHITE,15,"700","middle")
    b+=chip(80,104,260,28,"Time-based \u2014 every N min / daily",WHITE,NAVY,11)
    b+=chip(80,138,260,28,"Predictable batch windows",WHITE,NAVY,11)
    b+=box(440,64,300,120,BLUE,"",r=12)
    b+=txt(590,90,"Event-based (Activator)",WHITE,14.5,"700","middle")
    b+=chip(460,104,260,28,"OneLake file events trigger run",WHITE,NAVY,11)
    b+=chip(460,138,260,28,"React to arrivals / conditions",WHITE,NAVY,11)
    b+=txt(400,206,"Use schedules for regular batches; event triggers to react to new data landing",MUTE,12,"400","middle")
    return svg(800,224,b,"Scheduled versus event-based triggers")
D["triggers"]=d_triggers

# ── 16) Pipeline control flow ────────────────────────────────
def d_controlflow():
    b=defs_arrow()
    b+=txt(400,30,"Pipeline orchestration patterns",NAVY,18,"700","middle")
    b+=box(40,86,120,52,NAVY,"Lookup",r=9,fs=13)
    b+=box(200,86,140,52,BLUE,"ForEach",r=9,fs=13)
    b+=box(380,60,150,44,BLUEL,"Copy activity",r=8,fs=12.5)
    b+=box(380,116,150,44,BLUEL,"Notebook",r=8,fs=12.5)
    b+=box(580,86,180,52,NAVY,"If Condition",r=9,fs=13)
    b+=arrow(160,112,200,112,MUTE)
    b+=arrow(340,100,380,82,MUTE); b+=arrow(340,120,380,138,MUTE)
    b+=arrow(530,82,580,104,MUTE); b+=arrow(530,138,580,120,MUTE)
    b+=txt(400,176,"Parameters + @{dynamic} expressions pass values between activities and pipelines",MUTE,12,"400","middle")
    return svg(800,196,b,"Pipeline ForEach If control flow with parameters")
D["pipeline-control-flow"]=d_controlflow

# ── 17) Medallion ────────────────────────────────────────────
def d_medallion():
    b=defs_arrow()
    b+=txt(400,32,"Medallion architecture",NAVY,19,"700","middle")
    layers=[("Bronze","Raw / ingested","As-is source data","#a97142"),
            ("Silver","Cleaned / conformed","Validated, de-duplicated","#8a9199"),
            ("Gold","Curated / modeled","Star schemas, aggregates","#c9a227")]
    x=40
    for i,(t,s1,s2,col) in enumerate(layers):
        b+=box(x,70,200,110,col,"","",r=12)
        b+=txt(x+100,110,t,WHITE,20,"700","middle")
        b+=txt(x+100,135,s1,WHITE,12.5,"600","middle")
        b+=txt(x+100,155,s2,PALE,11.5,"400","middle")
        if i<2: b+=arrow(x+200,125,x+258,125,MUTE)
        x+=258
    b+=txt(400,205,"Refine data left \u2192 right; each layer adds quality and business meaning",MUTE,12.5,"400","middle")
    return svg(800,230,b,"Medallion bronze silver gold layers")
D["medallion"]=d_medallion

# ── 18) Store comparison ─────────────────────────────────────
def d_stores():
    b=""
    b+=txt(400,30,"Choosing a Fabric data store",NAVY,19,"700","middle")
    cols=[("Lakehouse",BLUEL,["Files + tables","Spark + read T-SQL","Notebooks, Dataflows","Delta in OneLake"]),
          ("Warehouse",BLUE,["Structured BI","Full T-SQL (R/W)","INSERT/UPDATE/MERGE","Delta in OneLake"]),
          ("Eventhouse / KQL",NAVY,["Streaming / logs","KQL (pipe syntax)","High-volume ingest","KQL DB + OneLake"])]
    rows=["Best for","Query language","Write pattern","Storage"]
    x0=210; colw=190; y0=58; rh=52
    for i,r in enumerate(rows):
        b+=txt(40,y0+rh*i+rh/2+18,r,NAVY,12.5,"700")
    for j,(name,col,cells) in enumerate(cols):
        x=x0+j*colw
        b+=box(x,y0,colw-12,34,col,name,"",r=8,fs=12.5)
        for i,c in enumerate(cells):
            yy=y0+34+rh*i
            fill=PALE if i%2 else WHITE
            b+=f"<rect x='{x}' y='{yy}' width='{colw-12}' height='{rh}' fill='{fill}' stroke='{LINE}' stroke-width='1'/>"
            b+=txt(x+(colw-12)/2,yy+rh/2+4,c,INK,11.5,"400","middle")
    return svg(800,300,b,"Lakehouse vs warehouse vs eventhouse comparison")
D["store-comparison"]=d_stores

# ── 19) Incremental load (watermark) ─────────────────────────
def d_incremental():
    b=defs_arrow()
    b+=txt(400,30,"Watermark incremental load",NAVY,18,"700","middle")
    b+=box(60,70,170,56,BLUEL,"",r=10)
    b+=txt(145,94,"Lookup old",WHITE,12.5,"700","middle")
    b+=txt(145,113,"watermark",PALE,11,"400","middle")
    b+=box(260,70,180,56,BLUE,"",r=10)
    b+=txt(350,94,"Copy rows where",WHITE,12,"700","middle")
    b+=txt(350,113,"old < ts <= new",PALE,11,"400","middle")
    b+=box(470,70,170,56,NAVY,"",r=10)
    b+=txt(555,94,"Write new",WHITE,12.5,"700","middle")
    b+=txt(555,113,"watermark",PALE,11,"400","middle")
    b+=arrow(230,98,260,98,BLUE); b+=arrow(440,98,470,98,BLUE)
    b+=f"<rect x='60' y='150' width='580' height='34' rx='6' fill='{PALE}' stroke='{WARN}'/>"
    b+=txt(350,171,"Gotcha: NULL watermarks are skipped after the seed; CDC also captures deletes",WARN,11.3,"600","middle")
    return svg(800,204,b,"Watermark-based incremental copy pattern")
D["incremental-load"]=d_incremental

# ── 20) SCD types ────────────────────────────────────────────
def d_scd():
    b=""
    b+=txt(400,28,"Slowly changing dimensions",NAVY,19,"700","middle")
    b+=txt(200,62,"Type 1 \u2014 overwrite (no history)",NAVY,13.5,"700","middle")
    b+=chip(70,78,260,30,"Cust 7 \u00b7 Region: West",WHITE,INK,12)
    b+=txt(200,128,"\u2193 region changes",MUTE,11.5,"400","middle")
    b+=chip(70,138,260,30,"Cust 7 \u00b7 Region: East",PALE,NAVY,12)
    b+=txt(200,188,"Old value is lost",WARN,11.5,"600","middle")
    b+=txt(600,62,"Type 2 \u2014 add row (keep history)",NAVY,13.5,"700","middle")
    b+=chip(470,78,260,30,"Cust 7 \u00b7 West \u00b7 Current=N",WHITE,INK,11.5)
    b+=txt(600,128,"\u2193 region changes",MUTE,11.5,"400","middle")
    b+=chip(470,138,260,30,"Cust 7 \u00b7 West \u00b7 2019\u20132023",WHITE,MUTE,11.5)
    b+=chip(470,172,260,30,"Cust 7 \u00b7 East \u00b7 Current=Y",PALE,NAVY,11.5)
    b+=txt(600,222,"History preserved with validity flags",OK,11.5,"600","middle")
    return svg(800,240,b,"SCD type 1 versus type 2")
D["scd-types"]=d_scd

# ── 21) Star schema ──────────────────────────────────────────
def d_star():
    b=defs_arrow()
    b+=txt(400,28,"Star schema",NAVY,19,"700","middle")
    cx,cy=400,175
    b+=box(cx-85,cy-45,170,90,BLUE,"","",r=10)
    b+=txt(cx,cy-12,"Fact_Sales",WHITE,15,"700","middle")
    b+=txt(cx,cy+8,"OrderKey, DateKey,",PALE,11,"400","middle")
    b+=txt(cx,cy+24,"ProductKey, Qty, Amount",PALE,11,"400","middle")
    dims=[("Dim_Date",130,60),("Dim_Product",650,60),("Dim_Customer",130,290),("Dim_Store",650,290)]
    for name,dx,dy in dims:
        b+=box(dx-70,dy-26,140,52,BLUEL,name,"",r=9,fs=13.5)
        b+=arrow(dx, dy+(26 if dy<cy else -26), cx+(-60 if dx<cx else 60), cy+(-30 if dy<cy else 30),MUTE)
    b+=txt(400,340,"One central fact table joins to denormalized dimensions via surrogate keys",MUTE,12,"400","middle")
    return svg(800,360,b,"Star schema fact and dimension tables")
D["star-schema"]=d_star

# ── 22) OneLake shortcuts ────────────────────────────────────
def d_shortcuts():
    b=defs_arrow()
    b+=txt(400,30,"OneLake shortcuts",NAVY,18,"700","middle")
    srcs=[("ADLS Gen2",60),("Amazon S3",60),("Google GCS",60)]
    ys=[70,116,162]
    labels=["ADLS Gen2","Amazon S3","Dataverse / other LH"]
    for i,l in enumerate(labels):
        b+=chip(50,ys[i],180,32,l,PALE,NAVY,11.5)
        b+=arrow(230,ys[i]+16,320,116,BLUE)
    b+=box(320,84,180,64,NAVY,"",r=10)
    b+=txt(410,110,"Lakehouse",WHITE,14,"700","middle")
    b+=txt(410,130,"shortcut = pointer",PALE,11,"400","middle")
    b+=box(560,84,190,64,BLUEL,"Query in place",r=10,fs=13.5)
    b+=arrow(500,116,560,116,BLUE)
    b+=txt(400,192,"No data copied \u2014 shortcuts reference external/internal storage; cache speeds reads",MUTE,12,"400","middle")
    return svg(800,212,b,"OneLake shortcuts reference external storage without copying")
D["onelake-shortcuts"]=d_shortcuts

# ── 23) Mirroring ────────────────────────────────────────────
def d_mirroring():
    b=defs_arrow()
    b+=txt(400,30,"Database mirroring into OneLake",NAVY,18,"700","middle")
    b+=box(50,80,200,70,BLUEL,"",r=10)
    b+=txt(150,106,"Source DB",WHITE,13.5,"700","middle")
    b+=txt(150,126,"Azure SQL / Cosmos / Snowflake",PALE,9.8,"400","middle")
    b+=box(310,80,180,70,BLUE,"",r=10)
    b+=txt(400,106,"Mirroring",WHITE,13.5,"700","middle")
    b+=txt(400,126,"near real-time CDC",PALE,11,"400","middle")
    b+=box(550,80,200,70,NAVY,"",r=10)
    b+=txt(650,106,"OneLake (Delta)",WHITE,13,"700","middle")
    b+=txt(650,126,"query, no ETL",PALE,11,"400","middle")
    b+=arrow(250,115,310,115,BLUE); b+=arrow(490,115,550,115,BLUE)
    b+=txt(400,180,"Mirroring continuously replicates a source DB into OneLake as Delta \u2014 free storage for the replica",MUTE,11.5,"400","middle")
    return svg(800,200,b,"Fabric mirroring replicates a source database into OneLake")
D["mirroring"]=d_mirroring

# ── 24) Streaming architecture (eventstream) ─────────────────
def d_streaming():
    b=defs_arrow()
    b+=txt(400,30,"Eventstream pipeline",NAVY,18,"700","middle")
    b+=box(40,84,150,64,BLUEL,"",r=10)
    b+=txt(115,110,"Sources",WHITE,13.5,"700","middle")
    b+=txt(115,130,"Event Hubs, IoT",PALE,10.5,"400","middle")
    b+=box(250,84,180,64,BLUE,"",r=10)
    b+=txt(340,110,"Transform",WHITE,13.5,"700","middle")
    b+=txt(340,130,"filter, aggregate, join",PALE,10,"400","middle")
    b+=box(490,60,170,44,NAVY,"Eventhouse",r=9,fs=13)
    b+=box(490,116,170,44,NAVY,"Lakehouse",r=9,fs=13)
    b+=box(700,88,70,56,"#062338","Activator",r=9,fs=11)
    b+=arrow(190,116,250,116,BLUE)
    b+=arrow(430,108,490,82,BLUE); b+=arrow(430,124,490,138,BLUE)
    b+=arrow(660,116,700,116,MUTE)
    b+=txt(400,188,"No-code routing: sources \u2192 event processor transforms \u2192 multiple destinations",MUTE,12,"400","middle")
    return svg(800,208,b,"Eventstream sources transforms destinations")
D["streaming-architecture"]=d_streaming

# ── 25) Spark structured streaming ───────────────────────────
def d_structured_streaming():
    b=defs_arrow()
    b+=txt(400,30,"Spark structured streaming",NAVY,18,"700","middle")
    b+=box(50,84,160,60,BLUEL,"",r=10)
    b+=txt(130,108,"readStream",WHITE,13.5,"700","middle")
    b+=txt(130,128,"source",PALE,11,"400","middle")
    b+=box(260,84,180,60,BLUE,"",r=10)
    b+=txt(350,108,"Transform",WHITE,13.5,"700","middle")
    b+=txt(350,128,"micro-batch",PALE,11,"400","middle")
    b+=box(490,84,160,60,NAVY,"",r=10)
    b+=txt(570,108,"writeStream",WHITE,13.5,"700","middle")
    b+=txt(570,128,"Delta sink",PALE,11,"400","middle")
    b+=box(690,84,90,60,"#062338","checkpoint",r=9,fs=11)
    b+=arrow(210,114,260,114,BLUE); b+=arrow(440,114,490,114,BLUE)
    b+=arrow(650,114,690,114,MUTE)
    b+=txt(400,178,"Checkpoints give exactly-once recovery; output modes: append / update / complete",MUTE,12,"400","middle")
    return svg(800,198,b,"Spark structured streaming read transform write checkpoint")
D["structured-streaming"]=d_structured_streaming

# ── 26) Windowing functions ──────────────────────────────────
def d_windowing():
    b=defs_arrow()
    b+=txt(400,28,"Streaming window types",NAVY,19,"700","middle")
    def track(y,label,segs,col):
        o=txt(40,y+4,label,NAVY,12,"700")
        for (sx,sw) in segs:
            o+=f"<rect x='{sx}' y='{y-14}' width='{sw}' height='26' rx='5' fill='{col}' opacity='0.85'/>"
        return o
    b+=track(70,"Tumbling",[(190,90),(285,90),(380,90),(475,90),(570,90)],BLUEL)
    b+=track(115,"Hopping",[(190,120),(250,120),(310,120),(370,120)],BLUE)
    b+=track(160,"Sliding",[(190,70),(240,70),(300,70),(370,70),(450,70)],NAVY)
    b+=track(205,"Session",[(190,80),(300,50),(430,140)],"#062338")
    b+=txt(400,240,"Tumbling = fixed non-overlap \u00b7 Hopping = fixed overlap \u00b7 Sliding = on events \u00b7 Session = gap-based",MUTE,11,"400","middle")
    return svg(800,258,b,"Tumbling hopping sliding session windows")
D["windowing-functions"]=d_windowing

# ── 27) RTI native tables vs shortcuts ───────────────────────
def d_rti_native():
    b=""
    b+=txt(400,30,"Eventhouse: native vs shortcut",NAVY,18,"700","middle")
    cols=[("Native (OneLake) tables",BLUE,["Ingested into Eventhouse","Full KQL indexing + cache","Fastest queries","Best for hot data"]),
          ("OneLake shortcuts",BLUEL,["Reference external Delta","No ingestion copy","Query acceleration = cache","Best for shared/cold data"])]
    x0=110; colw=290; y0=56; rh=44
    for j,(name,col,cells) in enumerate(cols):
        x=x0+j*colw
        b+=box(x,y0,colw-16,36,col,name,"",r=8,fs=13)
        for i,c in enumerate(cells):
            yy=y0+40+rh*i; fill=PALE if i%2 else WHITE
            b+=f"<rect x='{x}' y='{yy}' width='{colw-16}' height='{rh}' fill='{fill}' stroke='{LINE}' stroke-width='1'/>"
            b+=txt(x+(colw-16)/2,yy+rh/2+4,c,INK,11.5,"400","middle")
    return svg(800,y0+40+rh*4+14,b,"Native tables versus OneLake shortcuts in Real-Time Intelligence")
D["rti-native-vs-shortcut"]=d_rti_native

# ── 28) Monitoring hub ───────────────────────────────────────
def d_monitor():
    b=defs_arrow()
    b+=txt(400,30,"Monitoring across Fabric",NAVY,18,"700","middle")
    items=[("Pipelines","run status, duration",BLUEL),
           ("Spark / notebooks","apps, logs, stages",BLUE),
           ("Dataflows","refresh history",NAVY),
           ("Semantic models","refresh + failures","#062338")]
    x=30
    for name,s,col in items:
        b+=box(x,64,180,64,col,"",r=9)
        b+=txt(x+90,92,name,WHITE,13,"700","middle")
        b+=txt(x+90,111,s,PALE,10,"400","middle")
        b+=arrow(x+90,128,x+90,150,MUTE)
        x+=190
    b+=box(120,152,560,44,"#062338","Monitoring hub \u2014 one place for all item runs + Activator alerts",r=10,fs=13)
    return svg(800,212,b,"Monitoring hub aggregates runs across items")
D["monitoring-hub"]=d_monitor

# ── 29) Error triage ─────────────────────────────────────────
def d_errors():
    b=defs_arrow()
    b+=txt(400,30,"Error triage workflow",NAVY,18,"700","middle")
    steps=[("Detect","Monitoring hub / alert",BLUEL),
           ("Locate","Failed activity / cell",BLUE),
           ("Read","Error message + logs",NAVY),
           ("Resolve","Fix + rerun / retry","#062338")]
    x=40
    for i,(name,desc,col) in enumerate(steps):
        b+=box(x,70,165,66,col,"",r=10)
        b+=txt(x+82,98,name,WHITE,14,"700","middle")
        b+=txt(x+82,119,desc,PALE,10.3,"400","middle")
        if i<3: b+=arrow(x+165,103,x+185,103,BLUE)
        x+=185
    b+=txt(400,166,"Pipelines expose per-activity errors; notebooks show Spark stack traces; retry transient faults",MUTE,11.5,"400","middle")
    return svg(800,186,b,"Error triage detect locate read resolve")
D["error-triage"]=d_errors

# ── 30) Delta optimize ───────────────────────────────────────
def d_delta_opt():
    b=defs_arrow()
    b+=txt(400,30,"Optimizing a lakehouse Delta table",NAVY,18,"700","middle")
    b+=txt(190,64,"Before",WARN,13,"700","middle")
    for i in range(6):
        b+=f"<rect x='{70+i*40}' y='78' width='30' height='30' rx='4' fill='#9fb0bf'/>"
    b+=txt(190,132,"many small files",MUTE,11,"400","middle")
    b+=arrow(320,95,380,95,BLUE)
    b+=txt(590,64,"After OPTIMIZE + V-Order",OK,13,"700","middle")
    b+=f"<rect x='470' y='78' width='95' height='30' rx='4' fill='{BLUE}'/>"
    b+=f"<rect x='575' y='78' width='95' height='30' rx='4' fill='{BLUE}'/>"
    b+=txt(590,132,"few large, sorted files",MUTE,11,"400","middle")
    b+=f"<rect x='70' y='152' width='660' height='50' rx='8' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(400,172,"OPTIMIZE compacts + V-Order sorts \u00b7 Z-order/clustering co-locates \u00b7 VACUUM removes old files",NAVY,11.3,"600","middle")
    b+=txt(400,192,"Gotcha: VACUUM below the retention window breaks time travel",WARN,10.8,"600","middle")
    return svg(800,220,b,"Delta OPTIMIZE V-Order VACUUM compaction")
D["delta-optimize"]=d_delta_opt

# ── 31) Spark optimize ───────────────────────────────────────
def d_spark_opt():
    b=""
    b+=txt(400,28,"Spark performance levers",NAVY,19,"700","middle")
    items=[("Right-size pool","node family/size + autoscale",BLUEL),
           ("High concurrency","share sessions, less startup",BLUE),
           ("Native execution","vectorized C++ engine",NAVY),
           ("Intelligent cache","auto-cache Delta reads","#062338")]
    x=20
    for name,s,col in items:
        b+=box(x,58,185,88,col,"",r=10)
        b+=txt(x+92,90,name,WHITE,13,"700","middle")
        b+=txt(x+92,114,s,PALE,10.3,"400","middle")
        x+=193
    b+=txt(400,170,"Also: adaptive query execution, partition pruning, and avoiding data skew",MUTE,12,"400","middle")
    return svg(800,190,b,"Spark performance optimization levers")
D["spark-optimize"]=d_spark_opt

# ── 32) Warehouse optimize ───────────────────────────────────
def d_wh_opt():
    b=""
    b+=txt(400,28,"Warehouse performance levers",NAVY,19,"700","middle")
    items=[("Statistics","help the optimizer plan",BLUEL),
           ("Result-set cache","reuse identical queries",BLUE),
           ("Star schema","narrow facts, good keys",NAVY),
           ("Correct data types","smaller = faster scans","#062338")]
    x=20
    for name,s,col in items:
        b+=box(x,58,185,88,col,"",r=10)
        b+=txt(x+92,90,name,WHITE,13,"700","middle")
        b+=txt(x+92,114,s,PALE,10.3,"400","middle")
        x+=193
    b+=txt(400,170,"The engine auto-manages distribution; focus on stats, modeling, and query shape",MUTE,12,"400","middle")
    return svg(800,190,b,"Warehouse performance optimization levers")
D["warehouse-optimize"]=d_wh_opt

# write all + catalog
def main():
    cat=["# Diagram catalog (id \u2014 concept). Reference in HTML via <figure class=\"diagram\" data-svg=\"ID\">.",""]
    for did,fn in D.items():
        s=fn()
        open(os.path.join(OUT,did+".svg"),"w",encoding="utf-8").write(s)
        cat.append(f"- {did}")
    open(os.path.join(HERE,"content","diagram_catalog.md"),"w",encoding="utf-8").write("\n".join(cat))
    print(f"wrote {len(D)} SVG diagrams to {OUT}")
    for did in D: print("  -", did)

if __name__=="__main__":
    main()
