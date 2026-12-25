"""Regenerate the personalized SVG assets for Deeksha Nayak.

Run from the repository root:
    python3 generator/generate.py

Requires Python 3.9+ and only the standard library.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
PALETTES = {
    "dark": {"bg":"#0d1117","panel":"#161b22","border":"#30363d","text":"#e6edf3","muted":"#8b949e","accent":"#2dd4bf","blue":"#38bdf8","green":"#a3e635"},
    "light":{"bg":"#ffffff","panel":"#f6f8fa","border":"#d0d7de","text":"#1f2328","muted":"#59636e","accent":"#0d9488","blue":"#0284c7","green":"#4d7c0f"},
}

def wrap(p, w, h, body, label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}"><style>.mono{{font-family:monospace}}.sans{{font-family:Arial,Helvetica,sans-serif}}</style>{body}</svg>'

def header(p):
    return wrap(p,900,260,f"""
<rect x="1" y="1" width="898" height="258" rx="14" fill="{p['bg']}" stroke="{p['border']}" stroke-width="2"/>
<path d="M0 42H900" stroke="{p['border']}"/><path d="M14 1H886Q899 1 899 14V42H1V14Q1 1 14 1Z" fill="{p['panel']}"/>
<circle cx="25" cy="21" r="6" fill="#ff5f56"/><circle cx="47" cy="21" r="6" fill="#ffbd2e"/><circle cx="69" cy="21" r="6" fill="#27c93f"/>
<text x="450" y="26" text-anchor="middle" class="mono" font-size="12" fill="{p['muted']}">deeksha@cloud: ~/portfolio</text>
<text x="32" y="91" class="mono" font-size="16" font-weight="700" fill="{p['accent']}">$ whoami</text>
<text x="32" y="132" class="sans" font-size="30" font-weight="700" fill="{p['text']}">Deeksha Nayak</text>
<text x="32" y="165" class="mono" font-size="18" fill="{p['blue']}">AWS Cloud &amp; DevOps</text>
<text x="32" y="205" class="mono" font-size="14" fill="{p['muted']}">$ cat focus.txt</text>
<text x="32" y="230" class="mono" font-size="15" fill="{p['green']}">Build. Automate. Scale. Secure.</text>
<text x="820" y="185" text-anchor="middle" class="mono" font-size="86" font-weight="700" fill="{p['accent']}" opacity=".10">&gt;_</text>""","Deeksha Nayak — AWS Cloud and DevOps")

def section(title,p):
    return wrap(p,900,58,f'<rect x="1" y="1" width="898" height="56" rx="10" fill="{p["panel"]}" stroke="{p["border"]}"/><rect x="18" y="14" width="4" height="30" rx="2" fill="{p["accent"]}"/><text x="36" y="36" class="mono" font-size="18" font-weight="700" fill="{p["text"]}">{escape(title)}</text><path d="M320 29H875" stroke="{p["border"]}" stroke-width="1.5"/>',title+" section")

def panel(title, lines, p):
    ys = [84,116,148,180,212,244]
    texts = "".join(f'<text x="34" y="{ys[i]}" class="sans" font-size="16" fill="{p["text"]}">{escape(line)}</text>' for i,line in enumerate(lines))
    body = f'<rect x="1" y="1" width="898" height="268" rx="12" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="2"/><rect x="1" y="1" width="898" height="52" rx="12" fill="{p["panel"]}"/><text x="28" y="34" class="mono" font-size="17" font-weight="700" fill="{p["accent"]}">{escape(title)}</text>{texts}'
    return wrap(p,900,270,body,title)

def badge(label, symbol, p):
    w = max(150,len(label)*8+70)
    body = f'<rect x="1" y="1" width="{w-2}" height="44" rx="9" fill="{p["panel"]}" stroke="{p["border"]}"/><circle cx="24" cy="23" r="14" fill="{p["accent"]}" opacity=".16"/><text x="24" y="28" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="{p["accent"]}">{escape(symbol)}</text><text x="47" y="28" class="sans" font-size="14" font-weight="600" fill="{p["text"]}">{escape(label)}</text>'
    return wrap(p,w,46,body,label+" badge")

def project(title, tech, lines, p, second=False):
    line1,line2 = map(escape,lines)
    name=escape(title)
    node1,node2=("Jenkins","Docker / K8s") if second else ("EC2 / ALB","Database")
    body=f'<rect x="1" y="1" width="898" height="192" rx="12" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="2"/><rect x="1" y="1" width="9" height="192" rx="4" fill="{p["accent"]}"/><text x="30" y="43" class="sans" font-size="23" font-weight="700" fill="{p["text"]}">{name}</text><text x="30" y="72" class="mono" font-size="12.5" fill="{p["blue"]}">{escape(tech)}</text><text x="30" y="111" class="sans" font-size="15" fill="{p["text"]}">{line1}</text><text x="30" y="139" class="sans" font-size="15" fill="{p["text"]}">{line2}</text><rect x="700" y="35" width="165" height="118" rx="9" fill="{p["panel"]}" stroke="{p["border"]}"/><text x="782" y="64" text-anchor="middle" class="mono" font-size="12" fill="{p["accent"]}">{"CI/CD" if second else "AWS"}</text><rect x="722" y="80" width="120" height="20" rx="5" fill="{p["bg"]}" stroke="{p["border"]}"/><rect x="722" y="110" width="120" height="20" rx="5" fill="{p["bg"]}" stroke="{p["border"]}"/><path d="M782 100V110" stroke="{p["accent"]}" stroke-width="2"/><text x="782" y="94" text-anchor="middle" class="mono" font-size="9" fill="{p["text"]}">{node1}</text><text x="782" y="124" text-anchor="middle" class="mono" font-size="9" fill="{p["text"]}">{node2}</text>'
    return wrap(p,900,194,body,title)

def main():
    for theme,p in PALETTES.items():
        base=ROOT/"assets"/theme
        for folder in ("sections","badges","cards"):
            (base/folder).mkdir(parents=True,exist_ok=True)
        (base/"header.svg").write_text(header(p),encoding="utf-8")
        (base/"about.svg").write_text(panel("ABOUT ME",["AWS Certified Solutions Architect – Associate","2 years of IT Infrastructure experience at Elogixa Technology India","Microsoft Entra ID and Microsoft 365 administration","Building hands-on AWS Cloud and DevOps project experience"],p),encoding="utf-8")
        (base/"stack.svg").write_text(panel("TECHNICAL SKILLS",["AWS: EC2, VPC, S3, IAM, EBS, RDS, Route 53, ELB, Auto Scaling","Monitoring: CloudWatch, CloudTrail, CloudFront","DevOps: Linux, Git, GitHub, Docker, Jenkins, Kubernetes","Networking: Subnets, CIDR, Internet Gateway, NAT Gateway","Infrastructure: Microsoft Entra ID, Microsoft 365, ManageEngine"],p),encoding="utf-8")
        (base/"experience.svg").write_text(panel("PROFESSIONAL EXPERIENCE",["IT Infrastructure — Elogixa Technology India Pvt. Ltd.","November 2024 – Present | Karkala, Karnataka, India","Entra ID user lifecycle, permissions, groups, devices and MFA","Microsoft 365 licence allocation, reclamation and renewals","Data-centre deployment, structured cabling and server setup"],p),encoding="utf-8")
        (base/"credentials.svg").write_text(panel("CERTIFICATIONS & EDUCATION",["AWS Certified Solutions Architect – Associate | August 2026","AWS & DevOps Internship Program — MicroDegree | July 2026","Bachelor of Computer Applications (BCA) | 2021–2024","Sri Bhuvanendra College, Karkala | CGPA: 9.16/10"],p),encoding="utf-8")
        sections={"about":"About Me","stack":"Technical Skills","projects":"Projects","experience":"Experience","credentials":"Certifications & Education","stats":"GitHub Activity","connect":"Let's Connect"}
        for name,title in sections.items():
            (base/"sections"/f"{name}.svg").write_text(section(title,p),encoding="utf-8")
        for name,symbol in (("linkedin","in"),("email","@"),("github","<>")):
            (base/"badges"/f"{name}.svg").write_text(badge(name.title(),symbol,p),encoding="utf-8")
        (base/"cards"/"aws-three-tier.svg").write_text(project("AWS Three-Tier Web Application","AWS · EC2 · VPC · ALB · Auto Scaling · NGINX · MySQL",["Highly available three-tier architecture across multiple Availability Zones.","Configured networking, load balancing, compute scaling and database services."],p),encoding="utf-8")
        (base/"cards"/"cicd-pipeline.svg").write_text(project("Notes Application — CI/CD Pipeline","GitHub · Jenkins · Docker · Docker Hub · Kubernetes",["Automated application delivery with a GitHub and Jenkins pipeline.","Containerized the application and deployed it using Kubernetes."],p,True),encoding="utf-8")
    print("Generated dark and light profile assets.")

if __name__ == "__main__":
    main()
