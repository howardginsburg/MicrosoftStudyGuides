import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).parent
MCP = "https://learn.microsoft.com/api/mcp"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "MCP-Protocol-Version": "2025-03-26",
}
DOMAINS = [
    ("Manage identity, access, and governance", "20–25%", [
        ("Secure access to resources by using Microsoft Entra ID", [
            "Implement and configure Privileged Identity Management (PIM)",
            "Implement conditional access policies",
            "Implement and configure authentication methods, including multifactor authentication (MFA) and passwordless",
            "Implement and configure identity for applications, including enterprise applications and app registrations",
            "Manage OAuth permission grants and consent settings",
            "Implement and configure managed identities for Azure resources",
        ]),
        ("Secure secrets and keys by using Azure Key Vault", [
            "Deploy Key Vault",
            "Configure Key Vault settings",
            "Configure access to Key Vault",
            "Configure firewall settings on Key Vault",
            "Manage keys, secrets, and certificates",
            "Scan for secrets by using Defender Cloud Security Posture Management (Defender CSPM)",
            "Implement Defender for Key Vault",
        ]),
        ("Implement governance to enforce security and regulatory compliance", [
            "Implement and configure security controls by using Azure Policy, including built-in and custom policy definitions",
            "Evaluate regulatory compliance by using Microsoft Defender for Cloud",
            "Implement and configure security controls in Defender for Cloud, including security standards and recommendations",
            "Implement resource locks",
            "Manage Azure built-in role assignments",
            "Manage custom roles, including Azure roles and Microsoft Entra roles",
            "Evaluate and remediate overprivileged access assignments by using Azure role-based access control (RBAC)",
            "Configure security controls for backup protection by using Azure Backup security features",
            "Implement and configure security controls by using infrastructure as code",
        ]),
    ]),
    ("Secure storage, databases, and networking", "25–30%", [
        ("Implement security for storage accounts", [
            "Implement and configure security for storage accounts",
            "Configure Azure Storage firewall rules",
            "Implement Defender for Storage threat protection configurations",
            "Manage access to storage, including access policies",
        ]),
        ("Implement security for databases", [
            "Implement platform-level security configurations in Azure SQL",
            "Configure database auditing for Azure SQL Database and Azure SQL Managed Instance",
            "Configure Defender for Databases protection across Azure database services",
        ]),
        ("Implement security for Azure network services", [
            "Implement and manage network security groups (NSGs) and application security groups (ASGs)",
            "Implement and configure network access policies by using Azure Virtual Network Manager",
            "Configure security for an Azure Virtual WAN",
            "Implement and configure security for virtual private network (VPN) connections",
            "Implement and configure Microsoft Entra Private Access",
            "Configure Azure private endpoints to secure access to Azure platform as a service (PaaS) resources",
            "Configure Azure Private Link services to secure access to network resources",
            "Implement and configure Azure Firewall",
            "Evaluate effective security rules by using Azure Network Watcher diagnostics",
        ]),
    ]),
    ("Secure compute", "20–25%", [
        ("Implement security for AI", [
            "Identify overexposure of data in SharePoint",
            "Identify risks related to Microsoft Copilot and AI apps by using Microsoft Purview Data Security Posture Management (DSPM)",
            "Enable and configure real-time protection for Microsoft Copilot Studio agents",
            "Implement conditional access for Microsoft Entra Agent ID",
            "Analyze blast radius for security risks related to Entra Agent ID by using Defender XDR",
            "Manage Entra Agent ID access",
            "Configure and deploy AI Gateway in Azure API Management for Microsoft Foundry",
            "Enable Defender for AI Service in Cloud Workload Protection in Defender for Cloud",
            "Configure guardrails for agent security in Foundry",
            "Monitor AI security by using the Data and AI security dashboard in Defender for Cloud",
            "Manage agents in Microsoft 365 admin center",
        ]),
        ("Implement security for servers and virtual machines (VMs)", [
            "Implement and configure disk encryption",
            "Plan and implement Azure Bastion",
            "Enable and enforce use of just-in-time (JIT) VM access",
            "Extend security controls to hybrid and multicloud servers by using Azure Arc",
            "Onboard servers to Defender for Servers in Defender for Cloud, including hybrid and multicloud scenarios",
            "Configure Defender for Servers settings, including vulnerability scanning, and endpoint detection and response (EDR)",
            "Implement and manage agentless scanning for VMs in Defender for Servers",
            "Configure security features on a VM, including secure boot, virtual Trusted Platform Module (vTPM), integrity monitoring, and security type",
            "Enforce security configuration of Azure-managed servers by using Azure Machine Configuration",
        ]),
        ("Implement security for application platform services", [
            "Detect misconfigurations and runtime risks in container workloads by using Defender for Containers",
            "Implement and configure security controls for Azure Kubernetes Service (AKS)",
            "Implement and configure security controls for Azure Container Registry",
            "Implement and configure security controls for Azure Container Instances and Azure Container Apps",
            "Implement and configure security controls for Azure Functions, including authentication and network access",
            "Implement and configure security controls for Azure Logic Apps",
            "Implement and configure security controls for Azure App Service",
            "Implement and configure Azure Web Application Firewall",
            "Implement security policies for back-end API protection by using API Management",
        ]),
    ]),
    ("Manage and monitor security posture", "20–25%", [
        ("Manage security posture by using Defender for Cloud", [
            "Identify security risks by using Defender CSPM",
            "Evaluate compliance against security frameworks by using Defender for Cloud",
            "Enable and configure Defender for Cloud workload protection plans",
            "Connect hybrid cloud and multicloud environments to Defender for Cloud, including Amazon Web Services (AWS) and Google Cloud Platform (GCP)",
            "Configure Microsoft Defender Vulnerability Management settings for Azure VMs",
            "Discover unprotected assets and vulnerabilities by using Microsoft Defender External Attack Surface Management (EASM)",
        ]),
        ("Implement activity and event collection in Microsoft Sentinel", [
            "Create and connect workspaces in Microsoft Sentinel",
            "Assign roles in Microsoft Sentinel",
            "Implement and use content hub solutions",
            "Configure and use Microsoft data connectors for Azure resources",
            "Implement and configure syslog and Common Event Format (CEF) event collections",
            "Implement and configure collection of Windows Security events by using data collection rules, including Windows Event Forwarding (WEF)",
            "Create custom log tables in the workspace to store ingested data",
            "Implement automation rules and playbooks in Microsoft Sentinel",
            "Implement data retention in Microsoft Sentinel data stores",
            "Query Microsoft Purview Audit in Defender XDR",
        ]),
        ("Implement Microsoft Security Copilot", [
            "Configure workspaces for Security Copilot",
            "Manage permissions and roles in Security Copilot",
            "Enable and configure plugins",
            "Enable and configure Microsoft agents and Security Store agents",
        ]),
    ]),
]


def rpc(obj, session=None):
    headers = dict(HEADERS)
    if session:
        headers["Mcp-Session-Id"] = session
    req = urllib.request.Request(
        MCP, data=json.dumps(obj).encode(), headers=headers, method="POST"
    )
    with urllib.request.urlopen(req, timeout=90) as response:
        body = response.read().decode()
        session = response.headers.get("Mcp-Session-Id", session)
    payload = next((line[6:] for line in body.splitlines() if line.startswith("data: ")), "{}")
    return json.loads(payload), session


def call_tool(name, arguments, serial, session):
    result, session = rpc({
        "jsonrpc": "2.0",
        "id": serial,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }, session)
    if "error" in result:
        raise RuntimeError(json.dumps(result["error"]))
    content = result["result"].get("content", [])
    return "\n".join(item.get("text", "") for item in content if item.get("type") == "text"), session


def normalize_fetch_url(url):
    url = url.split("#", 1)[0]
    return re.sub(r"^https://learn\.microsoft\.com/", "https://learn.microsoft.com/en-us/", url)


def clean(text, limit):
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text[:limit].rstrip() + ("\n[… page excerpt shortened …]" if len(text) > limit else "")


def main():
    initialized, session = rpc({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {
            "protocolVersion": "2025-03-26", "capabilities": {},
            "clientInfo": {"name": "sc500-study-guide", "version": "1.0"},
        },
    })
    if "error" in initialized:
        raise RuntimeError(initialized["error"])
    rpc({"jsonrpc": "2.0", "method": "notifications/initialized"}, session)
    serial = 2
    fetched = {}
    packs = [[] for _ in DOMAINS]
    for domain_index, (domain, weight, groups) in enumerate(DOMAINS):
        objective_index = 0
        for group_index, (group, objectives) in enumerate(groups, 1):
            for objective in objectives:
                objective_index += 1
                query = f"Microsoft Learn {objective} {group}"
                raw, session = call_tool("microsoft_docs_search", {"query": query}, serial, session)
                serial += 1
                try:
                    search = json.loads(raw)
                    results = search.get("results", [])
                except json.JSONDecodeError:
                    results = []
                selected = next((
                    item for item in results
                    if "learn.microsoft.com" in item.get("contentUrl", "")
                    and "/study-guides/" not in item.get("contentUrl", "")
                    and "/certifications/" not in item.get("contentUrl", "")
                ), None)
                if not selected and results:
                    selected = results[0]
                if selected:
                    source_url = normalize_fetch_url(selected["contentUrl"])
                    if source_url not in fetched:
                        try:
                            text, session = call_tool("microsoft_docs_fetch", {"url": source_url}, serial, session)
                            serial += 1
                            fetched[source_url] = text
                        except (urllib.error.HTTPError, RuntimeError) as error:
                            fetched[source_url] = f"Fetch error: {error}"
                    excerpt = clean(selected.get("content", ""), 1100)
                    page = clean(fetched[source_url], 2400)
                    page_title = selected.get("title", objective)
                else:
                    source_url = ""
                    excerpt = "No matching result returned by official Microsoft Docs Search."
                    page = ""
                    page_title = objective
                packs[domain_index].append(
                    f"### {domain_index + 1}.{objective_index} {objective}\n\n"
                    f"**Skill group:** {group}\n\n"
                    f"**Microsoft Docs Search query:** {query}\n\n"
                    f"**Verified source:** {page_title} — {source_url or 'No verified URL returned'}\n\n"
                    f"**Search evidence:**\n\n{excerpt}\n\n"
                    f"**Fetched page evidence:**\n\n{page or 'No page was fetched.'}\n"
                )
                print(f"{domain_index + 1}.{objective_index}: {'OK' if source_url else 'NO SEARCH RESULT'} {source_url}", flush=True)

    for index, (domain, weight, _) in enumerate(DOMAINS):
        text = (
            f"# SC-500 research — Domain {index + 1}: {domain} ({weight})\n\n"
            "Research gathered from public Microsoft Learn using `microsoft_docs_search` followed by "
            "`microsoft_docs_fetch`. Each objective lists a search result and evidence from its fetched page. "
            "Page excerpts are research notes, not guide prose; published explanations are independently paraphrased.\n\n"
            + "\n\n".join(packs[index])
        )
        (ROOT / "content" / f"learn_src_d{index + 1}.md").write_text(text, encoding="utf-8")

    # Code samples are sought only where a code/configuration example materially helps.
    sample_queries = [
        ("Azure Policy Bicep policy definition assignment", "bicep"),
        ("Azure role assignment Bicep built-in role principal scope", "bicep"),
        ("Microsoft Sentinel KQL SecurityEvent query", "kusto"),
    ]
    samples = []
    for query, language in sample_queries:
        raw, session = call_tool("microsoft_code_sample_search", {"query": query, "language": language}, serial, session)
        serial += 1
        try:
            results = json.loads(raw).get("results", [])
        except json.JSONDecodeError:
            results = []
        samples.append(f"## {query}\n\n" + (
            "\n\n".join(f"- {item.get('description', '')}\n  Source: {item.get('link', '')}\n  Snippet:\n\n```{item.get('language', '')}\n{item.get('codeSnippet') or ''}\n```" for item in results[:3])
            or "No code samples returned."
        ))
    (ROOT / "content" / "learn_code_samples.md").write_text(
        "# Microsoft Learn code-sample search evidence\n\n" + "\n\n".join(samples),
        encoding="utf-8",
    )


if __name__ == "__main__":
    (ROOT / "content").mkdir(parents=True, exist_ok=True)
    main()
