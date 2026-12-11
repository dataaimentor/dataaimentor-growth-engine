#!/usr/bin/env python3
import os, json, re, time, base64, sys
from pathlib import Path
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import HTTPError

OWNER=os.getenv("GITHUB_OWNER","dataaimentor")
GH=os.environ["GH_PORTFOLIO_TOKEN"]; AI=os.environ["OPENAI_API_KEY"]
MODEL=os.getenv("OPENAI_MODEL","gpt-6")
BASE="https://api.github.com"
OUT=Path("docs/portfolio/repositories")
SKIP={".git","node_modules","vendor","dist","build",".venv","__pycache__",".next"}
EXT={".py",".js",".jsx",".ts",".tsx",".java",".kt",".go",".rs",".rb",".php",".cs",".cpp",".c",".h",".sql",".sh",".ps1",".yml",".yaml",".json",".toml",".ini",".cfg",".md",".mdx",".txt",".html",".css",".scss",".xml",".gradle",".properties",".tf",".ipynb",".graphql",".proto"}
def get(url,token=GH):
 r=Request(url,headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"dataaimentor-docs"})
 for n in range(4):
  try:
   with urlopen(r,timeout=60) as x:return json.loads(x.read().decode())
  except HTTPError as e:
   if e.code in (403,429) and n<3:time.sleep(2**(n+1));continue
   raise
def pages(path):
 out=[]
 for p in range(1,11):
  a=get(BASE+path+("&" if "?" in path else "?")+f"per_page=100&page={p}")
  if not a:break
  out+=a
  if len(a)<100:break
 return out
def ai(prompt):
 body={"model":MODEL,"stream":False,"think":False,"messages":[{"role":"system","content":"Act as a senior software architect reverse-engineering a repository. Produce detailed, evidence-grounded Markdown. Explain code, not just README claims. Separate observed facts, inferences and unknowns. Never invent successful tests or working integrations. Do not reproduce secrets."},{"role":"user","content":prompt}],"options":{"temperature":0.2,"num_ctx":32768,"num_predict":8192}}
 req=Request(OLLAMA+"/api/chat",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
 with urlopen(req,timeout=1800) as x:
  result=json.loads(x.read().decode())
  if result.get("error"):raise RuntimeError("Local Ollama inference failed: "+result["error"])
  return result["message"]["content"]
def main():
 repos=[r for r in pages(f"/users/{OWNER}/repos?type=owner&sort=updated") if not r.get("fork") and not r.get("archived")]
 OUT.mkdir(parents=True,exist_ok=True)
 idx=["# Data AI Mentor — Account repository documentation","",f"Generated: {datetime.now(timezone.utc).isoformat()}","",f"Repositories discovered: {len(repos)}","","| Repository | Branch | Primary language | Last push | Detail |","|---|---|---|---|---|"]
 failures=[]
 for r in sorted(repos,key=lambda z:z["name"].lower()):
  full=r["full_name"]; name=r["name"]; branch=r["default_branch"]
  print("Auditing "+full,flush=True)
  try:
   meta=get(f"{BASE}/repos/{full}")
   tree=get(f"{BASE}/repos/{full}/git/trees/{branch}?recursive=1")
   entries=tree.get("tree",[]); texts=[]
   for f in entries:
    path=f["path"]; parts=path.split("/")
    if f["type"]!="blob" or any(x in SKIP for x in parts) or Path(path).name.lower() in {".env",".env.local","id_rsa","id_ed25519"}:continue
    if Path(path).suffix.lower() not in EXT and Path(path).name not in {"Dockerfile","Makefile","Procfile"}:continue
    if f.get("size",0)>180000:continue
    try:
     b=get(f"{BASE}/repos/{full}/git/blobs/{f['sha']}")
     raw=base64.b64decode(b.get("content","")).decode("utf-8",errors="replace")
     if "\x00" in raw:continue
     raw=re.sub(r"(?i)(api[_-]?key|secret|password|token|client_secret)\s*[:=]\s*['\"][^'\"]+['\"]",r"\1=[REDACTED]",raw)
     raw=re.sub(r"gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}","[REDACTED]",raw)
     texts.append("\n--- FILE "+path+" ("+str(f.get("size",0))+" bytes) ---\n"+raw)
    except Exception as e:texts.append("\n--- FILE "+path+" ---\n[FETCH ERROR "+type(e).__name__+"]")
   commits=pages(f"/repos/{full}/commits?sha={branch}")
   prs=pages(f"/repos/{full}/pulls?state=all")
   prdata=[]
   for p in prs[:100]:
    try:
     fs=get(f"{BASE}/repos/{full}/pulls/{p['number']}/files")
     cs=get(f"{BASE}/repos/{full}/pulls/{p['number']}/commits")
     prdata.append({"number":p["number"],"title":p["title"],"state":p["state"],"merged_at":p.get("merged_at"),"url":p["html_url"],"body":(p.get("body") or "")[:3000],"files":[{"path":f["filename"],"status":f["status"],"additions":f["additions"],"deletions":f["deletions"]} for f in fs],"commits":[{"sha":c["sha"],"message":c["commit"]["message"][:400]} for c in cs]})
    except Exception as e:prdata.append({"number":p["number"],"title":p["title"],"url":p["html_url"],"error":str(e)})
   history=[{"sha":c["sha"],"date":c["commit"]["author"]["date"],"author":c["commit"]["author"]["name"],"message":c["commit"]["message"][:500],"url":c["html_url"]} for c in commits[:100]]
   meta_data={"repo":full,"description":meta.get("description"),"url":meta["html_url"],"branch":branch,"created":meta["created_at"],"last_push":meta["pushed_at"],"language":meta.get("language"),"languages":get(f"{BASE}/repos/{full}/languages"),"topics":meta.get("topics"),"tree_truncated":tree.get("truncated",False),"all_tree_entries":[{"path":x["path"],"type":x["type"],"size":x.get("size",0)} for x in entries],"text_files_analyzed":len(texts),"commits":history,"pull_requests":prdata}
   source="\n".join(texts)
   if len(source)>80000:source=source[:80000]+"\n[INPUT TRUNCATED: local-model input budget reached; remaining eligible source files were inventoried but not sent to the model.]"
   prompt=("Write comprehensive repository reverse-engineering documentation. Cover purpose/capabilities; architecture and module-by-module responsibilities; end-to-end execution and data flows; a useful file-by-file map for all important source, config, workflow, tests, build and deployment files; configuration/environment variables and defaults; integrations; CI/CD and schedules; tests and validation; security and privacy risks; setup/build/run instructions; operational runbooks; defects, contradictions, empty/stub/dead files; dependencies; important PR and commit evolution; onboarding; and unknowns/evidence gaps. Use exact file paths as evidence. For binaries, document path and size only. Never guess. Explicitly report truncation.\n\nGITHUB METADATA, FULL FILE TREE, RECENT COMMITS AND PR HISTORY:\n"+json.dumps(meta_data,ensure_ascii=False)+"\n\nELIGIBLE TEXT FILE CONTENTS:\n"+source)
   doc=ai(prompt)
   (OUT/(name+".md")).write_text("<!-- Generated automatically by portfolio-documentation workflow. -->\n\n"+doc.strip()+"\n",encoding="utf-8")
   idx.append(f"| [{name}]({name}.md) | {branch} | {meta.get('language') or '—'} | {meta.get('pushed_at','')[:10]} | [Read](./{name}.md) |")
   print(f"  tree entries={len(entries)}, text files={len(texts)}, commits={len(history)}, PRs={len(prdata)}",flush=True)
  except Exception as e:
   failures.append(full+": "+repr(e));idx.append(f"| {name} | {branch} | {r.get('language') or '—'} | — | FAILED |");print("ERROR "+full+": "+repr(e),file=sys.stderr,flush=True)
 idx += ["","## Audit methodology and limits","","- Complete Git tree paths are inventoried, including binary assets. Eligible text files are analyzed; generated/vendor directories and large files are excluded from model input.","- Recent branch commits and PR metadata, changed-file lists and PR commits are collected (up to 100 each).","- Secret-like values are redacted before model analysis. Secret files are excluded. Binary assets are inventoried, not reverse-engineered.","- This audit cannot prove external credentials, third-party integrations, or production publishing succeeded.","- Failed scans are shown explicitly. Review the latest audit status for failures.",""]
 Path("docs/portfolio/INDEX.md").write_text("\n".join(idx),encoding="utf-8")
 status="# Latest portfolio audit\n\nGenerated: "+datetime.now(timezone.utc).isoformat()+f"\n\nRepositories discovered: {len(repos)}\n\nSuccessful: {len(repos)-len(failures)}\n\n"
 status+=("## Failures\n\n"+"\n".join("- "+x for x in failures) if failures else "All repositories scanned successfully.")+"\n"
 Path("docs/portfolio/LAST_AUDIT.md").write_text(status,encoding="utf-8")
 if failures:raise SystemExit(f"{len(failures)} repository scans failed.")
if __name__=="__main__":main()
