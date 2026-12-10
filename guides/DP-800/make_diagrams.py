"""Generate the ORIGINAL inline-SVG diagram library for the public DP-800 guide.

Clean-room: these are original schematic diagrams in our own visual style, expressing
well-documented, factual SQL Database Engine concepts covered by the DP-800 Skills Measured
(SQL platforms, specialized tables, JSON, T-SQL programmability, AI-assisted tools and MCP,
security layers, concurrency, tuning, SQL Database Projects CI/CD, Data API builder, change
handling, embeddings, vector/hybrid search, and RAG). No Microsoft images/slides are used or
reproduced. Each diagram is saved to assets/diagrams/<id>.svg with a responsive viewBox.
"""
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "diagrams")
os.makedirs(OUT, exist_ok=True)

# palette
NAVY="#0b3d63"; BLUE="#0f6cbd"; BLUEL="#3a9bdc"; PALE="#eaf3fb"; INK="#1b2733"
MUTE="#5b6b7a"; OK="#107c41"; WARN="#b45309"; LINE="#c9d6e2"; WHITE="#ffffff"; PALE2="#dcebf8"
DEEP="#062338"; BAD="#b42318"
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

def lines(x,y,items,fill=INK,fs=11.5,dy=17,anchor="start",w="400"):
    return "".join(txt(x,y+i*dy,s,fill,fs,w,anchor) for i,s in enumerate(items))

def card(x,y,w,h,col,title,items,fs=11,dy=16,tfs=13.5):
    """Colored header band + pale body with bullet lines."""
    o=f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{PALE}' stroke='{LINE}' stroke-width='1'/>"
    o+=f"<rect x='{x}' y='{y}' width='{w}' height='34' rx='10' fill='{col}'/>"
    o+=f"<rect x='{x}' y='{y+24}' width='{w}' height='10' fill='{col}'/>"
    o+=txt(x+w/2,y+22,title,WHITE,tfs,"700","middle")
    o+=lines(x+10,y+52,items,INK,fs,dy)
    return o

D={}

# ── 1) SQL platforms ─────────────────────────────────────────
def d_platforms():
    b=""
    b+=txt(400,30,"One SQL Database Engine, four places to run it",NAVY,19,"700","middle")
    b+=box(30,46,740,44,NAVY,"Shared engine: T-SQL, json type, vector type, VECTOR_DISTANCE, REGEXP_*, AI_GENERATE_*",
           fs=12.5,r=9)
    cols=[("SQL Server 2025","self-managed",BLUEL,
           ["You patch, size, configure","Vector index + VECTOR_SEARCH:","  preview (PREVIEW_FEATURES)","Always Encrypted + VBS enclaves","Managed identity via Azure Arc","SQL Server Audit, Agent jobs"]),
          ("Azure SQL Database","PaaS",BLUE,
           ["Vector index + VECTOR_SEARCH: GA","Query Performance Insight","Always Encrypted + VBS enclaves","RCSI on by default","Auditing to Storage /","  Log Analytics / Event Hubs"]),
          ("Azure SQL Managed Instance","PaaS, instance scope",NAVY,
           ["Update policy decides features","Always-up-to-date:","  vector index GA","SQL Server 2025 policy:","  vector index preview","No secure enclaves"]),
          ("SQL database in Fabric","SaaS",DEEP,
           ["Vector index + VECTOR_SEARCH: GA","Auto-mirrors to OneLake","Entra ID users only (no logins)","Not supported: Always Encrypted,","  ledger, in-memory, CDC","Audit logs to OneLake"])]
    x=30
    for name,kind,col,items in cols:
        b+=f"<rect x='{x}' y='106' width='176' height='196' rx='10' fill='{PALE}' stroke='{LINE}'/>"
        b+=f"<rect x='{x}' y='106' width='176' height='46' rx='10' fill='{col}'/>"
        b+=txt(x+88,126,name,WHITE,12.5,"700","middle")
        b+=txt(x+88,143,kind,PALE,10.5,"400","middle")
        b+=lines(x+9,172,items,INK,10.5,20)
        x+=188
    b+=txt(400,324,"json type, JSON index, vector type and functions are GA on all four (MI: SQL Server 2025 or Always-up-to-date policy)",MUTE,11,"400","middle")
    return svg(800,340,b,"SQL Server 2025, Azure SQL Database, Azure SQL Managed Instance and SQL database in Fabric feature differences")
D["sql-platforms"]=d_platforms

# ── 2) Specialized tables ────────────────────────────────────
def d_specialized():
    b=""
    b+=txt(400,30,"Specialized tables: pick by the problem",NAVY,19,"700","middle")
    cards=[("Temporal",BLUEL,["SYSTEM_VERSIONING = ON","Period columns + history","FOR SYSTEM_TIME AS OF","Need: point-in-time","  history and audit"]),
           ("Ledger",BLUE,["Updatable or append-only","Hash-chained digests","Tamper evidence","Need: prove data","  wasn't altered"]),
           ("Graph",NAVY,["CREATE TABLE ... AS NODE","CREATE TABLE ... AS EDGE","Query with MATCH","Need: many-to-many","  relationship paths"]),
           ("Memory-optimized",DEEP,["MEMORY_OPTIMIZED = ON","DURABILITY: SCHEMA_AND_DATA","  or SCHEMA_ONLY","Need: hot OLTP, latch-","  free, low latency"]),
           ("External",MUTE,["External data source +","  file format","Query files / remote data","Need: data stays outside","  the database"])]
    x=18
    for name,col,items in cards:
        b+=card(x,52,145,170,col,name,items,10.6,20,13)
        x+=154
    b+=txt(400,246,"Not in SQL database in Fabric: ledger and memory-optimized tables. Memory-optimized in Azure SQL needs Premium/Business Critical.",MUTE,11,"400","middle")
    return svg(800,262,b,"Temporal, ledger, graph, memory-optimized and external tables compared")
D["specialized-tables"]=d_specialized

# ── 3) Table partitioning ────────────────────────────────────
def d_partitioning():
    b=defs_arrow()
    b+=txt(400,28,"Partitioning: function \u2192 scheme \u2192 table",NAVY,19,"700","middle")
    steps=[("Partition function","RANGE RIGHT FOR VALUES (...)",BLUEL),
           ("Partition scheme","maps partitions \u2192 filegroups",BLUE),
           ("Table / index","ON scheme(OrderDate)",NAVY)]
    x=40
    for i,(t,s,c) in enumerate(steps):
        b+=box(x,48,220,62,c,t,s,fs=14,sfs=11)
        if i<2: b+=arrow(x+220,79,x+250,79,BLUE)
        x+=250
    b+=txt(40,142,"Boundaries 2024-01-01, 2025-01-01, 2026-01-01 with RANGE RIGHT \u2192 4 partitions",INK,12,"600")
    labels=["P1  < 2024","P2  2024","P3  2025","P4  \u2265 2026"]
    for i,l in enumerate(labels):
        b+=chip(40+i*182,154,170,34,l,PALE2,NAVY,12)
    b+=box(40,210,350,74,PALE,"",r=9,stroke=LINE)
    b+=txt(54,232,"Aligned indexes",NAVY,13,"700")
    b+=lines(54,252,["Index uses the same scheme + column","Required to SWITCH partitions in or out"],INK,11.5,17)
    b+=box(410,210,350,74,PALE,"",r=9,stroke=LINE)
    b+=txt(424,232,"ALTER TABLE ... SWITCH PARTITION",NAVY,13,"700")
    b+=lines(424,252,["Metadata-only load/archive of a whole partition","Staging table: same schema, filegroup, check"],INK,11.5,17)
    b+=txt(400,306,"Azure SQL Database / Fabric: PRIMARY filegroup only (ALL TO ([PRIMARY])); Fabric blocks SWITCH",MUTE,11.5,"400","middle")
    return svg(800,322,b,"Partition function, partition scheme, aligned indexes and partition switching")
D["table-partitioning"]=d_partitioning

# ── 4) JSON in SQL ───────────────────────────────────────────
def d_json():
    b=defs_arrow()
    b+=txt(400,28,"JSON in the SQL Database Engine",NAVY,19,"700","middle")
    b+=card(20,48,230,206,BLUEL,"Read / shred JSON",
            ["JSON_VALUE  \u2192 scalar","JSON_QUERY  \u2192 object/array","OPENJSON  \u2192 rows + columns","JSON_CONTAINS  \u2192 contains?","JSON_PATH_EXISTS  \u2192 path?","ISJSON  \u2192 valid?"],11.5,24)
    b+=box(285,70,230,70,NAVY,"json column","native binary, UTF-8",fs=15,sfs=11.5)
    b+=box(285,160,230,70,BLUE,"CREATE JSON INDEX","indexes paths; needs clustered PK",fs=13.5,sfs=10.5)
    b+=arrow(400,140,400,160,MUTE)
    b+=card(550,48,230,206,DEEP,"Build JSON",
            ["JSON_OBJECT  \u2192 {key: value}","JSON_ARRAY  \u2192 [v1, v2]","JSON_OBJECTAGG  \u2192 object","JSON_ARRAYAGG  \u2192 array","FOR JSON PATH / AUTO","  \u2192 whole result set"],11.5,24)
    b+=arrow(285,105,252,105,BLUE); b+=arrow(515,105,548,105,BLUE)
    b+=txt(400,280,"Use .modify() for in-place updates; JSON index serves JSON_VALUE, JSON_PATH_EXISTS and JSON_CONTAINS filters",MUTE,11.5,"400","middle")
    return svg(800,298,b,"JSON data type, JSON index, shredding and building JSON")
D["json-in-sql"]=d_json

# ── 5) Programmability objects ───────────────────────────────
def d_prog():
    b=""
    b+=txt(400,28,"Programmability objects \u2014 when to use which",NAVY,19,"700","middle")
    cards=[("View",BLUEL,["Saved SELECT, no parameters","Simplify + restrict columns","Grant SELECT on view only"]),
           ("Scalar function",BLUE,["Returns one value","Use in SELECT / WHERE","Inlined when eligible (2019+)"]),
           ("Inline TVF",NAVY,["Single RETURN (SELECT ...)","A parameterized view","Optimizer expands it"]),
           ("Multi-statement TVF",DEEP,["Fills a @table variable","Several statements","Weaker row estimates"]),
           ("Stored procedure",BLUE,["DML, transactions, TRY/CATCH","OUTPUT params, result sets","Grant EXECUTE only"]),
           ("Trigger",WARN,["AFTER: audit/validate change","INSTEAD OF: replace action,","  e.g. on a view; set-based"])]
    for i,(t,c,items) in enumerate(cards):
        x=20+(i%3)*258; y=48+(i//3)*122
        b+=card(x,y,244,110,c,t,items,11.5,19)
    b+=txt(400,306,"Triggers fire once per statement: read every row from inserted / deleted, never assume one row",MUTE,11.5,"400","middle")
    return svg(800,322,b,"Views, scalar functions, inline and multi-statement table-valued functions, stored procedures and triggers")
D["programmability-objects"]=d_prog

# ── 6) Window functions ──────────────────────────────────────
def d_window():
    b=""
    b+=txt(400,28,"Window functions: OVER (PARTITION BY \u2026 ORDER BY \u2026 frame)",NAVY,18,"700","middle")
    b+=txt(30,60,"SUM(Amount) OVER (PARTITION BY Region ORDER BY Month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)",DEEP,11.5,"600")
    rows=[("East","Jan",10,"10"),("East","Feb",20,"30"),("East","Mar",30,"60"),("East","Apr",40,"90"),
          ("West","Jan",5,"5"),("West","Feb",15,"20"),("West","Mar",25,"45")]
    hdr=["Region","Month","Amount","3-month sum"]
    xs=[40,130,220,310]
    for i,h in enumerate(hdr): b+=txt(xs[i],88,h,NAVY,12,"700")
    for r,(reg,m,a,s) in enumerate(rows):
        y=96+r*24
        fill=PALE2 if reg=="East" else PALE
        b+=f"<rect x='30' y='{y}' width='380' height='22' fill='{fill}' stroke='{WHITE}'/>"
        for i,v in enumerate([reg,m,a,s]): b+=txt(xs[i],y+16,v,INK,12,"600" if i==3 else "400")
    b+=f"<rect x='28' y='{96+1*24}' width='384' height='{3*24}' fill='none' stroke='{WARN}' stroke-width='2.5' rx='4'/>"
    b+=txt(220,282,"Frame for the Apr row = Feb..Apr (orange); West restarts the window",MUTE,11,"400","middle")
    b+=card(440,74,340,64,BLUEL,"Ranking",["ROW_NUMBER, RANK, DENSE_RANK, NTILE"],11.5)
    b+=card(440,146,340,64,BLUE,"Aggregate",["SUM, AVG, COUNT, MIN, MAX ... OVER (...)"],11.5)
    b+=card(440,218,340,64,NAVY,"Offset / value",["LAG, LEAD, FIRST_VALUE, LAST_VALUE"],11.5)
    b+=txt(400,306,"ORDER BY without a frame defaults to RANGE UNBOUNDED PRECEDING AND CURRENT ROW (ties grouped)",MUTE,11.5,"400","middle")
    return svg(800,322,b,"Window function partition, order and frame with a running sum example")
D["window-functions"]=d_window

# ── 7) Error handling ────────────────────────────────────────
def d_error():
    b=defs_arrow()
    b+=txt(400,28,"Error handling pattern",NAVY,19,"700","middle")
    steps=[("SET XACT_ABORT ON",MUTE),("BEGIN TRY",BLUEL),("BEGIN TRAN \u2026 work \u2026 COMMIT",BLUE),("END TRY",BLUEL)]
    y=48
    for t,c in steps:
        b+=box(40,y,300,36,c,t,fs=13,r=8); y+=46
    b+=arrow(340,140,420,140,BAD)
    b+=txt(380,132,"error",BAD,11,"600","middle")
    catch=[("BEGIN CATCH",WARN),("IF XACT_STATE() <> 0 ROLLBACK",BAD),("THROW;  -- re-raise original",DEEP),("END CATCH",WARN)]
    y=48
    for t,c in catch:
        b+=box(430,y,330,36,c,t,fs=13,r=8); y+=46
    b+=f"<rect x='40' y='240' width='720' height='86' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(54,262,"XACT_STATE():   1 = committable   \u00b7   -1 = uncommittable (only ROLLBACK)   \u00b7   0 = no transaction",NAVY,12,"700")
    b+=lines(54,284,["XACT_ABORT ON: run-time errors roll back the whole transaction (safer for client timeouts)",
                     "Not caught here: compile/name-resolution errors in the same scope, severity \u2264 10 messages"],INK,11.5,18)
    return svg(800,340,b,"TRY CATCH with XACT_ABORT, XACT_STATE, ROLLBACK and THROW")
D["error-handling"]=d_error

# ── 8) AI-assisted tools security ────────────────────────────
def d_ai_sec():
    b=defs_arrow()
    b+=txt(400,28,"What an AI assistant can see and do \u2014 and how to limit it",NAVY,18,"700","middle")
    b+=card(20,50,240,170,BLUEL,"It can see",["Open files and selected code","Schema it is given or reads","Rows returned by its tools","Instruction + prompt files","Anything you paste in chat"],11.3,22)
    b+=box(290,96,220,80,NAVY,"Copilot chat / agent","GitHub Copilot \u00b7 Copilot in Fabric",fs=14,sfs=10.5)
    b+=arrow(260,136,290,136,MUTE); b+=arrow(510,136,540,136,MUTE)
    b+=card(540,50,240,170,WARN,"It can do (via tools)",["Run queries through MCP tools","Change data if the identity can","Generate DDL, DML, scripts","Call endpoints it is given","Act on your behalf"],11.3,22)
    ctl=["Least-privilege identity (read-only user)","Dev/test data, not production","Review + approve each tool call","Human review before deploy","No secrets in prompts or instruction files","Admin/tenant settings gate access"]
    for i,c in enumerate(ctl):
        b+=chip(20+(i%3)*256,236+(i//3)*40,244,32,c,PALE2,NAVY,10.8)
    return svg(800,326,b,"Security impact of AI-assisted tools and least-privilege controls")
D["ai-tools-security"]=d_ai_sec

# ── 9) MCP architecture ──────────────────────────────────────
def d_mcp():
    b=defs_arrow()
    b+=txt(400,28,"Model Context Protocol (MCP) in a Copilot chat session",NAVY,18,"700","middle")
    b+=box(20,56,190,96,BLUEL,"","",r=10)
    b+=lines(115,84,["Chat host","VS Code / Visual Studio","GitHub Copilot agent mode","Copilot in Fabric"],WHITE,11,17,"middle")
    b+=box(240,56,170,96,BLUE,"","",r=10)
    b+=lines(325,86,["MCP client","model picker","tool picker (per session)","approve tool calls"],WHITE,11,17,"middle")
    b+=arrow(210,104,240,104,BLUE); b+=arrow(410,104,440,104,BLUE)
    servers=[("SQL MCP Server (Data API builder)","dml-tools, DAB permissions"),
             ("SQL Server / MSSQL MCP server","schema + query tools"),
             ("Fabric MCP server","workspaces, OneLake, lakehouse")]
    for i,(t,s) in enumerate(servers):
        y=46+i*44
        b+=box(440,y,200,38,NAVY,t,s,fs=10.5,sfs=9.5,r=7)
        b+=arrow(640,y+19,670,y+19,MUTE)
    b+=box(670,46,110,82,DEEP,"","",r=9)
    b+=lines(725,76,["SQL Server /","Azure SQL /","Fabric SQL db"],WHITE,11,16,"middle")
    b+=box(670,134,110,38,DEEP,"Lakehouse",fs=12,r=7)
    b+=f"<rect x='20' y='190' width='760' height='96' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(34,212,".vscode/mcp.json",NAVY,13,"700")
    b+=lines(34,232,['{ "servers": { "sql": { "type": "http", "url": "https://<dab-host>/mcp" } } }',
                     "Transports: stdio (local process) or HTTP (remote). Authenticate with Microsoft Entra ID.",
                     "Enable only the tools a task needs; the server enforces its own permissions."],INK,11.3,18)
    return svg(800,300,b,"MCP host, client and servers for SQL and Fabric lakehouse")
D["mcp-architecture"]=d_mcp

# ── 10) Copilot instruction files ────────────────────────────
def d_instr():
    b=""
    b+=txt(400,28,"GitHub Copilot customization files",NAVY,19,"700","middle")
    b+=f"<rect x='20' y='48' width='250' height='190' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    tree=["repo/",".github/","  copilot-instructions.md","  instructions/","    sql.instructions.md","  prompts/","    review-proc.prompt.md","database/  (*.sql, .sqlproj)"]
    b+=lines(34,72,tree,DEEP,12,21,w="600")
    cards=[("copilot-instructions.md",BLUEL,["Repository-wide rules","Added to every chat request","e.g. naming, style, T-SQL rules"]),
           ("*.instructions.md",BLUE,["Front matter applyTo: \"**/*.sql\"","Applied when matching files","  are in context"]),
           ("*.prompt.md",NAVY,["Reusable task prompt","Run on demand (/ or #prompt)","e.g. review a stored procedure"])]
    for i,(t,c,items) in enumerate(cards):
        b+=card(290,48+i*66,490,58,c,t,[" \u00b7 ".join(items)],11,16,12.5)
    b+=txt(400,262,"Keep secrets out: instruction files are committed to source control and sent with prompts",MUTE,11.5,"400","middle")
    return svg(800,278,b,"copilot-instructions.md, instructions files with applyTo, and prompt files")
D["copilot-instructions"]=d_instr

# ── 11) SQL security layers ──────────────────────────────────
def d_layers():
    b=""
    b+=txt(400,28,"Defense in depth for a SQL database",NAVY,19,"700","middle")
    layers=[("Network","firewall rules, private endpoint, TLS in transit",MUTE),
            ("Authentication","Microsoft Entra ID, managed identity = passwordless",BLUEL),
            ("Authorization","roles, GRANT / DENY on schema, object, column",BLUE),
            ("Row-level security","security policy filters / blocks rows",NAVY),
            ("Dynamic data masking","hides values in results unless UNMASK",DEEP),
            ("Encryption","TDE at rest \u00b7 Always Encrypted in use \u00b7 column-level keys",WARN),
            ("Auditing","who did what, when \u2014 to a protected log",OK)]
    for i,(t,s,c) in enumerate(layers):
        inset=i*18
        b+=f"<rect x='{30+inset}' y='{46+i*38}' width='{740-2*inset}' height='32' rx='7' fill='{c}'/>"
        b+=txt(46+inset,67+i*38,t,WHITE,13,"700")
        b+=txt(770-inset-12,67+i*38,s,WHITE,11.5,"400","end")
    b+=txt(400,328,"Each layer answers a different question; masking and RLS do not replace encryption or permissions",MUTE,11.5,"400","middle")
    return svg(800,342,b,"SQL security layers from network to auditing")
D["sql-security-layers"]=d_layers

# ── 12) Always Encrypted ─────────────────────────────────────
def d_ae():
    b=defs_arrow()
    b+=txt(400,28,"Always Encrypted: keys stay with the client",NAVY,19,"700","middle")
    b+=box(20,56,220,100,BLUE,"","",r=10)
    b+=lines(130,82,["Client app","AE-enabled driver","Column Encryption Setting","= Enabled"],WHITE,11.5,18,"middle")
    b+=box(290,56,220,100,NAVY,"","",r=10)
    b+=lines(400,82,["Database","stores ciphertext only","CEK (encrypted by CMK)","+ CMK metadata"],WHITE,11.5,18,"middle")
    b+=box(560,56,220,100,DEEP,"","",r=10)
    b+=lines(670,82,["Key store","Azure Key Vault / cert store","Column master key (CMK)","never sent to the server"],WHITE,11.5,18,"middle")
    b+=arrow(240,92,290,92,BLUE); b+=arrow(290,122,240,122,MUTE)
    b+=txt(265,84,"cipher",MUTE,9.5,"400","middle")
    b+=arrow(560,106,240,106,MUTE,True)
    b+=txt(400,176,"Driver unwraps the CEK with the CMK, encrypts parameters, decrypts results \u2014 the engine never sees plaintext",INK,11.5,"600","middle")
    b+=card(20,192,240,120,BLUEL,"Deterministic",["Same input \u2192 same ciphertext","Equality, joins, GROUP BY, index","Leaks equal-value patterns"],11,19)
    b+=card(280,192,240,120,BLUE,"Randomized",["Same input \u2192 different ciphertext","Stronger protection","No compute without enclave"],11,19)
    b+=card(540,192,240,120,OK,"Secure enclave",["LIKE, ranges, in-place encrypt","SQL Server (VBS), Azure SQL DB","Not MI; no AE in Fabric SQL db"],11,19)
    return svg(800,326,b,"Always Encrypted client driver, column encryption key, column master key and secure enclaves")
D["always-encrypted"]=d_ae

# ── 13) Row-level security ───────────────────────────────────
def d_rls():
    b=defs_arrow()
    b+=txt(400,28,"Row-level security (RLS)",NAVY,19,"700","middle")
    b+=box(20,52,250,120,BLUE,"","",r=10)
    b+=lines(145,76,["Predicate function","inline TVF WITH SCHEMABINDING","RETURNS 1 for allowed rows","uses USER_NAME() or","SESSION_CONTEXT(N'TenantId')"],WHITE,11,18,"middle")
    b+=box(300,52,200,120,NAVY,"","",r=10)
    b+=lines(400,84,["CREATE SECURITY","POLICY","binds function to table","STATE = ON"],WHITE,11.5,18,"middle")
    b+=arrow(270,112,300,112,BLUE)
    b+=card(530,46,250,62,OK,"FILTER predicate",["Silently hides rows: SELECT, UPDATE, DELETE"],10.8)
    b+=card(530,116,250,62,WARN,"BLOCK predicate",["Errors on writes: AFTER INSERT/UPDATE, BEFORE UPDATE/DELETE"],9.8)
    b+=arrow(500,90,530,78,MUTE); b+=arrow(500,130,530,146,MUTE)
    b+=f"<rect x='20' y='196' width='760' height='84' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(34,218,"Same query, different users",NAVY,13,"700")
    b+=lines(34,238,["SELECT * FROM Sales.Orders;  \u2192  tenant A sees only tenant A rows; tenant B sees only tenant B rows",
                     "Filter alone does not stop inserting another tenant's row \u2014 add a block predicate for that"],INK,11.5,18)
    return svg(800,294,b,"Row-level security predicate function, security policy, filter and block predicates")
D["row-level-security"]=d_rls

# ── 14) Isolation levels ─────────────────────────────────────
def d_iso():
    b=""
    b+=txt(400,28,"Isolation levels and the anomalies they prevent",NAVY,19,"700","middle")
    hdr=["Level","Dirty read","Non-repeatable","Phantom","How"]
    xs=[30,250,350,470,560]
    for i,h in enumerate(hdr): b+=txt(xs[i],60,h,NAVY,12.5,"700")
    rows=[("READ UNCOMMITTED","x","x","x","no shared locks"),
          ("READ COMMITTED (locking)","ok","x","x","short shared locks"),
          ("READ COMMITTED SNAPSHOT","ok","x","x","row versions per statement"),
          ("REPEATABLE READ","ok","ok","x","hold shared locks"),
          ("SNAPSHOT","ok","ok","ok","versions per transaction"),
          ("SERIALIZABLE","ok","ok","ok","key-range locks")]
    for r,row in enumerate(rows):
        y=70+r*34
        b+=f"<rect x='20' y='{y}' width='760' height='30' rx='5' fill='{PALE if r%2 else PALE2}'/>"
        b+=txt(30,y+20,row[0],INK,12,"600")
        for j in range(1,4):
            v=row[j]
            b+=txt(xs[j]+30,y+20,"\u2714 prevented" if v=="ok" else "\u2716 possible",OK if v=="ok" else BAD,11.5,"600","middle")
        b+=txt(xs[4],y+20,row[4],MUTE,11.5)
    b+=lines(30,292,["RCSI and SNAPSHOT: readers don't block writers; SNAPSHOT raises an update-conflict error (3960) on concurrent writes.",
                     "Azure SQL Database and SQL database in Fabric enable READ_COMMITTED_SNAPSHOT by default."],MUTE,11.3,18)
    return svg(800,326,b,"Transaction isolation levels, row versioning and prevented anomalies")
D["isolation-levels"]=d_iso

# ── 15) Query tuning tools ───────────────────────────────────
def d_tuning():
    b=defs_arrow()
    b+=txt(400,28,"Query tuning tools: now vs. history",NAVY,19,"700","middle")
    cards=[("Execution plan",BLUEL,["Estimated vs actual","Operators, row estimates","Warnings, missing index","One query, deep detail"]),
           ("DMVs",BLUE,["sys.dm_exec_requests","sys.dm_exec_query_stats","sys.dm_os_wait_stats","Live / since restart"]),
           ("Query Store",NAVY,["Plans + runtime stats","Regressed queries","Force a known-good plan","History per database"]),
           ("Query Perf. Insight",DEEP,["Azure SQL Database only","Portal view on Query Store","Top CPU, duration, count","Quick triage"])]
    for i,(t,c,items) in enumerate(cards):
        b+=card(20+i*192,50,180,150,c,t,items,11,20,13)
    b+=arrow(30,226,770,226,BLUE)
    b+=txt(30,248,"right now",MUTE,11.5,"600")
    b+=txt(770,248,"over time",MUTE,11.5,"600","end")
    b+=txt(400,272,"Query Store is on by default in Azure SQL Database and new SQL Server 2022+ databases",MUTE,11.5,"400","middle")
    return svg(800,288,b,"Execution plans, DMVs, Query Store and Query Performance Insight")
D["query-tuning-tools"]=d_tuning

# ── 16) Blocking vs deadlocks ────────────────────────────────
def d_block():
    b=defs_arrow()
    b+=txt(400,28,"Blocking chain vs. deadlock",NAVY,19,"700","middle")
    b+=txt(200,56,"Blocking: someone waits",NAVY,14,"700","middle")
    b+=box(40,70,100,44,BAD,"SPID 51","head blocker",fs=13,sfs=10)
    b+=box(160,70,100,44,WARN,"SPID 52","waits on 51",fs=13,sfs=10)
    b+=box(280,70,100,44,WARN,"SPID 53","waits on 52",fs=13,sfs=10)
    b+=arrow(160,92,140,92,MUTE); b+=arrow(280,92,260,92,MUTE)
    b+=lines(40,140,["Ends when 51 commits or rolls back","Find: sys.dm_exec_requests.blocking_session_id","Fix: short transactions, good indexes, RCSI"],INK,11.3,18)
    b+=txt(600,56,"Deadlock: a cycle",NAVY,14,"700","middle")
    b+=box(470,70,110,44,BLUE,"Session A","holds R1, wants R2",fs=13,sfs=9.5)
    b+=box(640,70,110,44,NAVY,"Session B","holds R2, wants R1",fs=13,sfs=9.5)
    b+=f"<path d='M580,82 C610,60 610,60 640,82' fill='none' stroke='{BAD}' stroke-width='2' marker-end='url(#ah)'/>"
    b+=f"<path d='M640,104 C610,126 610,126 580,104' fill='none' stroke='{BAD}' stroke-width='2' marker-end='url(#ah)'/>"
    b+=lines(440,140,["Lock monitor picks a victim \u2192 error 1205","Victim rolled back; retry the transaction","Fix: same object order, short txns, indexes","Capture: system_health / xml_deadlock_report"],INK,11.3,18)
    b+=f"<line x1='400' y1='48' x2='400' y2='220' stroke='{LINE}' stroke-width='1.5'/>"
    b+=txt(400,250,"Blocking resolves by itself when the blocker finishes; a deadlock never does without a victim",MUTE,11.5,"400","middle")
    return svg(800,266,b,"Blocking chain with head blocker compared to a deadlock cycle and victim")
D["blocking-deadlocks"]=d_block

# ── 17) SQL Database Projects CI/CD ──────────────────────────
def d_sqlproj():
    b=defs_arrow()
    b+=txt(400,28,"SQL Database Projects CI/CD",NAVY,19,"700","middle")
    steps=[("Author","SDK-style .sqlproj","*.sql per object",BLUEL),
           ("Commit + PR","feature branch","review, build check",BLUE),
           ("Build","dotnet build","\u2192 .dacpac model",NAVY),
           ("Test","unit + integration","on a test database",DEEP),
           ("Publish","SqlPackage /a:Publish","diff \u2192 deploy script",OK)]
    x=14
    for i,(t,s1,s2,c) in enumerate(steps):
        b+=box(x,52,144,84,c,"",r=10)
        b+=txt(x+72,78,t,WHITE,14,"700","middle")
        b+=txt(x+72,100,s1,PALE,10.5,"400","middle")
        b+=txt(x+72,118,s2,PALE,10.5,"400","middle")
        if i<4: b+=arrow(x+144,94,x+156,94,BLUE)
        x+=156
    b+=card(14,156,380,112,BLUEL,"Inside the project",["Pre/post-deployment scripts: reference data via MERGE","Database references, SQLCMD variables","Build validates object references (model)"],11,20)
    b+=card(406,156,380,112,WARN,"Schema drift",["Target changed outside the pipeline?","SqlPackage /a:DriftReport, DeployReport","or schema compare project \u2194 database"],11,20)
    return svg(800,284,b,"SDK-style SQL project build to dacpac, test, publish and schema drift detection")
D["sqlproj-cicd"]=d_sqlproj

# ── 18) Deployment controls ──────────────────────────────────
def d_controls():
    b=defs_arrow()
    b+=txt(400,28,"Controls on a database deployment pipeline",NAVY,19,"700","middle")
    stages=[("feature branch",BLUEL),("PR \u2192 main",BLUE),("CI build",NAVY),("test env",DEEP),("prod env",OK)]
    x=20
    for i,(t,c) in enumerate(stages):
        b+=box(x,52,136,44,c,t,fs=13,r=8)
        if i<4: b+=arrow(x+136,74,x+156,74,BLUE)
        x+=156
    gates=[(176,"Branch policy",["Min reviewers","Build validation","Code owners by path"]),
           (332,"Trigger",["CI on merge to main","Path filters","No manual builds"]),
           (488,"Checks",["Deploy report review","Tests must pass","Drift check"]),
           (644,"Approvals",["Environment approvers","Protected prod","Audit trail"])]
    for gx,t,items in gates:
        b+=card(gx-20,112,148,104,WARN,t,items,10.8,18,12)
    b+=f"<rect x='20' y='232' width='760' height='60' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(34,254,"Secrets",NAVY,13,"700")
    b+=txt(100,254,"Key Vault-backed variables or repository secrets; workload identity federation instead of stored passwords;",INK,11.3)
    b+=txt(100,274,"never commit connection strings in .sqlproj, publish profiles or instruction files",INK,11.3)
    return svg(800,306,b,"Branch policies, triggers, checks, environment approvals and secrets in a deployment pipeline")
D["deployment-controls"]=d_controls

# ── 19) Data API builder architecture ────────────────────────
def d_dab():
    b=defs_arrow()
    b+=txt(400,28,"Data API builder (DAB)",NAVY,19,"700","middle")
    b+=card(20,48,250,234,BLUEL,"dab-config.json",
            ["data-source","  database-type: mssql","  connection-string: @env(...)","runtime","  rest / graphql / mcp paths","  host.authentication, cors","entities","  source: table | view | proc","  permissions: role + actions","  relationships, cache, mappings"],10.8,18)
    b+=box(300,110,170,96,NAVY,"","",r=10)
    b+=lines(385,140,["DAB engine","container / App Service","/ Container Apps","no custom API code"],WHITE,11,17,"middle")
    b+=arrow(270,158,300,158,BLUE)
    eps=[("REST  /api/<entity>","$filter $orderby $select $first $after",BLUE),
         ("GraphQL  /graphql","query, mutation, relationships, first/after",NAVY),
         ("MCP  /mcp","dml-tools for agents (SQL MCP Server)",DEEP)]
    for i,(t,s,c) in enumerate(eps):
        y=56+i*76
        b+=box(500,y,280,64,c,t,s,fs=13,sfs=10.5,r=9)
        b+=arrow(470,158,500,y+32,MUTE)
    b+=txt(400,304,"Roles: anonymous, authenticated or custom (X-MS-API-ROLE); cache is per entity with ttl-seconds",MUTE,11.3,"400","middle")
    return svg(800,320,b,"Data API builder configuration, engine and REST, GraphQL and MCP endpoints")
D["dab-architecture"]=d_dab

# ── 20) Change handling ──────────────────────────────────────
def d_change():
    b=""
    b+=txt(400,28,"Reacting to data changes: which mechanism?",NAVY,19,"700","middle")
    hdr=["Mechanism","What you get","Best for"]
    xs=[30,250,540]
    for i,h in enumerate(hdr): b+=txt(xs[i],58,h,NAVY,12.5,"700")
    rows=[("Change event streaming (preview)","CloudEvents pushed to Event Hubs / Eventstream","Event-driven apps, real-time"),
          ("Change data capture (CDC)","Change tables with column values + operation","ETL, history of every change"),
          ("Change Tracking","Which keys changed + version (no values)","Lightweight sync, polling"),
          ("Azure Functions SQL trigger","Your code runs per batch (uses Change Tracking)","Re-embed rows, call APIs"),
          ("Azure Logic Apps","Low-code workflow on SQL trigger","Notifications, integrations")]
    cols=[BLUEL,BLUE,NAVY,DEEP,OK]
    for r,row in enumerate(rows):
        y=68+r*40
        b+=f"<rect x='20' y='{y}' width='760' height='34' rx='6' fill='{PALE if r%2 else PALE2}'/>"
        b+=f"<rect x='20' y='{y}' width='6' height='34' rx='2' fill='{cols[r]}'/>"
        b+=txt(xs[0],y+22,row[0],INK,11.8,"700")
        b+=txt(xs[1],y+22,row[1],INK,11.3)
        b+=txt(xs[2],y+22,row[2],MUTE,11.3)
    b+=txt(400,290,"CDC isn't available in SQL database in Fabric, or below S3 in Azure SQL Database (DTU)",MUTE,11.3,"400","middle")
    return svg(800,306,b,"Change event streaming, CDC, Change Tracking, Azure Functions SQL trigger and Logic Apps compared")
D["change-handling"]=d_change

# ── 21) Embedding pipeline ───────────────────────────────────
def d_embed():
    b=defs_arrow()
    b+=txt(400,28,"Embedding pipeline inside the database",NAVY,19,"700","middle")
    steps=[("Choose columns","title, description,","tags; not IDs/secrets",BLUEL),
           ("Chunk","AI_GENERATE_CHUNKS","FIXED, size, overlap",BLUE),
           ("Embed","AI_GENERATE_EMBEDDINGS","(chunk USE MODEL m)",NAVY),
           ("Store","vector(1536) column","+ source key, chunk #",DEEP),
           ("Index","CREATE VECTOR INDEX","DiskANN, cosine",OK)]
    x=14
    for i,(t,s1,s2,c) in enumerate(steps):
        b+=box(x,52,144,84,c,"",r=10)
        b+=txt(x+72,78,t,WHITE,14,"700","middle")
        b+=txt(x+72,100,s1,PALE,10.3,"400","middle")
        b+=txt(x+72,118,s2,PALE,10.3,"400","middle")
        if i<4: b+=arrow(x+144,94,x+156,94,BLUE)
        x+=156
    b+=box(250,156,300,52,WARN,"CREATE EXTERNAL MODEL","EMBEDDINGS endpoint + credential (managed identity)",fs=13,sfs=10.3)
    b+=arrow(400,156,400,138,MUTE,True)
    b+=f"<rect x='14' y='226' width='772' height='66' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(28,248,"Keep it fresh",NAVY,13,"700")
    b+=txt(130,248,"trigger \u00b7 Change Tracking + Functions SQL trigger \u00b7 CDC \u00b7 CES \u00b7 Logic Apps \u00b7 Microsoft Foundry",INK,11.3)
    b+=txt(130,270,"Re-embed only changed rows; query vectors must come from the same model and dimensions",INK,11.3)
    return svg(800,306,b,"Choose columns, chunk, generate embeddings, store vectors and build a vector index")
D["embedding-pipeline"]=d_embed

# ── 22) Search choice ────────────────────────────────────────
def d_search():
    b=""
    b+=txt(400,28,"Full-text vs. vector vs. hybrid search",NAVY,19,"700","middle")
    cards=[("Full-text",BLUEL,["CONTAINS, FREETEXT,","  CONTAINSTABLE (RANK)","Exact words, phrases,","  inflections, product codes","Needs full-text index","Misses paraphrases"]),
           ("Semantic vector",BLUE,["VECTOR_DISTANCE /","  VECTOR_SEARCH","Meaning, synonyms,","  other languages","Needs embeddings","Can miss exact codes"]),
           ("Hybrid",NAVY,["Run both, fuse ranks","  with RRF","Mixed queries:","  'error E1234 on login'","Best overall relevance","Two queries + fusion"])]
    for i,(t,c,items) in enumerate(cards):
        b+=card(20+i*260,48,240,170,c,t,items,11.3,20,14)
    b+=txt(400,244,"Ask: do users type exact terms, describe intent, or both?",MUTE,12,"600","middle")
    return svg(800,262,b,"Choosing full-text, semantic vector or hybrid search")
D["search-choice"]=d_search

# ── 23) ANN vs ENN ───────────────────────────────────────────
def d_ann():
    b=""
    b+=txt(400,28,"Exact (ENN) vs. approximate (ANN) vector search",NAVY,19,"700","middle")
    b+=card(20,48,370,214,BLUE,"ENN / kNN \u2014 exact",
            ["SELECT TOP (10) id,","  VECTOR_DISTANCE('cosine', @qv, emb) AS d","FROM dbo.Docs ORDER BY d;","Compares every qualifying row","Recall = 1 (perfect)","Good up to ~50,000 vectors after filters"],11.3,22)
    b+=card(410,48,370,214,NAVY,"ANN \u2014 DiskANN vector index",
            ["SELECT TOP (10) WITH APPROXIMATE ...","FROM VECTOR_SEARCH(TABLE = dbo.Docs AS t,","  COLUMN = emb, SIMILAR_TO = @qv,","  METRIC = 'cosine') AS s ORDER BY s.distance;","Graph traversal: far fewer comparisons","Recall < 1; metric must match the index"],11,22)
    b+=txt(400,286,"Measure ANN recall@k against an ENN baseline on the same query vectors and filters",MUTE,11.5,"400","middle")
    return svg(800,302,b,"Exact nearest neighbor with VECTOR_DISTANCE versus approximate VECTOR_SEARCH with DiskANN")
D["ann-vs-enn"]=d_ann

# ── 24) Vector metrics ───────────────────────────────────────
def d_metrics():
    b=""
    b+=txt(400,28,"Vector distance metrics",NAVY,19,"700","middle")
    cards=[("cosine",BLUEL,["Angle between vectors","Ignores magnitude","0 = same direction, 2 = opposite","Default for text embeddings"]),
           ("euclidean",BLUE,["Straight-line distance","Magnitude matters","0 = identical, grows unbounded","Spatial / measured features"]),
           ("dot",NAVY,["Negative dot product","Smaller = more similar","Fast on normalized vectors","Same ranking as cosine if unit"])]
    for i,(t,c,items) in enumerate(cards):
        b+=card(20+i*260,48,240,130,c,t,items,11.3,19,14)
    b+=f"<rect x='20' y='194' width='760' height='76' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(34,216,"VECTOR_NORMALIZE(@v, 'norm2')",NAVY,12.5,"700")
    b+=txt(300,216,"\u2192 unit-length vector, so cosine and dot rank results identically",INK,11.5)
    b+=txt(34,240,"VECTORPROPERTY(@v, 'Dimensions')",NAVY,12.5,"700")
    b+=txt(300,240,"\u2192 check dimensions/base type before storing or comparing",INK,11.5)
    b+=txt(34,262,"In VECTOR_DISTANCE, lower always means closer; order ascending",MUTE,11.3)
    return svg(800,284,b,"Cosine, euclidean and dot distance metrics with VECTOR_NORMALIZE and VECTORPROPERTY")
D["vector-metrics"]=d_metrics

# ── 25) Hybrid search with RRF ───────────────────────────────
def d_rrf():
    b=defs_arrow()
    b+=txt(400,28,"Hybrid search with reciprocal rank fusion (RRF)",NAVY,19,"700","middle")
    b+=card(20,48,200,140,BLUEL,"Full-text ranks",["1  Doc A","2  Doc B","3  Doc C"],12.5,22)
    b+=card(240,48,200,140,NAVY,"Vector ranks",["1  Doc C","2  Doc A","3  Doc D"],12.5,22)
    b+=arrow(440,118,470,118,BLUE)
    b+=f"<rect x='470' y='48' width='310' height='140' rx='10' fill='{PALE}' stroke='{LINE}'/>"
    b+=txt(625,72,"score = \u03a3 1 / (k + rank),  k = 60",NAVY,13,"700","middle")
    res=["A: 1/61 + 1/62 = 0.0325  \u2192 1st","C: 1/63 + 1/61 = 0.0323  \u2192 2nd","B: 1/62 = 0.0161  \u2192 3rd","D: 1/63 = 0.0159  \u2192 4th"]
    b+=lines(484,98,res,INK,11.8,22)
    b+=lines(20,214,["Fuse ranks, not raw scores: full-text RANK and vector distance use different scales.",
                     "A row found by only one method still scores; rows found by both rise to the top.",
                     "In T-SQL: rank each list with ROW_NUMBER(), FULL OUTER JOIN on key, sum 1.0/(k + rank)."],INK,11.5,20)
    return svg(800,284,b,"Reciprocal rank fusion combining full-text and vector rankings")
D["hybrid-rrf"]=d_rrf

# ── 26) RAG in SQL ───────────────────────────────────────────
def d_rag():
    b=defs_arrow()
    b+=txt(400,28,"Retrieval-augmented generation from T-SQL",NAVY,19,"700","middle")
    steps=[("1 Question","@q nvarchar",BLUEL),
           ("2 Embed","AI_GENERATE_EMBEDDINGS",BLUE),
           ("3 Retrieve","VECTOR_SEARCH top k",NAVY),
           ("4 Context","FOR JSON PATH",DEEP)]
    x=20
    for i,(t,s,c) in enumerate(steps):
        b+=box(x,50,176,60,c,t,s,fs=13.5,sfs=10.5)
        if i<3: b+=arrow(x+176,80,x+194,80,BLUE)
        x+=194
    steps2=[("5 Prompt","JSON_OBJECT messages",DEEP),
            ("6 Call model","sp_invoke_external_rest_endpoint",WARN),
            ("7 Extract","JSON_VALUE(@response, ...)",OK),
            ("8 Answer","return + cite sources",BLUE)]
    x=602
    for i,(t,s,c) in enumerate(steps2):
        b+=box(x,140,176,60,c,t,s,fs=13.5,sfs=9.8)
        if i<3: b+=arrow(x,170,x-18,170,BLUE)
        x-=194
    b+=arrow(690,110,690,140,BLUE)
    b+=f"<rect x='20' y='218' width='760' height='78' rx='9' fill='{PALE}' stroke='{LINE}'/>"
    b+=lines(34,240,["Response path: $.result.choices[0].message.content  (the procedure wraps the HTTP body in \"result\")",
                     "Ground only on rows the caller may read (RLS/filters run in step 3); send minimal columns.",
                     "Use a database scoped credential (managed identity) \u2014 never embed keys in the payload."],INK,11.3,19)
    return svg(800,310,b,"RAG pipeline: embed the question, vector search, JSON context, call the model, extract the answer")
D["rag-sql"]=d_rag

# write all + catalog
def main():
    cat=["# Diagram catalog (id \u2014 concept). Reference in HTML via <figure class=\"diagram\" data-svg=\"ID\">.",""]
    for did,fn in D.items():
        s=fn()
        open(os.path.join(OUT,did+".svg"),"w",encoding="utf-8").write(s)
        title=s.split("<title>",1)[1].split("</title>",1)[0] if "<title>" in s else ""
        cat.append(f"- {did} \u2014 {html.unescape(title)}")
    open(os.path.join(HERE,"content","diagram_catalog.md"),"w",encoding="utf-8").write("\n".join(cat)+"\n")
    print(f"wrote {len(D)} SVG diagrams to {OUT}")
    for did in D: print("  -", did)

if __name__=="__main__":
    main()
