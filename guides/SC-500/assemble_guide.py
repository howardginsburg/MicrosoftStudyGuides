"""Assemble the original SC-500 source fragments from the authored topic data."""
import html
import json
import re
from pathlib import Path
from research_mcp import DOMAINS

ROOT = Path(__file__).parent
H = html.escape
BLUEPRINT = 'https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-500'


def sources_for(pack, d, n):
    m = re.search(rf'(?ms)^### {d}\.{n} .+?(?=^### [1-4]\.\d+ |\Z)', pack)
    if not m:
        raise ValueError(f'Missing research for {d}.{n}')
    block = m.group()
    sources = re.findall(r'\*\*(?:Additional fetched source|Verified source):\*\* (.+?) — (https://learn\.microsoft\.com/\S+)', block)
    if not sources:
        raise ValueError(f'Missing citation for {d}.{n}')
    supplemental = re.findall(r'\*\*Supplemental fetched source:\*\* (.+?) — (https://learn\.microsoft\.com/\S+)', block)
    return [sources[-1], *supplemental]


def load_extra(filename):
    extras = {}
    for line in (ROOT / filename).read_text(encoding='utf-8').splitlines():
        d, n, stem, correct, a, b, c, explanation = line.split('|')
        extras.setdefault((int(d), int(n)), []).append((stem, correct, a, b, c, explanation))
    return extras


def question(d, number, oid, stem, answers, explanation, urls):
    index = (number - 1) % 4
    opts = answers[1:]
    opts.insert(index, answers[0])
    letters = 'abcd'
    return {'id': f'q{d}-{number:03}', 'objective': oid, 'type': 'single',
            'stem': stem, 'options': [{'id': letters[i], 'text': text} for i, text in enumerate(opts)],
            'answer': letters[index], 'explanation': explanation, 'refs': urls}


def main():
    weights = {title: weight for title, weight, _ in DOMAINS}
    config = {'exam':'SC-500', 'title':'Implementing End-to-End Security Controls for Cloud and AI Workloads',
              'description':'Identity, governance, data, network, compute, AI, and security posture controls for cloud and AI workloads.',
              'doc_title':'SC-500 Study Guide — Cloud and AI Security', 'brand':'SC-500',
              'brand_sub':'Unofficial study guide', 'official_url':BLUEPRINT, 'weights':weights,
              'status':'complete', 'last_refreshed':'2026-12-10',
              'passing_note':'Microsoft reports a passing score of 700/1000; this simulator’s percentage-based readiness estimate is unofficial and is not an exam score.',
              'fragments':['frontmatter.html']+[f'domain{i}.html' for i in range(1,5)]+['appendices.html'],
              'output_html':'SC-500.html'}
    (ROOT/'config.json').write_text(json.dumps(config,indent=2,ensure_ascii=False)+'\n')
    outline=['# SC-500 official objective outline', '', f'Blueprint: {BLUEPRINT} (retrieved 2026-12-10). Objective titles reproduce the official skills measured; explanations and practice are original.', '']
    extras=load_extra('extra_questions.txt')
    additional=load_extra('additional_questions.txt')
    examples = {
        (1,22): ('bicep', "param policyDefinitionId string\n\nresource assignment 'Microsoft.Authorization/policyAssignments@2023-04-01' = {\n  name: 'security-baseline'\n  properties: {\n    policyDefinitionId: policyDefinitionId\n    displayName: 'Security baseline'\n  }\n}", 'Example: assign an existing definition at the deployment resource-group scope. Supply a valid definition ID and any required parameters.'),
        (4,12): ('kql', 'SecurityEvent\n| where TimeGenerated > ago(1d)\n| summarize Events = count() by Computer\n| order by Events desc', 'Example: check event volume by computer after collection. Absence of rows requires checking connector, rules, time range and permissions.'),
    }
    for d,(title,weight,groups) in enumerate(DOMAINS,1):
        rows=[line.split('|') for line in (ROOT/f'topics_d{d}.txt').read_text(encoding='utf-8').splitlines() if line.strip()]
        if any(len(row)!=8 for row in rows):
            raise ValueError(f'Bad topic field count in domain {d}: {[i+1 for i,r in enumerate(rows) if len(r)!=8]}')
        pack=(ROOT/'content'/f'learn_src_d{d}.md').read_text(encoding='utf-8')
        outline += [f'## Domain {d}: {title} ({weight}) — `domain{d}` / `d{d}`','']
        out=[f'<section class="domain" id="domain{d}" data-domain="{d}">', f'<h1 id="d{d}">Domain {d} — {H(title)} <span class="weight">{weight}</span></h1>', '<p class="domain-intro">Use the concepts, distinctions and original practice scenarios below alongside hands-on work and the linked Microsoft Learn documentation.</p>']
        bank=[]; n=0; objectives_by_number={}
        for g,(group,objectives) in enumerate(groups,1):
            outline += [f'### {d}.{g} {group} — `sg-{d}-{g}` / `g-{d}-{g}`','']
            out.append(f'<section class="skillgroup" id="sg-{d}-{g}"><h2 id="g-{d}-{g}">{d}.{g} {H(group)}</h2>')
            for k, objective in enumerate(objectives,1):
                n+=1; oid=f'{d}.{g}.{k}'
                objectives_by_number[n]=oid
                concept,fact1,fact2,stem,correct,a,b,c=rows[n-1]
                sources=sources_for(pack,d,n)
                links=''.join(f'<li><a href="{H(url,quote=True)}">{H(source_title)}</a></li>' for source_title,url in sources)
                urls=[url for _,url in sources]
                outline.append(f'- {oid} {objective} — `obj-{d}-{g}-{k}` / `o-{d}-{g}-{k}`')
                out += [f'<section class="objective" id="obj-{d}-{g}-{k}" data-skill="{oid}"><h3 id="o-{d}-{g}-{k}">{oid} {H(objective)}</h3>',
                        f'<div class="concept"><p>{H(concept)}</p></div>',
                        f'<div class="facts"><h4>Key facts</h4><ul><li>{H(fact1)}</li><li>{H(fact2)}</li></ul></div>']
                if n==1: out.append(f'<figure class="diagram" data-svg="domain{d}-flow"><figcaption>One example control flow for this domain; it is not a complete architecture.</figcaption></figure>')
                if (d,n) in examples:
                    lang,code,caption=examples[(d,n)]
                    out.append(f'<div class="code"><p>{H(caption)}</p><pre><code class="lang-{lang}">{H(code)}</code></pre></div>')
                out += [f'<div class="tips"><h4>Exam tips &amp; gotchas</h4><ul><li>{H(fact1)}</li><li>{H(fact2)}</li></ul></div>',
                        '<div class="practice"><h4>Practice</h4>',
                        f'<details class="q"><summary><b>Q1.</b> {H(stem)}</summary><div class="answer"><b>Answer:</b> {H(correct)}. <em>Why:</em> {H(concept)}</div></details>',
                        f'<details class="q"><summary><b>Q2.</b> What additional consideration matters when you {H(objective[0].lower()+objective[1:])}?</summary><div class="answer"><b>Answer:</b> {H(fact2)} <em>Why:</em> {H(fact1)}</div></details></div>',
                        f'<div class="learn-more"><b>Learn more</b><ul>{links}</ul></div></section>']
                bank.append(question(d,len(bank)+1,oid,stem,[correct,a,b,c],f'{correct} is the best choice. {concept} {fact1} The other options do not provide this control.',urls))
                if (d,n) in extras:
                    for stem2,answer2,x,y,z,reason in extras[(d,n)]:
                        bank.append(question(d,len(bank)+1,oid,stem2,[answer2,x,y,z],reason,urls))
            out.append('</section>'); outline.append('')
        if n!=len(rows): raise ValueError(f'Domain {d}: {n} objectives but {len(rows)} rows')
        # Append later additions so existing simulator question IDs remain stable.
        for (domain, number), questions in additional.items():
            if domain != d:
                continue
            oid=objectives_by_number[number]
            urls=[url for _,url in sources_for(pack,d,number)]
            for stem,answer,a,b,c,reason in questions:
                bank.append(question(d,len(bank)+1,oid,stem,[answer,a,b,c],reason,urls))
        out.append('</section>')
        (ROOT/'content'/f'domain{d}.html').write_text('\n'.join(out)+'\n',encoding='utf-8')
        (ROOT/'questions'/f'domain{d}.json').write_text(json.dumps({'domain':d,'domain_title':title,'questions':bank},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    (ROOT/'questions'/'scenarios.json').write_text('{"scenarios": []}\n')
    (ROOT/'content'/'TEMPLATE_PUBLIC.md').write_text('\n'.join(outline)+'\n',encoding='utf-8')
    (ROOT/'content'/'frontmatter.html').write_text('''<section class="frontmatter"><h1>SC-500: Implementing End-to-End Security Controls for Cloud and AI Workloads</h1>
<p>This independent study guide follows the <a href="''' + BLUEPRINT + '''">official SC-500 skills measured</a>, retrieved December 10, 2026. Work through each objective, practice in a lab, and review the linked documentation. Product availability, licensing and portal experiences change; verify them before implementation.</p>
<h2>How to use this guide</h2><p>Study the concepts and gotchas, answer each reveal question before opening it, and use the matching simulator bank to find gaps. Practice questions are not actual exam items and do not predict your exam score.</p>
<h2>Exam blueprint</h2><table><thead><tr><th>Domain</th><th>Weight</th></tr></thead><tbody>''' + ''.join(f'<tr><td>{H(t)}</td><td>{H(w)}</td></tr>' for t,w,_ in DOMAINS) + '''</tbody></table>
<p>Microsoft reports a passing score of 700 on a 1,000-point scale. The simulator’s percentage and readiness estimate are not an official scaled score.</p>
<h2>Disclaimer &amp; attribution</h2><p>This independent, unofficial guide is not affiliated with or endorsed by Microsoft. Product names are trademarks used nominatively. Explanations, diagrams, and questions are original and grounded in public Microsoft Learn documentation; objective titles reproduce the public blueprint. No warranty is provided.</p></section>''',encoding='utf-8')
    (ROOT/'content'/'appendices.html').write_text('''<section class="appendices"><h1>Quick reference</h1><table><thead><tr><th>Requirement</th><th>Starting point</th><th>Distinction</th></tr></thead><tbody>
<tr><td>Temporary privileged role</td><td>PIM eligibility and activation</td><td>Not permanent active access</td></tr>
<tr><td>Prevent resource deletion</td><td>CanNotDelete lock</td><td>Management-plane protection, not data authorization</td></tr>
<tr><td>Private PaaS access</td><td>Private endpoint and DNS</td><td>Public access may still need separate restriction</td></tr>
<tr><td>Central network traffic filtering</td><td>Azure Firewall and routing</td><td>Traffic must traverse the firewall</td></tr>
<tr><td>Protect a web application</td><td>Web Application Firewall</td><td>HTTP-layer protection differs from an NSG</td></tr>
<tr><td>Investigate cloud attack paths</td><td>Defender CSPM</td><td>Posture is different from workload threat detection</td></tr>
<tr><td>Automate incident response</td><td>Sentinel automation rule and playbook</td><td>Configure permissions as well as triggers</td></tr>
</tbody></table><h2>Rapid review</h2><p>For a VM management port needed temporarily, consider JIT; for private administrative connectivity, consider Bastion. For a service consuming secrets, grant a managed identity suitable vault access; a firewall alone is not authorization.</p><h2>Glossary</h2><p>PIM: Privileged Identity Management. CSPM: cloud security posture management. NSG: network security group. ASG: application security group. JIT: just-in-time. DCR: data collection rule. EDR: endpoint detection and response.</p></section>''',encoding='utf-8')

if __name__=='__main__': main()
