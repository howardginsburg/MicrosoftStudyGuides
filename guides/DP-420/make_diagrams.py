"""Generate the ORIGINAL inline-SVG diagram library for the public DP-420 guide.

Clean-room: these are original schematic diagrams in our own visual style, expressing
well-documented, factual Azure Cosmos DB concepts (resource hierarchy, request units,
partitioning, consistency levels, global distribution, change feed, analytical store,
indexing, backup, security). No Microsoft images/slides are used or reproduced.
Each diagram is saved to assets/diagrams/<id>.svg with a responsive viewBox.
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

# 1) Cosmos DB resource hierarchy
def d_hierarchy():
    b=defs_arrow()
    b+=txt(400,30,"Azure Cosmos DB resource model",NAVY,19,"700","middle")
    b+=box(280,54,240,46,NAVY,"Account",r=10,fs=15)
    b+=txt(400,90,"URI + keys \u00b7 APIs \u00b7 regions",PALE,10.5,"400","middle")
    b+=arrow(400,100,400,124,BLUE)
    b+=box(300,126,200,44,BLUE,"Database",r=10,fs=14.5)
    b+=arrow(400,170,400,192,BLUE)
    b+=box(230,194,340,50,BLUEL,"","",r=10)
    b+=txt(400,216,"Container",WHITE,15,"700","middle")
    b+=txt(400,234,"unit of scale \u2014 throughput + partition key + index policy",PALE,10.3,"400","middle")
    b+=arrow(400,244,400,266,BLUE)
    xs=[150,290,430,570]
    for x in xs:
        b+=box(x,268,120,44,PALE,"","",r=8,stroke=LINE)
        b+=txt(x+60,295,"{ item }",NAVY,12.5,"600","middle")
    b+=txt(400,332,"Items are JSON documents; each has an id and a partition key value",MUTE,12,"400","middle")
    return svg(800,348,b,"Account database container items hierarchy")
D["cosmos-hierarchy"]=d_hierarchy

# 2) Request Units
def d_ru():
    b=defs_arrow()
    b+=txt(400,30,"Request Units (RU/s) \u2014 the currency of throughput",NAVY,18,"700","middle")
    b+=txt(400,54,"Every operation costs RUs; provisioned RU/s is your per-second budget",MUTE,12,"400","middle")
    ops=[("Point read (1 KB)","~1 RU",OK),("Query (indexed)","few\u2013many RU",BLUE),
         ("Create / replace","~5+ RU",BLUE),("Cross-partition query","fan-out cost",WARN)]
    x=40
    for name,cost,col in ops:
        b+=box(x,80,175,72,col,"",r=10)
        b+=txt(x+87,108,name,WHITE,12.5,"700","middle")
        b+=txt(x+87,130,cost,PALE,12,"600","middle")
        x+=185
    b+=f"<rect x='60' y='170' width='680' height='34' rx='8' fill='{PALE}' stroke='{WARN}'/>"
    b+=txt(400,192,"Exceed provisioned RU/s \u2192 request is rate-limited with HTTP 429 (retry after)",WARN,11.8,"600","middle")
    return svg(800,222,b,"Request unit cost model")
D["request-units"]=d_ru

# 3) Throughput modes
def d_throughput():
    b=""
    b+=txt(400,28,"Choosing a throughput / capacity mode",NAVY,18,"700","middle")
    cols=[("Provisioned\n(manual)",BLUE,["Steady, predictable load","Set fixed RU/s","Billed for provisioned RU/s"]),
          ("Provisioned\n(autoscale)",BLUEL,["Variable / spiky load","Scales 10% \u2013 100% of max","Billed for peak RU/s used"]),
          ("Serverless\n ",NAVY,["Bursty / dev / low traffic","No RU/s to set","Billed per RU consumed"]),
          ("Free tier\n ",OK,["First 1000 RU/s + 25 GB free","One per subscription","Great for learning"])]
    x0=30; colw=188; y0=52; rh=44
    for j,(name,col,cells) in enumerate(cols):
        x=x0+j*colw
        l1,l2=name.split("\n")
        b+=box(x,y0,colw-12,44,col,l1,l2,r=8,fs=13,sfs=11)
        for i,c in enumerate(cells):
            yy=y0+48+rh*i; fill=PALE if i%2 else WHITE
            b+=f"<rect x='{x}' y='{yy}' width='{colw-12}' height='{rh}' fill='{fill}' stroke='{LINE}' stroke-width='1'/>"
            b+=txt(x+(colw-12)/2,yy+rh/2+4,c,INK,10.8,"400","middle")
    return svg(800,y0+48+rh*3+16,b,"Provisioned autoscale serverless free tier")
D["throughput-modes"]=d_throughput

# 4) Logical vs physical partitions
def d_partitions():
    b=defs_arrow()
    b+=txt(400,30,"Logical and physical partitions",NAVY,18,"700","middle")
    # logical partitions
    lps=[("PK=A",120),("PK=B",270),("PK=C",420),("PK=D",570)]
    for name,x in lps:
        b+=box(x,64,110,44,BLUEL,name,r=8,fs=13)
    b+=txt(400,128,"Logical partition = all items sharing one partition key value (max 20 GB)",MUTE,11.5,"400","middle")
    # physical partitions
    b+=box(120,150,260,56,NAVY,"","",r=10)
    b+=txt(250,174,"Physical partition 1",WHITE,13,"700","middle")
    b+=txt(250,193,"hosts PK=A, PK=B",PALE,10.5,"400","middle")
    b+=box(420,150,260,56,NAVY,"","",r=10)
    b+=txt(550,174,"Physical partition 2",WHITE,13,"700","middle")
    b+=txt(550,193,"hosts PK=C, PK=D",PALE,10.5,"400","middle")
    b+=arrow(175,108,230,150,MUTE); b+=arrow(325,108,270,150,MUTE)
    b+=arrow(475,108,530,150,MUTE); b+=arrow(625,108,570,150,MUTE)
    b+=txt(400,228,"Cosmos DB maps logical partitions to physical partitions and splits them as data/RU grows",MUTE,11.8,"400","middle")
    return svg(800,244,b,"Logical partitions map to physical partitions")
D["logical-physical-partitions"]=d_partitions

# 5) Partition key quality
def d_pkquality():
    b=""
    b+=txt(400,28,"Partition key quality",NAVY,19,"700","middle")
    # good: even
    b+=txt(210,60,"Good \u2014 high cardinality, even",OK,13,"700","middle")
    for i,x in enumerate([70,140,210,280,350]):
        b+=f"<rect x='{x}' y='74' width='50' height='70' rx='6' fill='{BLUEL}'/>"
        b+=txt(x+25,115,"25%",WHITE,11,"600","middle")
    b+=txt(210,164,"Requests & storage spread evenly",MUTE,11,"400","middle")
    # bad: hot
    b+=txt(600,60,"Bad \u2014 low cardinality, hot",WARN,13,"700","middle")
    heights=[130,20,16,16,14]
    for i,x in enumerate([470,540,610,680,750]):
        hh=heights[i]; col=WARN if i==0 else "#9fb0bf"
        b+=f"<rect x='{x-460+470-10}' y='{144-hh}' width='40' height='{hh}' rx='5' fill='{col}'/>"
    b+=txt(600,164,"One 'hot' partition throttles (429) while others idle",WARN,11,"600","middle")
    return svg(800,184,b,"Even distribution versus a hot partition")
D["partition-key-quality"]=d_pkquality

# 6) Synthetic partition key
def d_synthetic():
    b=defs_arrow()
    b+=txt(400,30,"Synthetic partition key",NAVY,18,"700","middle")
    b+=chip(70,70,150,40,"deviceId: 'D5'",WHITE,NAVY,12)
    b+=txt(245,95,"+",MUTE,20,"700","middle")
    b+=chip(270,70,150,40,"date: '2026-07'",WHITE,NAVY,12)
    b+=arrow(430,90,478,90,BLUE)
    b+=box(480,66,250,48,BLUE,"pk = 'D5-2026-07'",r=10,fs=14)
    b+=txt(400,150,"Concatenate fields (or add a random suffix) to raise cardinality and spread load",MUTE,12,"400","middle")
    b+=f"<rect x='120' y='170' width='560' height='34' rx='8' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(400,192,"Turns a low-cardinality key into many evenly-loaded logical partitions",NAVY,11.8,"600","middle")
    return svg(800,220,b,"Synthetic partition key composition")
D["synthetic-partition-key"]=d_synthetic

# 7) Hierarchical partition key
def d_hpk():
    b=defs_arrow()
    b+=txt(400,30,"Hierarchical partition key (subpartitioning)",NAVY,18,"700","middle")
    b+=box(300,58,200,42,NAVY,"TenantId",r=9,fs=13.5)
    b+=arrow(360,100,250,126,BLUE); b+=arrow(440,100,550,126,BLUE)
    b+=box(150,128,200,40,BLUE,"UserId",r=9,fs=13)
    b+=box(450,128,200,40,BLUE,"UserId",r=9,fs=13)
    b+=arrow(250,168,250,192,BLUE); b+=arrow(550,168,550,192,BLUE)
    b+=box(150,194,200,40,BLUEL,"SessionId",r=9,fs=13)
    b+=box(450,194,200,40,BLUEL,"SessionId",r=9,fs=13)
    b+=txt(400,262,"Up to three levels \u2014 routes a query on the prefix to a subset of partitions",MUTE,12,"400","middle")
    b+=txt(400,282,"Lets a single logical-partition prefix exceed 20 GB across subpartitions",MUTE,11.5,"400","middle")
    return svg(800,298,b,"Hierarchical partition key three levels")
D["hierarchical-partition-key"]=d_hpk

# 8) Embed vs reference
def d_embedref():
    b=defs_arrow()
    b+=txt(400,28,"Embedding vs referencing",NAVY,19,"700","middle")
    # embed
    b+=txt(210,58,"Embed (denormalize)",BLUE,13.5,"700","middle")
    b+=box(60,70,300,120,PALE,"",r=10,stroke=LINE)
    b+=txt(80,96,"{ orderId, customer:{...},",INK,11.5,"400")
    b+=txt(80,118,"  lines:[ {...}, {...} ] }",INK,11.5,"400")
    b+=txt(210,150,"One read gets everything",OK,11.5,"600","middle")
    b+=txt(210,172,"Best: read together, bounded, rarely changes",MUTE,10,"400","middle")
    # reference
    b+=txt(600,58,"Reference (normalize)",NAVY,13.5,"700","middle")
    b+=box(450,70,140,44,BLUEL,"order",r=9,fs=13)
    b+=box(650,70,110,44,BLUE,"customer",r=9,fs=12)
    b+=box(450,132,140,44,BLUE,"lineItem",r=9,fs=12.5)
    b+=arrow(590,92,650,92,MUTE)
    b+=arrow(520,114,520,132,MUTE)
    b+=txt(600,196,"Best: large, unbounded, or shared/updated data",MUTE,10,"400","middle")
    return svg(800,212,b,"Embedding versus referencing data")
D["embed-vs-reference"]=d_embedref

# 9) Consistency levels
def d_consistency():
    b=defs_arrow()
    b+=txt(400,28,"Five consistency levels",NAVY,19,"700","middle")
    b+=txt(120,54,"Stronger \u00b7 higher RU \u00b7 higher latency",MUTE,10.5,"400","middle")
    b+=txt(690,54,"Weaker \u00b7 lower RU \u00b7 lower latency",MUTE,10.5,"400","end")
    levels=[("Strong","linearizable",NAVY),("Bounded\nStaleness","lag by K / t",BLUE),
            ("Session","default; per-client",BLUEL),("Consistent\nPrefix","in-order",BLUEL),
            ("Eventual","fastest",MUTE)]
    x=30
    for name,sub,col in levels:
        w=140
        l=name.split("\n")
        b+=box(x,72,w,72,col,"",r=10)
        if len(l)==2:
            b+=txt(x+w/2,98,l[0],WHITE,13.5,"700","middle")
            b+=txt(x+w/2,116,l[1],WHITE,13.5,"700","middle")
        else:
            b+=txt(x+w/2,104,l[0],WHITE,14.5,"700","middle")
        b+=txt(x+w/2,136,sub,PALE,10.3,"400","middle")
        x+=152
    b+=arrow(60,158,740,158,MUTE)
    b+=txt(400,182,"Session is the default; each level trades guarantees against RU cost & latency",MUTE,12,"400","middle")
    return svg(800,198,b,"Consistency levels spectrum")
D["consistency-levels"]=d_consistency

# 10) Global distribution
def d_global():
    b=defs_arrow()
    b+=txt(400,30,"Global (turnkey) distribution",NAVY,18,"700","middle")
    b+=box(320,60,160,48,NAVY,"Write region",r=10,fs=13.5)
    b+=txt(400,98,"East US",PALE,10.5,"400","middle")
    reads=[("West US",120,180),("North Europe",340,180),("Southeast Asia",560,180)]
    for name,x,y in reads:
        b+=box(x,y,150,46,BLUE,name,r=9,fs=12.5)
        b+=arrow(400,108,x+75,y,BLUE)
    b+=txt(400,254,"Add/remove read regions with a click; data replicates automatically",MUTE,12,"400","middle")
    b+=txt(400,274,"Apps connect to the nearest region for low-latency reads",MUTE,11.5,"400","middle")
    return svg(800,290,b,"Single write region with global read replicas")
D["global-distribution"]=d_global

# 11) Multi-region writes / conflict resolution
def d_mrw():
    b=defs_arrow()
    b+=txt(400,30,"Multi-region writes & conflict resolution",NAVY,18,"700","middle")
    b+=box(90,64,180,48,BLUE,"Write: East US",r=9,fs=13)
    b+=box(530,64,180,48,BLUE,"Write: West EU",r=9,fs=13)
    b+=arrow(270,88,530,88,MUTE); b+=arrow(530,104,270,104,MUTE)
    b+=box(300,150,200,50,NAVY,"","",r=10)
    b+=txt(400,172,"Conflict resolution",WHITE,13.5,"700","middle")
    b+=txt(400,190,"same item edited in two regions",PALE,10,"400","middle")
    b+=arrow(180,112,360,150,MUTE); b+=arrow(620,112,440,150,MUTE)
    b+=chip(120,224,270,34,"Last-Writer-Wins (default, _ts)",WHITE,NAVY,11.5)
    b+=chip(410,224,270,34,"Custom \u2014 policy path or stored procedure",WHITE,NAVY,11)
    return svg(800,278,b,"Multi-region writes conflict resolution policies")
D["multi-region-writes"]=d_mrw

# 12) Connectivity modes
def d_connmodes():
    b=defs_arrow()
    b+=txt(400,30,"SDK connectivity modes",NAVY,18,"700","middle")
    # gateway
    b+=txt(200,60,"Gateway mode",BLUEL,13.5,"700","middle")
    b+=box(70,74,120,44,BLUEL,"App / SDK",r=9,fs=12.5)
    b+=box(240,74,120,44,BLUE,"Gateway",r=9,fs=13)
    b+=arrow(190,96,240,96,BLUE)
    b+=arrow(360,96,360,130,BLUE)
    b+=box(240,132,120,40,NAVY,"Replicas",r=9,fs=12.5)
    b+=txt(200,196,"HTTPS 443 \u00b7 firewall-friendly \u00b7 one hop",MUTE,10.5,"400","middle")
    # direct
    b+=txt(600,60,"Direct mode",BLUE,13.5,"700","middle")
    b+=box(470,74,120,44,BLUEL,"App / SDK",r=9,fs=12.5)
    b+=box(640,132,120,40,NAVY,"Replicas",r=9,fs=12.5)
    b+=arrow(590,100,640,140,BLUE)
    b+=txt(600,196,"TCP direct to replicas \u00b7 lowest latency & best throughput",MUTE,10.5,"400","middle")
    return svg(800,214,b,"Gateway versus direct connectivity mode")
D["connectivity-modes"]=d_connmodes

# 13) Point vs query
def d_pointquery():
    b=""
    b+=txt(400,28,"Point operation vs query",NAVY,19,"700","middle")
    b+=box(60,60,320,120,BLUE,"",r=12)
    b+=txt(220,88,"Point read / write",WHITE,15,"700","middle")
    b+=txt(220,112,"needs id + partition key",PALE,11.5,"400","middle")
    b+=chip(90,126,260,30,"~1 RU for a 1 KB read \u00b7 fastest",WHITE,NAVY,11)
    b+=chip(90,160,260,14,"",WHITE,NAVY,11)
    b+=txt(220,170,"ReadItem / CreateItem / ReplaceItem",MUTE,10.3,"400","middle")
    b+=box(420,60,320,120,NAVY,"",r=12)
    b+=txt(580,88,"Query",WHITE,15,"700","middle")
    b+=txt(580,112,"filter/scan many items",PALE,11.5,"400","middle")
    b+=chip(450,126,260,30,"cost scales with items & RU used",WHITE,NAVY,11)
    b+=txt(580,170,"single-partition cheaper than cross-partition",MUTE,10.3,"400","middle")
    return svg(800,200,b,"Point operations versus queries")
D["point-vs-query"]=d_pointquery

# 14) Transactional batch
def d_batch():
    b=defs_arrow()
    b+=txt(400,30,"Transactional batch",NAVY,18,"700","middle")
    b+=box(280,58,240,44,NAVY,"Same logical partition",r=9,fs=13)
    xs=[("Create",120),("Replace",320),("Delete",520)]
    for name,x in xs:
        b+=box(x,120,160,44,BLUE,name,r=9,fs=13)
    b+=arrow(400,102,400,112,BLUE)
    b+=f"<rect x='100' y='110' width='600' height='64' rx='12' fill='none' stroke='{OK}' stroke-width='2' stroke-dasharray='6 5'/>"
    b+=txt(400,196,"All operations commit together or all roll back \u2014 one partition key only",OK,12,"600","middle")
    return svg(800,214,b,"Transactional batch all-or-nothing within a partition")
D["transactional-batch"]=d_batch

# 15) Change feed
def d_changefeed():
    b=defs_arrow()
    b+=txt(400,30,"Change feed",NAVY,18,"700","middle")
    b+=box(60,80,180,60,BLUEL,"","",r=10)
    b+=txt(150,106,"Container",WHITE,13.5,"700","middle")
    b+=txt(150,126,"inserts & updates",PALE,10.5,"400","middle")
    b+=arrow(240,110,300,110,BLUE)
    b+=box(300,80,200,60,NAVY,"","",r=10)
    b+=txt(400,106,"Change feed",WHITE,13.5,"700","middle")
    b+=txt(400,126,"ordered per partition",PALE,10.5,"400","middle")
    b+=arrow(500,110,560,110,BLUE)
    b+=box(560,66,180,40,BLUE,"Azure Functions",r=8,fs=12.5)
    b+=box(560,116,180,40,BLUE,"Change feed processor",r=8,fs=11.5)
    b+=txt(400,186,"Persistent, ordered record of changes \u2014 no deletes unless you use TTL soft-deletes",MUTE,11.8,"400","middle")
    return svg(800,204,b,"Change feed to functions or processor")
D["change-feed"]=d_changefeed

# 16) Change feed patterns
def d_cfpatterns():
    b=""
    b+=txt(400,28,"Change feed patterns",NAVY,19,"700","middle")
    pats=[("Denormalize","copy changes into a second container",BLUE),
          ("Referential","validate/cascade related items",BLUEL),
          ("Aggregate","maintain running totals / reports",NAVY),
          ("Archive","write cold data to cheap storage",MUTE)]
    x=30
    for name,desc,col in pats:
        b+=box(x,60,182,96,col,"",r=10)
        b+=txt(x+91,92,name,WHITE,14.5,"700","middle")
        b+=txt(x+91,118,desc,PALE,10,"400","middle")
        x+=190
    return svg(800,172,b,"Change feed denormalize referential aggregate archive")
D["change-feed-patterns"]=d_cfpatterns

# 17) Analytical store / HTAP
def d_analytical():
    b=defs_arrow()
    b+=txt(400,30,"HTAP: transactional + analytical store",NAVY,18,"700","middle")
    b+=box(90,66,260,60,BLUE,"","",r=10)
    b+=txt(220,90,"Transactional store",WHITE,13.5,"700","middle")
    b+=txt(220,110,"row-based \u00b7 RU-billed \u00b7 OLTP",PALE,10.3,"400","middle")
    b+=box(450,66,260,60,NAVY,"","",r=10)
    b+=txt(580,90,"Analytical store",WHITE,13.5,"700","middle")
    b+=txt(580,110,"column-based \u00b7 auto-sync \u00b7 no RU",PALE,10.3,"400","middle")
    b+=arrow(350,96,450,96,BLUE)
    b+=txt(400,140,"auto-sync (no ETL)",BLUE,10.5,"600","middle")
    b+=box(150,166,180,46,BLUEL,"Synapse Spark",r=9,fs=12.5)
    b+=box(360,166,180,46,BLUEL,"Synapse SQL",r=9,fs=12.5)
    b+=box(570,166,150,46,OK,"Fabric mirror",r=9,fs=12)
    b+=arrow(580,126,450,166,MUTE)
    b+=txt(400,238,"Queries on the analytical store don't consume transactional RU/s",MUTE,12,"400","middle")
    return svg(800,254,b,"Transactional and analytical store HTAP")
D["analytical-store-htap"]=d_analytical

# 18) Indexing policy
def d_indexing():
    b=defs_arrow()
    b+=txt(400,30,"Indexing policy",NAVY,18,"700","middle")
    b+=box(60,64,300,150,PALE,"",r=10,stroke=LINE)
    b+=txt(210,88,"By default: index everything",NAVY,13,"700","middle")
    b+=chip(80,102,260,30,"includedPaths: /*",WHITE,OK,11.5)
    b+=chip(80,138,260,30,"excludedPaths: /\"_etag\"/?",WHITE,WARN,11.5)
    b+=txt(210,196,"Range, spatial, and composite index kinds",MUTE,10.3,"400","middle")
    b+=box(430,64,310,150,PALE,"",r=10,stroke=LINE)
    b+=txt(585,88,"Tune for the workload",NAVY,13,"700","middle")
    b+=chip(450,102,270,30,"Write-heavy \u2192 exclude unqueried paths",WHITE,NAVY,10.5)
    b+=chip(450,138,270,30,"Read-heavy \u2192 add composite indexes",WHITE,NAVY,10.5)
    b+=txt(585,196,"Fewer indexed paths = cheaper writes",MUTE,10.3,"400","middle")
    return svg(800,230,b,"Indexing policy included excluded composite")
D["indexing-policy"]=d_indexing

# 19) Composite index
def d_composite():
    b=defs_arrow()
    b+=txt(400,30,"Composite index",NAVY,18,"700","middle")
    b+=box(230,60,340,50,BLUE,"",r=10)
    b+=txt(400,82,"ORDER BY category ASC, price DESC",WHITE,13,"700","middle")
    b+=txt(400,101,"multi-property filter + sort",PALE,10,"400","middle")
    b+=arrow(400,110,400,140,BLUE)
    b+=box(230,142,340,50,NAVY,"",r=10)
    b+=txt(400,164,"Composite index (category, price)",WHITE,12.5,"700","middle")
    b+=txt(400,182,"order & direction must match the query",PALE,9.8,"400","middle")
    b+=f"<rect x='120' y='210' width='560' height='34' rx='8' fill='{PALE}' stroke='{WARN}'/>"
    b+=txt(400,232,"Needed for multi-property ORDER BY and to cut RU on multi-filter queries",WARN,11.5,"600","middle")
    return svg(800,260,b,"Composite index for multi-property sort")
D["composite-index"]=d_composite

# 20) Integrated cache
def d_cache():
    b=defs_arrow()
    b+=txt(400,30,"Integrated cache (dedicated gateway)",NAVY,18,"700","middle")
    b+=box(60,90,150,50,BLUEL,"App / SDK",r=9,fs=13)
    b+=box(280,72,220,86,NAVY,"","",r=10)
    b+=txt(390,98,"Dedicated gateway",WHITE,13.5,"700","middle")
    b+=chip(300,112,180,32,"Integrated cache",BLUE,WHITE,11.5,stroke="none")
    b+=box(570,90,170,50,BLUE,"Backend replicas",r=9,fs=12.5)
    b+=arrow(210,115,280,115,BLUE)
    b+=arrow(500,115,570,115,BLUE,dash=True)
    b+=txt(400,186,"Cache hits cost 0 RU \u2014 requires gateway mode + session/eventual consistency",MUTE,11.8,"400","middle")
    return svg(800,204,b,"Integrated cache on the dedicated gateway")
D["integrated-cache"]=d_cache

# 21) Backup modes
def d_backup():
    b=""
    b+=txt(400,28,"Backup & restore modes",NAVY,19,"700","middle")
    cols=[("Periodic backup",BLUE,["Snapshots every N hours","Restore via support ticket","Keeps a fixed # of copies","Default on older accounts"]),
          ("Continuous backup",NAVY,["Point-in-time restore (PITR)","Self-service restore","7-day or 30-day retention","Restore to any second"])]
    x0=90; colw=310; y0=52; rh=42
    for j,(name,col,cells) in enumerate(cols):
        x=x0+j*colw
        b+=box(x,y0,colw-16,38,col,name,r=8,fs=14)
        for i,c in enumerate(cells):
            yy=y0+42+rh*i; fill=PALE if i%2 else WHITE
            b+=f"<rect x='{x}' y='{yy}' width='{colw-16}' height='{rh}' fill='{fill}' stroke='{LINE}' stroke-width='1'/>"
            b+=txt(x+(colw-16)/2,yy+rh/2+4,c,INK,11.3,"400","middle")
    return svg(800,y0+42+rh*4+16,b,"Periodic versus continuous backup")
D["backup-modes"]=d_backup

# 22) Security layers
def d_security():
    b=""
    b+=txt(400,28,"Layers of Cosmos DB security",NAVY,18,"700","middle")
    layers=[("Network","Firewall, VNet service endpoints, Private Link",BLUEL,720),
            ("Identity & access","Control plane RBAC \u00b7 data plane Entra ID \u00b7 keys",BLUE,600),
            ("Encryption","At rest (service or customer-managed keys) + in transit",NAVY,480),
            ("Field-level","Always Encrypted for sensitive properties","#062338",360)]
    y=54
    for name,sub,col,w in layers:
        x=(800-w)/2
        b+=box(x,y,w,50,col,"",r=9)
        b+=txt(400,y+22,name,WHITE,13.5,"700","middle")
        b+=txt(400,y+40,sub,PALE,10.3,"400","middle")
        y+=60
    b+=txt(400,y+6,"Combine layers for defense in depth",MUTE,11.5,"400","middle")
    return svg(800,y+22,b,"Network identity encryption field-level security")
D["security-layers"]=d_security

# 23) RBAC planes
def d_rbac():
    b=defs_arrow()
    b+=txt(400,30,"Control plane vs data plane access",NAVY,18,"700","middle")
    b+=box(70,66,300,120,BLUE,"",r=12)
    b+=txt(220,92,"Control plane",WHITE,15,"700","middle")
    b+=txt(220,114,"manage the account/resources",PALE,10.5,"400","middle")
    b+=chip(90,128,260,30,"Azure RBAC \u00b7 e.g. Cosmos DB Operator",WHITE,NAVY,10.5)
    b+=txt(220,174,"portal, ARM, keys, regions, firewall",MUTE,10,"400","middle")
    b+=box(430,66,300,120,NAVY,"",r=12)
    b+=txt(580,92,"Data plane",WHITE,15,"700","middle")
    b+=txt(580,114,"read/write items in containers",PALE,10.5,"400","middle")
    b+=chip(450,128,260,30,"Cosmos DB data-plane RBAC (Entra ID)",WHITE,NAVY,10)
    b+=txt(580,174,"role definitions + assignments, no keys",MUTE,10,"400","middle")
    return svg(800,204,b,"Control plane and data plane RBAC")
D["rbac-planes"]=d_rbac

# 24) Data movement options
def d_movement():
    b=defs_arrow()
    b+=txt(400,30,"Ways to move data in/out of Cosmos DB",NAVY,18,"700","middle")
    opts=[("SDK bulk","high-throughput import",BLUEL),("Data Factory","pipelines & copy",BLUE),
          ("Spark connector","batch/stream in Spark",NAVY),("Kafka connector","stream from/to Kafka",BLUEL),
          ("Stream Analytics","real-time as output sink",BLUE)]
    x=25
    for name,s,col in opts:
        b+=box(x,70,148,66,col,"",r=9)
        b+=txt(x+74,98,name,WHITE,12.3,"700","middle")
        b+=txt(x+74,118,s,PALE,9.5,"400","middle")
        x+=152
    b+=box(240,158,320,42,"#062338","Azure Cosmos DB",r=10,fs=14)
    b+=arrow(400,140,400,158,BLUE)
    return svg(800,214,b,"Data movement options")
D["data-movement"]=d_movement

# 25) DevOps / declarative provisioning
def d_devops():
    b=defs_arrow()
    b+=txt(400,30,"Declarative provisioning (IaC)",NAVY,18,"700","middle")
    b+=box(70,74,190,60,BLUEL,"","",r=10)
    b+=txt(165,100,"ARM / Bicep",WHITE,13.5,"700","middle")
    b+=txt(165,120,"desired-state template",PALE,10.3,"400","middle")
    b+=arrow(260,104,320,104,BLUE)
    b+=box(320,74,180,60,BLUE,"","",r=10)
    b+=txt(410,100,"Deployment",WHITE,13.5,"700","middle")
    b+=txt(410,120,"idempotent apply",PALE,10.3,"400","middle")
    b+=arrow(500,104,560,104,BLUE)
    b+=box(560,74,180,60,NAVY,"","",r=10)
    b+=txt(650,100,"Cosmos DB",WHITE,13.5,"700","middle")
    b+=txt(650,120,"account/db/container",PALE,10.3,"400","middle")
    b+=txt(400,168,"Declarative = describe the end state; imperative (CLI/PowerShell) = run steps",MUTE,11.8,"400","middle")
    b+=txt(400,188,"Keep throughput & indexing policy in source control for repeatable environments",MUTE,11.3,"400","middle")
    return svg(800,204,b,"Declarative ARM Bicep provisioning")
D["devops-arm"]=d_devops

# 26) TTL
def d_ttl():
    b=defs_arrow()
    b+=txt(400,30,"Time to live (TTL)",NAVY,18,"700","middle")
    b+=box(60,70,220,54,BLUEL,"","",r=10)
    b+=txt(170,94,"Container DefaultTimeToLive",WHITE,12,"700","middle")
    b+=txt(170,112,"-1 = on, no expiry \u00b7 N = seconds",PALE,9.8,"400","middle")
    b+=box(320,70,180,54,BLUE,"","",r=10)
    b+=txt(410,94,"Item ttl overrides",WHITE,12.5,"700","middle")
    b+=txt(410,112,"per-document seconds",PALE,10,"400","middle")
    b+=arrow(500,97,560,97,BLUE)
    b+=box(560,70,180,54,MUTE,"","",r=10)
    b+=txt(650,94,"Auto-delete",WHITE,13,"700","middle")
    b+=txt(650,112,"uses leftover RU/s",PALE,10,"400","middle")
    b+=f"<rect x='100' y='146' width='600' height='34' rx='8' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(400,168,"Container TTL must be enabled for item-level ttl to take effect",NAVY,11.8,"600","middle")
    return svg(800,196,b,"Time to live container and item level")
D["ttl"]=d_ttl

# 27) Monitoring metrics
def d_monitor():
    b=defs_arrow()
    b+=txt(400,30,"Monitoring with Azure Monitor",NAVY,18,"700","middle")
    metrics=[("Normalized RU %","hot partition / throttle signal",BLUE),
             ("429 rate","rate-limited requests",WARN),
             ("Server-side latency","p50/p99 read & write",BLUEL),
             ("Replication latency","P[R]ITR & multi-region health",NAVY)]
    y=60
    for name,desc,col in metrics:
        b+=box(60,y,250,44,col,name,r=8,fs=12.5)
        b+=txt(330,y+27,desc,MUTE,11.5,"400")
        y+=54
    b+=f"<rect x='560' y='60' width='180' height='206' rx='10' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(650,86,"Alerts + logs",NAVY,13,"700","middle")
    b+=chip(575,100,150,28,"Metric alerts",WHITE,NAVY,10.5)
    b+=chip(575,136,150,28,"Diagnostic settings",WHITE,NAVY,10)
    b+=chip(575,172,150,28,"Log Analytics / KQL",WHITE,NAVY,10)
    b+=chip(575,208,150,28,"Audit & security logs",WHITE,NAVY,10)
    return svg(800,282,b,"Azure Monitor metrics alerts and logs")
D["monitor-metrics"]=d_monitor


# --- current-blueprint diagrams (part 1) ---
# New DP-420 diagrams (part 1). Helpers/palette are provided by the host script.

def d_cf_modes():
    b=""
    b+=txt(400,28,"Change feed modes and consumption models",NAVY,18,"700","middle")
    # Top: modes
    b+=box(30,48,360,128,PALE,"",r=10,stroke=LINE)
    b+=box(30,48,360,36,BLUE,"Latest version (default)",r=10,fs=14.5)
    for i,s in enumerate(["Captures inserts and updates",
                          "Only the latest state of each item",
                          "Deletes are not captured",
                          "Works with any backup mode"]):
        b+=txt(48,106+i*19,"\u2022 "+s,INK,12.5)
    b+=box(410,48,360,128,PALE,"",r=10,stroke=LINE)
    b+=box(410,48,360,36,NAVY,"All versions and deletes",r=10,fs=14.5)
    for i,s in enumerate(["Requires continuous backup",
                          "Every change, including deletes",
                          "Includes change metadata (operation, time)",
                          "Retention bounded by backup window"]):
        b+=txt(428,106+i*19,"\u2022 "+s,INK,12.5)
    # Bottom: consumers
    b+=txt(400,204,"How you read it",MUTE,13,"700","middle")
    b+=box(30,216,360,96,BLUEL,"",r=10)
    b+=txt(210,240,"Change feed processor (push)",WHITE,14,"700","middle")
    b+=txt(210,262,"Lease container stores checkpoints",PALE2,12,"400","middle")
    b+=txt(210,281,"Leases spread across instances",PALE2,12,"400","middle")
    b+=txt(210,300,"Automatic scaling and checkpointing",PALE2,12,"400","middle")
    b+=box(410,216,360,96,MUTE,"",r=10)
    b+=txt(590,240,"Pull model",WHITE,14,"700","middle")
    b+=txt(590,262,"Iterate by FeedRange for parallelism",PALE2,12,"400","middle")
    b+=txt(590,281,"Save the continuation token yourself",PALE2,12,"400","middle")
    b+=txt(590,300,"You control the pace of reads",PALE2,12,"400","middle")
    return svg(800,328,b,"Change feed modes: latest version vs all versions and deletes; processor vs pull model")
D["change-feed-modes"]=d_cf_modes


def d_container_copy():
    b=defs_arrow()
    b+=txt(400,28,"Container copy jobs",NAVY,18,"700","middle")
    b+=box(30,70,190,80,BLUEL,"Source container",sub="existing data",r=10,fs=14.5,sfs=12)
    b+=arrow(222,110,288,110,BLUE)
    b+=box(290,62,220,96,NAVY,"",r=10)
    b+=txt(400,92,"Container copy job",WHITE,14.5,"700","middle")
    b+=chip(306,106,88,26,"Offline",fill=PALE,fs=12)
    b+=chip(406,106,88,26,"Online",fill=PALE,fs=12)
    b+=arrow(512,110,578,110,BLUE)
    b+=box(580,62,190,96,BLUE,"",r=10)
    b+=txt(675,90,"Destination container",WHITE,13.5,"700","middle")
    b+=txt(675,112,"new partition key,",PALE2,12,"400","middle")
    b+=txt(675,129,"another account,",PALE2,12,"400","middle")
    b+=txt(675,146,"or another API",PALE2,12,"400","middle")
    b+=box(30,184,370,60,PALE,"",r=8,stroke=LINE)
    b+=txt(215,208,"Offline",WARN,13,"700","middle")
    b+=txt(215,228,"Stop writes to the source before copying",INK,12,"400","middle")
    b+=box(410,184,360,60,PALE,"",r=8,stroke=LINE)
    b+=txt(590,208,"Online",OK,13,"700","middle")
    b+=txt(590,228,"Uses change feed (all versions and deletes)",INK,12,"400","middle")
    return svg(800,262,b,"Container copy job from source to destination container, offline or online")
D["container-copy"]=d_container_copy


def d_agent_kit():
    b=defs_arrow()
    b+=txt(400,28,"Azure Cosmos DB Agent Kit in the dev loop",NAVY,18,"700","middle")
    b+=box(20,64,160,96,BLUEL,"",r=10)
    b+=txt(100,98,"Developer +",WHITE,13.5,"700","middle")
    b+=txt(100,117,"coding agent",WHITE,13.5,"700","middle")
    b+=txt(100,139,"e.g. GitHub Copilot",PALE2,11.5,"400","middle")
    b+=arrow(182,112,212,112,BLUE)
    b+=box(214,52,220,120,NAVY,"",r=10)
    b+=txt(324,76,"Agent Kit",WHITE,14.5,"700","middle")
    b+=txt(324,94,"best-practice rules / skills",PALE2,11.5,"400","middle")
    for i,(s,x,y) in enumerate([("Data modeling",224,106),("Partitioning",328,106),
                                ("SDK usage",224,138),("Queries",328,138)]):
        b+=chip(x,y,96,24,s,fill=PALE,fs=11)
    b+=arrow(436,112,466,112,BLUE)
    b+=box(468,64,150,96,BLUE,"",r=10)
    b+=txt(543,98,"Generated code",WHITE,13.5,"700","middle")
    b+=txt(543,120,"follows recommended",PALE2,11.5,"400","middle")
    b+=txt(543,137,"patterns",PALE2,11.5,"400","middle")
    b+=arrow(620,112,650,112,BLUE)
    b+=box(652,64,128,96,OK,"",r=10)
    b+=txt(716,104,"Review",WHITE,13.5,"700","middle")
    b+=txt(716,124,"+ tests",WHITE,13.5,"700","middle")
    b+=txt(400,206,"The agent applies Cosmos DB guidance while generating code; you still review and test the output.",MUTE,12,"400","middle")
    return svg(800,226,b,"Developer and coding agent use the Azure Cosmos DB Agent Kit to generate code, then review and test")
D["agent-kit"]=d_agent_kit


def d_ddm():
    b=defs_arrow()
    b+=txt(400,28,"Dynamic data masking",NAVY,18,"700","middle")
    b+=box(30,56,230,150,PALE,"",r=10,stroke=LINE)
    b+=txt(145,82,"Container",NAVY,14.5,"700","middle")
    b+=txt(145,102,"stored unmasked",MUTE,12,"400","middle")
    b+=chip(48,114,194,26,"/email  \u2192 masked",fill=WHITE,fs=12)
    b+=chip(48,146,194,26,"/ssn  \u2192 masked",fill=WHITE,fs=12)
    b+=txt(145,194,"masking policy on paths",WARN,12,"600","middle")
    b+=arrow(262,100,436,84,BLUE)
    b+=arrow(262,162,436,178,MUTE)
    b+=box(440,52,330,64,OK,"",r=10)
    b+=txt(605,78,"Privileged identity",WHITE,14,"700","middle")
    b+=txt(605,100,"email: ana@contoso.com",PALE2,12.5,"400","middle")
    b+=box(440,146,330,64,MUTE,"",r=10)
    b+=txt(605,172,"Non-privileged identity",WHITE,14,"700","middle")
    b+=txt(605,194,"email: aXXX@XXXX.com",PALE2,12.5,"400","middle")
    b+=txt(400,244,"Masking applies to reads; data is stored unmasked.",INK,13,"600","middle")
    return svg(800,262,b,"Dynamic data masking: privileged reads clear values, non-privileged reads masked values")
D["dynamic-data-masking"]=d_ddm


def d_pp_failover():
    b=defs_arrow()
    b+=txt(400,28,"Region-level vs per-partition automatic failover",NAVY,18,"700","middle")
    def region(x,y,name,parts,col):
        o=box(x,y,150,150,PALE,"",r=10,stroke=LINE)
        o+=txt(x+75,y+22,name,NAVY,13,"700","middle")
        for i,(p,c) in enumerate(zip(["P1","P2","P3"],parts)):
            o+=chip(x+20,y+36+i*36,110,28,p,fill=c,tc=WHITE if c!=WHITE else NAVY,fs=12)
        return o
    # Left: region failover
    b+=txt(200,60,"Region-level failover",INK,14,"700","middle")
    b+=region(30,72,"Region A (down)",[MUTE,MUTE,MUTE],None)
    b+=region(220,72,"Region B",[OK,OK,OK],None)
    b+=arrow(182,147,218,147,WARN,w=2.5)
    b+=txt(200,248,"All writes for the region move",MUTE,12,"400","middle")
    b+=f"<line x1='400' y1='56' x2='400' y2='256' stroke='{LINE}' stroke-width='1.5'/>"
    # Right: per-partition failover
    b+=txt(600,60,"Per-partition automatic failover",INK,14,"700","middle")
    b+=region(430,72,"Region A",[BLUE,WARN,BLUE],None)
    b+=region(620,72,"Region B",[WHITE,OK,WHITE],None)
    b+=arrow(582,147,618,147,WARN,w=2.5)
    b+=txt(600,248,"Only affected partitions fail over (multi-region)",MUTE,12,"400","middle")
    return svg(800,266,b,"Region-level failover vs per-partition automatic failover")
D["partition-failover"]=d_pp_failover


# --- current-blueprint diagrams (part 2) ---
# Additional DP-420 diagrams (helpers provided by make_diagrams.py)

def d_latency_slo():
    b=defs_arrow()
    b+=txt(400,28,"Diagnosing latency against an SLO",NAVY,18,"700","middle")
    b+=box(30,62,170,64,NAVY,"Client app","Cosmos DB SDK",fs=15,sfs=11.5,tcsub=PALE)
    b+=box(580,62,190,64,BLUE,"Gateway / replica","executes the operation",fs=14,sfs=11,tcsub=PALE)
    b+=arrow(204,82,574,82,BLUE)
    b+=txt(390,76,"request (network hops, connection, retries)",MUTE,11,"400","middle")
    b+=arrow(576,108,206,108,MUTE)
    b+=txt(390,124,"response",MUTE,11,"400","middle")
    # split brackets
    b+=f"<rect x='30' y='142' width='530' height='54' rx='8' fill='{PALE}' stroke='{WARN}'/>"
    b+=txt(295,164,"Client-side latency",WARN,13,"700","middle")
    b+=txt(295,184,"SDK diagnostics \u00b7 network \u00b7 CPU/threads \u00b7 429/retry waits",INK,11,"400","middle")
    b+=f"<rect x='570' y='142' width='200' height='54' rx='8' fill='{PALE2}' stroke='{BLUE}'/>"
    b+=txt(670,164,"Server-side latency",BLUE,13,"700","middle")
    b+=txt(670,184,"ServerSideLatency metric",INK,11,"400","middle")
    # p99 vs SLO
    b+=txt(30,224,"End-to-end p99 = client-side + server-side",NAVY,12.5,"700")
    b+=f"<rect x='30' y='234' width='420' height='22' rx='4' fill='{WARN}'/>"
    b+=f"<rect x='450' y='234' width='110' height='22' rx='4' fill='{BLUE}'/>"
    b+=f"<line x1='520' y1='228' x2='520' y2='264' stroke='{OK}' stroke-width='3' stroke-dasharray='5 3'/>"
    b+=txt(528,276,"SLO",OK,12,"700")
    b+=txt(580,250,"p99 > SLO with low server time",INK,11,"400")
    b+=txt(580,266,"\u2192 look client-side first",INK,11,"600")
    # tools
    b+=txt(30,300,"Tools:",NAVY,12.5,"700")
    b+=chip(80,286,230,24,"SDK diagnostics thresholds",fs=11.5)
    b+=chip(320,286,210,24,"Azure Monitor metrics",fs=11.5)
    b+=chip(540,286,230,24,"Diagnostic logs (Log Analytics)",fs=11.5)
    return svg(800,326,b,"Client-side versus server-side latency compared with an SLO")
D["latency-slo"]=d_latency_slo


def d_fleet_pooling():
    b=defs_arrow()
    b+=txt(400,28,"Fleets: pooled throughput across many accounts",NAVY,18,"700","middle")
    b+=box(180,46,240,42,NAVY,"Fleet",fs=15)
    b+=arrow(250,88,150,112,BLUE); b+=arrow(350,88,450,112,BLUE)
    b+=box(40,114,220,40,BLUE,"Fleetspace A",fs=13.5)
    b+=box(340,114,220,40,BLUE,"Fleetspace B",fs=13.5)
    accts=[(20,"Account 1","sub 1"),(150,"Account 2","sub 2"),(320,"Account 3","sub 2"),(450,"Account 4","sub 3")]
    for x,n,s in accts:
        b+=box(x,176,120,48,PALE,n,s,tc=NAVY,fs=12.5,sfs=10.5,stroke=LINE,r=8,tcsub=MUTE)
    for x,_,_ in accts:
        px=150 if x<300 else 450
        b+=arrow(px,154,x+60,174,MUTE)
    b+=f"<rect x='20' y='240' width='550' height='40' rx='8' fill='{PALE2}' stroke='{BLUE}'/>"
    b+=txt(295,258,"Pooled RU/s throughput pool (per fleetspace)",NAVY,12.5,"700","middle")
    b+=txt(295,274,"accounts draw from shared RU/s instead of each over-provisioning",INK,10.8,"400","middle")
    # side box
    b+=f"<rect x='600' y='114' width='180' height='166' rx='10' fill='{WHITE}' stroke='{OK}' stroke-width='1.5'/>"
    b+=txt(690,138,"Fleet analytics",OK,13.5,"700","middle")
    b+=txt(690,160,"usage + cost data",INK,11,"400","middle")
    b+=arrow(690,170,690,196,MUTE)
    b+=chip(615,200,150,26,"Microsoft Fabric",fs=11.5)
    b+=chip(615,234,150,26,"Azure Storage",fs=11.5)
    b+=txt(690,274,"cost & usage analysis",MUTE,10.5,"400","middle")
    b+=arrow(570,260,598,260,MUTE,dash=True)
    b+=txt(400,304,"Accounts can span subscriptions; a fleet groups them for shared capacity and governance",MUTE,11,"400","middle")
    return svg(800,318,b,"Fleet fleetspaces accounts pooled throughput and fleet analytics")
D["fleet-pooling"]=d_fleet_pooling


def d_full_text_search():
    b=defs_arrow()
    b+=txt(400,28,"Full-text search in Azure Cosmos DB for NoSQL",NAVY,18,"700","middle")
    # step 1
    b+=f"<rect x='30' y='50' width='230' height='120' rx='10' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(145,72,"1  Full-text policy",NAVY,13.5,"700","middle")
    b+=txt(145,92,"container-level",MUTE,10.8,"400","middle")
    b+=chip(45,102,200,26,"path: /description",fs=11.5)
    b+=chip(45,134,200,26,"language: en-US",fs=11.5)
    b+=arrow(262,110,286,110,BLUE)
    # step 2
    b+=f"<rect x='290' y='50' width='230' height='120' rx='10' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(405,72,"2  Indexing policy",NAVY,13.5,"700","middle")
    b+=txt(405,92,"add a full-text index",MUTE,10.8,"400","middle")
    b+=chip(305,108,200,26,"fullTextIndexes:",fs=11.5)
    b+=chip(305,138,200,26,"[ { path: /description } ]",fs=11.5)
    b+=arrow(522,110,546,110,BLUE)
    # step 3
    b+=box(550,50,220,120,NAVY,"",r=10)
    b+=txt(660,72,"3  Query",WHITE,13.5,"700","middle")
    b+=txt(660,98,"tokenized, stemmed terms",PALE,11,"400","middle")
    b+=txt(660,118,"in the configured language",PALE,11,"400","middle")
    b+=txt(660,148,"SELECT \u2026 FROM c",WHITE,11.5,"600","middle")
    # filtering vs ranking
    b+=box(30,194,360,40,BLUE,"Filter (WHERE)",fs=14)
    b+=chip(30,242,360,26,"FullTextContains(c.text, \"term\")",fs=11.5)
    b+=chip(30,272,360,26,"FullTextContainsAll(c.text, \"a\", \"b\")",fs=11.5)
    b+=chip(30,302,360,26,"FullTextContainsAny(c.text, \"a\", \"b\")",fs=11.5)
    b+=box(410,194,360,40,OK,"Rank by relevance (BM25)",fs=14)
    b+=chip(410,242,360,26,"ORDER BY RANK FullTextScore(c.text, \"a\", \"b\")",fs=11.2)
    b+=txt(590,290,"scores term frequency vs. corpus rarity",INK,11,"400","middle")
    b+=txt(590,310,"use TOP n to return the best matches",INK,11,"400","middle")
    b+=arrow(500,172,210,192,MUTE); b+=arrow(660,172,590,192,MUTE)
    return svg(800,340,b,"Full-text policy index and query functions")
D["full-text-search"]=d_full_text_search


def d_vector_index_types():
    b=""
    b+=txt(400,28,"Vector index types",NAVY,18,"700","middle")
    rows=["Search","Max dimensions","RU / latency","Best for"]
    cols=[("flat",BLUEL,["Exact (brute force)","505","Grows with data size","Small or highly filtered sets"]),
          ("quantizedFlat",BLUE,["Approx. (compressed vectors)","4,096","Lower than flat","Moderate size (~up to 50K/partition)"]),
          ("diskANN",NAVY,["Approx. (graph index)","4,096","Lowest at large scale","Large scale, high QPS"])]
    lx=30; lw=140; x0=lx+lw+6; cw=202; y0=50; rh=46
    b+=box(lx,y0,lw,40,PALE2,"",r=8)
    for i,r in enumerate(rows):
        yy=y0+44+rh*i
        b+=f"<rect x='{lx}' y='{yy}' width='{lw}' height='{rh}' fill='{PALE}' stroke='{LINE}'/>"
        b+=txt(lx+10,yy+rh/2+5,r,NAVY,12,"700")
    for j,(name,col,cells) in enumerate(cols):
        x=x0+j*(cw+6)
        b+=box(x,y0,cw,40,col,name,r=8,fs=14)
        for i,c in enumerate(cells):
            yy=y0+44+rh*i; fill=PALE if i%2 else WHITE
            b+=f"<rect x='{x}' y='{yy}' width='{cw}' height='{rh}' fill='{fill}' stroke='{LINE}'/>"
            b+=txt(x+cw/2,yy+rh/2+4,c,INK,10.8,"400","middle")
    yb=y0+44+rh*4+22
    b+=txt(400,yb,"Approximate indexes trade a little recall for much lower RU and latency at scale",MUTE,11.5,"400","middle")
    return svg(800,yb+14,b,"flat quantizedFlat and diskANN vector index comparison")
D["vector-index-types"]=d_vector_index_types


def d_sharded_diskann():
    b=defs_arrow()
    b+=txt(400,28,"Sharded DiskANN with vectorIndexShardKey",NAVY,18,"700","middle")
    # left: single index
    b+=txt(190,58,"One DiskANN index",NAVY,14,"700","middle")
    b+=f"<rect x='40' y='70' width='300' height='150' rx='12' fill='{PALE}' stroke='{LINE}'/>"
    cols=[BLUE,OK,WARN,BLUEL]
    for k in range(48):
        cx=60+((k*37)%260); cy=86+((k*53)%118)
        b+=f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='4' fill='{cols[k%4]}'/>"
    b+=txt(190,240,"every query traverses all tenants' vectors",INK,11,"400","middle")
    b+=txt(190,258,"higher RU / latency, filter after search",WARN,11,"600","middle")
    # right: sharded
    b+=txt(590,58,"Sharded by /tenantId",NAVY,14,"700","middle")
    tenants=[("tenant A",BLUE),("tenant B",OK),("tenant C",WARN),("tenant D",BLUEL)]
    for i,(n,c) in enumerate(tenants):
        x=420+(i%2)*190; y=70+(i//2)*78
        b+=f"<rect x='{x}' y='{y}' width='170' height='68' rx='10' fill='{WHITE}' stroke='{c}' stroke-width='{3 if i==0 else 1.5}'/>"
        b+=txt(x+12,y+20,n,c,12,"700")
        for k in range(10):
            b+=f"<circle cx='{x+20+(k%5)*30}' cy='{y+38+(k//5)*16}' r='4' fill='{c}'/>"
    b+=box(420,236,360,30,NAVY,"WHERE c.tenantId = 'A'  \u2192  search A's index only",fs=11.5,r=8)
    b+=chip(40,280,230,26,"Smaller index per tenant",fill=PALE2,fs=11.5)
    b+=chip(285,280,230,26,"Lower latency and RU",fill=PALE2,fs=11.5)
    b+=chip(530,280,250,26,"Tenant isolation of results",fill=PALE2,fs=11.5)
    b+=txt(400,328,"vectorIndexShardKey is set on the diskANN entry in the indexing policy",MUTE,11,"400","middle")
    return svg(800,342,b,"Single DiskANN index versus DiskANN sharded by tenant")
D["sharded-diskann"]=d_sharded_diskann


# --- current-blueprint diagrams (part 3) ---
# Part 3 diagrams: hybrid search, RAG, agent memory, Fabric choice, Fabric mirroring.

def _seg(x1,y1,x2,y2,color=MUTE,dash=True,w=2):
    d=" stroke-dasharray='6 5'" if dash else ""
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{w}'{d}/>"

def _mono(x,y,s,fill=NAVY,fs=11.5,anchor="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anchor}' fill='{fill}' font-size='{fs}' "
            f"font-family='Consolas,Menlo,monospace'>{esc(s)}</text>")


def d_hybrid_rrf():
    b=defs_arrow()
    b+=txt(400,30,"Hybrid search \u2014 fusing full-text and vector rankings with RRF",NAVY,18,"700","middle")
    b+=box(20,110,130,66,NAVY,"Query","keywords + vector",fs=15,sfs=11)
    b+=box(190,62,240,62,BLUE,"Full-text ranking","FullTextScore(c.text, ...)",fs=14,sfs=11)
    b+=box(190,162,240,62,BLUEL,"Vector ranking","VectorDistance(c.vec, @v)",fs=14,sfs=11)
    b+=arrow(150,130,188,95,BLUE); b+=arrow(150,156,188,192,BLUE)
    b+=box(470,108,170,70,NAVY,"ORDER BY RANK","RRF(rank A, rank B)",fs=14,sfs=11)
    b+=arrow(430,93,468,128,MUTE); b+=arrow(430,193,468,158,MUTE)
    b+=box(670,108,115,70,OK,"Ranked list","single result",fs=13.5,sfs=11)
    b+=arrow(640,143,668,143,MUTE)
    b+=f"<rect x='40' y='244' width='720' height='34' rx='8' fill='{PALE}' stroke='{WARN}'/>"
    b+=txt(400,266,"RRF combines ranks, not raw scores \u2014 each item gets \u03a3 1/(k + rank) across rankings",WARN,12,"600","middle")
    b+=_mono(400,302,"SELECT TOP 10 c.id FROM c ORDER BY RANK RRF(VectorDistance(c.vec, @v), FullTextScore(c.text, 'cold', 'brew'))",NAVY,10.5)
    return svg(800,318,b,"Hybrid search with reciprocal rank fusion")
D["hybrid-search-rrf"]=d_hybrid_rrf


def d_rag():
    b=defs_arrow()
    b+=txt(400,30,"Retrieval-augmented generation (RAG) with Azure Cosmos DB",NAVY,18,"700","middle")
    y=70; h=66
    b+=box(12,y,100,h,NAVY,"User","question",fs=14,sfs=11)
    b+=box(132,y,112,h,BLUE,"Embed","embedding model",fs=14,sfs=11)
    b+=box(264,y,160,h,NAVY,"Vector / hybrid","search in Cosmos DB",fs=14,sfs=11)
    b+=box(444,y,140,h,BLUE,"Grounded prompt","question + chunks",fs=13.5,sfs=11)
    b+=box(604,y,84,h,BLUEL,"Chat","model",fs=14,sfs=11)
    b+=box(706,y,84,h,OK,"Answer","+ citations",fs=13.5,sfs=11)
    m=y+h/2
    b+=arrow(112,m,130,m,BLUE); b+=arrow(244,m,262,m,BLUE); b+=arrow(424,m,442,m,BLUE)
    b+=arrow(584,m,602,m,BLUE); b+=arrow(688,m,704,m,BLUE)
    b+=chip(272,146,144,24,"top-k similar items",fs=11)
    b+=chip(272,176,144,24,"filter: tenant / PK",fs=11)
    b+=txt(514,160,"retrieved chunks are",MUTE,11,"400","middle")
    b+=txt(514,175,"injected as context",MUTE,11,"400","middle")
    # ingestion path (dashed)
    b+=txt(30,236,"Store new docs (ingestion):",WARN,12.5,"700")
    xs=[(30,"New docs"),(160,"Chunk"),(290,"Embed"),(420,"Upsert item + vector")]
    for i,(x,s) in enumerate(xs):
        w=110 if i<3 else 180
        b+=chip(x,250,w,32,s,fill=WHITE,tc=WARN,fs=12,stroke=WARN)
        if i<3: b+=arrow(x+110,266,xs[i+1][0]-2,266,MUTE,dash=True)
    b+=_seg(600,266,640,266); b+=_seg(640,266,640,222); b+=_seg(640,222,344,222)
    b+=arrow(344,222,344,204,MUTE,dash=True)
    b+=txt(400,312,"Use the same embedding model for stored documents and incoming questions",MUTE,12,"400","middle")
    return svg(800,326,b,"RAG pipeline using Cosmos DB vector search")
D["rag-pipeline"]=d_rag


def d_agent_memory():
    b=defs_arrow()
    b+=txt(400,30,"Agent memory on Azure Cosmos DB",NAVY,18,"700","middle")
    b+=box(20,128,160,80,NAVY,"AI agent app","orchestrator + LLM",fs=15,sfs=11)
    b+=f"<rect x='270' y='50' width='510' height='252' rx='12' fill='{PALE}' stroke='{LINE}' stroke-width='1.5'/>"
    b+=txt(525,72,"Cosmos DB memory store",NAVY,14,"700","middle")
    # conversation state
    b+=f"<rect x='290' y='84' width='470' height='100' rx='10' fill='{WHITE}' stroke='{BLUE}' stroke-width='1.5'/>"
    b+=txt(306,106,"Conversation state (short-term)",BLUE,14,"700")
    b+=txt(306,128,"Threads and turns, read in order by timestamp",INK,12)
    b+=txt(306,148,"HPK: /tenantId / userId / threadId \u2192 single-partition reads",INK,12)
    b+=txt(306,168,"TTL on items enforces retention automatically",INK,12)
    # semantic memory
    b+=f"<rect x='290' y='196' width='470' height='92' rx='10' fill='{WHITE}' stroke='{OK}' stroke-width='1.5'/>"
    b+=txt(306,218,"Semantic memory (long-term)",OK,14,"700")
    b+=txt(306,240,"Facts and summaries stored with embeddings",INK,12)
    b+=txt(306,260,"Vector search (VectorDistance) recalls relevant memories",INK,12)
    b+=txt(306,278,"Filter by tenant / user to keep memories isolated",INK,12)
    # arrows
    b+=arrow(180,140,288,120,BLUE); b+=txt(206,118,"write turns",BLUE,11,"600")
    b+=arrow(288,150,182,156,MUTE); b+=txt(196,172,"read recent",MUTE,11,"600")
    b+=arrow(180,192,288,228,BLUE); b+=txt(190,230,"upsert facts",BLUE,11,"600")
    b+=arrow(288,256,182,206,MUTE); b+=txt(176,262,"vector recall",MUTE,11,"600")
    return svg(800,318,b,"Agent memory store with conversation state and semantic memory")
D["agent-memory"]=d_agent_memory


def d_cosmos_fabric():
    b=defs_arrow()
    b+=txt(400,30,"Azure Cosmos DB vs Cosmos DB in Microsoft Fabric",NAVY,18,"700","middle")
    b+=box(200,48,400,40,PALE2,"Where does the app live? How much ops control?",tc=NAVY,fs=12.5,stroke=LINE)
    b+=arrow(330,88,215,112,BLUE); b+=arrow(470,88,585,112,MUTE)
    cols=[(30,NAVY,"Azure Cosmos DB","Azure resource (PaaS)",
           ["Full configuration control","Global distribution, many regions","Multi-region writes",
            "Enterprise networking (private endpoints, VNet)"]),
          (420,OK,"Cosmos DB in Microsoft Fabric","SaaS in a Fabric workspace",
           ["Minimal configuration, managed defaults","Autoscale managed for you",
            "Data automatically available in OneLake","Analytics with Fabric tools, no ETL"])]
    for x,col,t,s,items in cols:
        b+=box(x,114,350,58,col,t,s,fs=15,sfs=11.5)
        for i,it in enumerate(items):
            yy=180+i*30
            b+=f"<rect x='{x}' y='{yy}' width='350' height='26' rx='6' fill='{PALE if i%2==0 else WHITE}' stroke='{LINE}'/>"
            b+=txt(x+14,yy+17,"\u2022 "+it,INK,12)
    b+=txt(400,318,"Choose by where the app lives and the operational control you need",WARN,12.5,"600","middle")
    return svg(800,332,b,"Choosing Azure Cosmos DB or Cosmos DB in Fabric")
D["cosmos-fabric-choice"]=d_cosmos_fabric


def d_fabric_mirroring():
    b=defs_arrow()
    b+=txt(400,30,"Mirroring Azure Cosmos DB into Microsoft Fabric",NAVY,18,"700","middle")
    b+=box(15,100,175,74,NAVY,"Azure Cosmos DB","continuous backup required",fs=14.5,sfs=10.5)
    b+=box(228,100,165,74,BLUE,"Fabric mirroring","near real-time \u00b7 no ETL",fs=14.5,sfs=11)
    b+=box(431,100,150,74,BLUEL,"OneLake","Delta tables",fs=15,sfs=11.5)
    b+=arrow(190,137,226,137,BLUE); b+=arrow(393,137,429,137,BLUE)
    b+=box(615,56,170,70,OK,"SQL analytics endpoint","T-SQL \u00b7 OPENJSON",fs=12.5,sfs=11)
    b+=box(615,150,170,70,WARN,"Spark notebooks","Fabric Spark",fs=14,sfs=11)
    b+=arrow(581,124,613,98,MUTE); b+=arrow(581,150,613,180,MUTE)
    b+=txt(700,140,"OPENJSON flattens nested JSON",MUTE,10.5,"400","middle")
    # Spark connector path back to operational container
    b+=_seg(700,220,700,262,WARN); b+=_seg(700,262,102,262,WARN)
    b+=f"<line x1='102' y1='262' x2='102' y2='178' stroke='{WARN}' stroke-width='2' stroke-dasharray='6 5' marker-end='url(#ah)'/>"
    b+=txt(400,254,"Spark connector reads/writes the operational container directly (consumes RUs)",WARN,12,"600","middle")
    b+=txt(400,300,"Mirrored analytics do not consume the container's provisioned RU/s",MUTE,12,"400","middle")
    return svg(800,318,b,"Fabric mirroring of Azure Cosmos DB")
D["fabric-mirroring"]=d_fabric_mirroring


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
