# PIAL BARUA — Cinematic Research Portfolio (2026)

**এই প্যাকেজটি সম্পূর্ণ নতুন, মোবাইল-রেসপনসিভ, GitHub Pages-এ বিনামূল্যে প্রকাশযোগ্য static website।**

ওয়েবসাইটের display language **English** — MSc supervisor, admission committee ও আন্তর্জাতিক collaborator-দের জন্য। এই নির্দেশিকা বাংলায়।

## ভেতরে কী রয়েছে

- `index.html` — ওয়েবসাইটের মূল page, SEO, navigation, sections।
- `styles.css` — responsive visual design, art direction, animations, mobile layouts।
- `content.js` — **তোমার গবেষণা-সম্পর্কিত মূল তথ্য সম্পাদনার জায়গা**।
- `app.js` — case study, filter, search, GSAP animations, interactive 3D diagrams, live GitHub repositories।
- `data/github-repos.json` — শুরুতে যাচাই করা **অসম্পূর্ণ** public repo snapshot; live/scheduled sync-এ পূর্ণ তালিকা আসবে।
- `scripts/sync_github.py` — Python 3.15.2-compatible standard-library GitHub public repo sync।
- `scripts/audit_research.py` + `data/research-audit.json` — automatic source-matched research briefs, documented evidence links, checked result-file hashes; no invented novelty or accuracy.
- `.github/workflows/deploy.yml` — push / daily schedule / manual trigger থেকে automatic GitHub Pages publish।
- `lab-examples/` — Python, C++17, C# (.NET 8+) দিয়ে **আলাদা** synthetic sample programs।
- `.vscode/tasks.json` — VS Code → Terminal → Run Task → Python local server চালানো (Windows `py` launcher)। এগুলো আসল গবেষণার প্রমাণিত novel algorithm নয়।
- `assets/` — favicon, SVG social concept graphic এবং তোমার দেওয়া CV-এর ছবির ছোট cropped portrait (কম রেজোলিউশন; চাইলে high-quality original দিয়ে replace করতে পারবে)।

**Important:** Browser-এ HTML/CSS/JavaScript চলে। Python, C++ ও C# browser/ GitHub Pages server-এ executable backend হিসেবে চলবে না। Python এখানে GitHub Actions metadata sync এবং local demo-তে ব্যবহৃত; C++/C# আলাদা compiled console examples। Three.js ও GSAP ScrollTrigger CDN থেকে load হয়; ইন্টারনেট বন্ধ থাকলে একটি CSS-ভিত্তিক 3D fallback, native scrolling এবং বাকি content কাজ করার কথা।

## ১. VS Code-এ চালানো (Windows + Python 3.15.2)

1. ZIP extract করো। `pial-barua-cinematic-portfolio` ফোল্ডার VS Code → **File → Open Folder** দিয়ে খোলো।
2. VS Code → **Terminal → New Terminal**।
3. Python installed আছে কি না যাচাই করো:

```powershell
py -3.15 --version
```

আশানুরূপ `Python 3.15.2` আসবে যদি ওই নির্দিষ্ট version ইনস্টল করে থাকো। শুধু version 3.15 দেখালেই 3.15.2 নিশ্চিত নয়। যদি `py` launcher কাজ না করে, `python --version` দেখো।

4. Project folder root থেকে local server চালাও:

```powershell
py -3.15 -m http.server 8000
```

5. Chrome/Firefox-এ **http://localhost:8000/** খুলে দেখো। Stop করতে `Ctrl+C`। কোনো `pip install`, Node.js/npm বা build tool দরকার নেই।

6. `index.html`, `styles.css`, `content.js`, `app.js` edit করলে browser reload করো। VS Code **Live Server** extension দিয়েও চালানো যাবে, কিন্তু বাধ্যতামূলক নয়।

## ২. গবেষণা-সংশ্লিষ্ট তথ্য সম্পাদনা

`content.js`-এ `window.PB_CONTENT` থেকে পরের content বদলাবে। এখন ছয়টি প্রধান documented project রয়েছে:

1. **PACE-GPU:** CV-তে 2,000 synthetic requests, 11 policies ও 18 figures উল্লেখ আছে; v0.5.0 repository একটি auditable simulator, measured carbon savings নয়।
2. **GeoFIS-FL:** এক-মেশিনের simulated federated-learning retrospective analysis; real-time invasion forecasting নয়। Resume-reported: 467 GBIF audit records, 14 outer cases, 488 paired comparisons। Repository-তে coarse range-status proxy এবং সীমাবদ্ধতা বর্ণিত।
3. **Brain MRI + XAI:** বর্তমানে public repository-তে duplicate/similarity audit। 13 selected images, 78 pairwise comparisons; **ResNet18 training not started**, verified clinical model নয়। Future proposal আলাদা করা হয়েছে।
4. **Carbon-Aware DES:** Python synthetic single/multi-region discrete-event scheduling simulation, FIFO / EDF / carbon-aware strategies; বাস্তব carbon saving দেখানো হয়নি।
5. **Pedagogical Triad:** 147 World Bank secondary-education records (1973–2024); teacher survey, dashboard prototype; teacher-level validation ভবিষ্যতের বিষয়।
6. **ML Benchmarking:** reproducible, leakage-aware comparison; resume-reported Logistic Regression CV ROC AUC 0.9957±0.0053 ও held-out ROC AUC 0.9954; repository নির্দেশ দেয় local metrics generation প্রয়োজন। **ফলাফল independent verified নয়।**

প্রতিটির six-part case study: **Goal, Methodology, Novelty / Contribution Status, Evidence, Limitations, Future Work**। এখানে novelty-র অংশে যাচাইহীন বিশ্বে-প্রথম claim নেই।

CV-এর PDF বর্তমানে প্যাকেজে নেই; তোমার আসল CV হলে `assets/PIAL_BARUA_CV.pdf` হিসেবে যোগ করে `content.js`-এ `identity.cv` সেট করতে পারো। ভুয়া placeholder CV দেওয়া হয়নি। চাইলে পরে HTML-এ Download CV link যোগ করবে।

## ৩. GitHub Pages-এ একেবারে ফ্রি প্রকাশ

**GitHub account:** https://github.com/PialBarua1999

**Repo নামের পরামর্শ:** `pial-research-portfolio` (public)

১. GitHub → **New repository** → Repository name: `pial-research-portfolio` → **Public** → Create repository। 

২. **ZIP-এর বাইরের parent folder নয়** — ভিতরের সব ফাইল/ফোল্ডার (বিশেষ করে hidden `.github` folder সহ) repository **root**-এ তুলতে হবে। VS Code Terminal-এ Git ব্যবহার করলে:

```powershell
git init
git add .
git commit -m "Launch Pial Barua cinematic research portfolio"
git branch -M main
git remote add origin https://github.com/PialBarua1999/pial-research-portfolio.git
git push -u origin main
```

**দ্রষ্টব্য:** নতুন repo Github-এ আগে থেকে বানাতে হবে এবং Git ও GitHub-এর authentication সেট থাকতে হবে। `git remote add origin` আগেই সেট থাকলে আরেকবার দেবে না। `git status` দিয়ে অপ্রয়োজনীয় ফাইল publish হচ্ছে কি না যাচাই করবে।

৩. GitHub-এ ওই repository → **Settings → Pages** → **Build and deployment → Source: GitHub Actions** সিলেক্ট করো। `Deploy from a branch` নয়; প্যাকেজে custom deployment workflow আছে।

৪. **Actions** ট্যাব → প্রথম `Publish Portfolio + Refresh Public GitHub Projects` workflow run সফল হয়েছে কি না দেখো। প্রয়োজন হলে `Run workflow` চাপতে পারো। Scheduled workflows GitHub-এর কারণে বিলম্বিত বা inactivity-তে disable হতে পারে।

৫. সফল deployment হলে, উপরোক্ত repo নাম ব্যবহার করলে সাধারণ URL:

`https://PialBarua1999.github.io/pial-research-portfolio/`

এটি **সম্ভাব্য URL**, deployment সফল হওয়া পর্যন্ত live link নয়। Settings → Pages থেকে সঠিক URL যাচাই করবে।

৬. LinkedIn → **Featured** → Link → সাইটের public URL যুক্ত করো।

৭. LinkedIn share-এ যথাযথ social image চাইলে live URL যাচাই করার পর `index.html`-এর `<head>`-এ `og:image` absolute URL বসাতে পারো। SVG browser-এ চললেও কিছু social scraper PNG/JPEG বেশি ভালো সমর্থন করে।

## ৪. GitHub-এ নতুন প্রজেক্ট যোগ হলে কীভাবে auto-update হবে

**Two-layer architecture:**

- **Live public repository listing:** `app.js`-এ `/users/PialBarua1999/repos` GitHub public REST API browser থেকে request করা হয়। নতুন public repo থাকলে পরের page load-এ তালিকায় আসবে (API/rate-limit/CORS পাওয়ার শর্তে)।
- **Daily cached fallback:** `.github/workflows/deploy.yml` প্রতিদিন UTC **03:17**-এ `scripts/sync_github.py` চালিয়ে `data/github-repos.json` আপডেট করা copy deploy করবে। এটি Git commit করে না; শুধুমাত্র deployed snapshot refresh করে। API down হলে আগের snapshot রেখে দেয়।

**শর্ত:** Repo public হতে হবে, GitHub account `PialBarua1999`-এর ownership হতে হবে, এবং GitHub Pages + Actions চালু থাকতে হবে। Public repo-তে description এবং language ঠিক থাকলে কার্ডগুলো বেশি সুন্দর দেখাবে। অস্থায়ীভাবে API blocked/rate-limited হলে পুরোনো snapshot থেকে তালিকা দেখা যাবে। GitHub public unauthenticated API-এর rate limit আছে।

**V3 স্বয়ংক্রিয় research brief:** `scripts/audit_research.py` GitHub Actions-এ প্রতিদিন public README section পড়ে **হুবহু উৎসাংশ** থেকে Goal, Methodology, Author-described Contribution, Limitations, Future Work ও repo-reported Results দেখায়। ঐচ্ছিক `portfolio.research.json` দিলে quote ও result file-এর SHA-256 মিলিয়ে source evidence আরও শক্ত করা যায়। প্রতিটি excerpt নির্দিষ্ট commit-এর URL-এ লিঙ্ক করা। **এটি independent scientific verification, novelty literature review, experiment re-run বা peer review নয়।** Evidence না থাকলে “Not documented” লেখা থাকে। Private repos ইচ্ছাকৃতভাবে বাদ দেওয়া হয়েছে।

## ৫. Python + C++ + C# optional sample

**Python 3.15.2** (dependencies নেই):

```powershell
py -3.15 lab-examples/policy_demo.py
```

**C++17** (`g++` installed থাকলে):

```powershell
g++ -std=c++17 -O2 lab-examples/policy_demo.cpp -o policy_demo.exe
.\policy_demo.exe
```

**C#** (.NET 8+ SDK ইনস্টল থাকলে):

```powershell
dotnet run --project lab-examples/PolicyDemo.csproj
```

এগুলো একই ছোট **synthetic scoring heuristic** ব্যাখ্যা করে; carbon-aware DES-এর experimental results নয়, এবং novel research algorithm দাবিও নয়। এই code samples ওয়েবসাইটের visuals-কে ভাষাগতভাবে সম্পৃক্ত করে; সাইট publish করতে C++ বা C# লাগবে না।

## ৬. বিষয়গত সৎ উপস্থাপনা

- নথিভুক্ত ও verified: User CV screenshots এবং publicly accessible GitHub project READMEs থেকে নেওয়া scope/metadata।
- CV-র experiment counts, metrics, awards independent replicating/verifying করা হয়নি; labelled করা হয়েছে।
- Educational survey field validation, prospective invasive warning, MRI trained model, actual grid-emissions reductions — completed claims নয়।
- 3D মডেলগুলি **schematic visual explanation**; কোনো বাস্তব GIS layer, medical scan, model inference বা climate intensity dataset নেই।
- Research future proposals গবেষণার সম্ভাব্য testable directions; systematic review ও experiments ছাড়া নিশ্চিত originality নয়।

## ৭. Test checklist

- `node --check app.js` ও `node --check content.js` — JS syntax
- `py -3.15 -m http.server 8000` — local web server
- Mobile 320/390px, tablet, desktop — responsive view manual পরীক্ষা
- Search, case-study dialogs, close buttons, GitHub filters, repository link, contact mailto
- Offline check: CDN বন্ধ থাকলে readable CSS diagram fallback
- Production deployment-এর পরে real-device performance / accessibility audit

**Known limitations:** Three.js/GSAP-enhanced effects need internet access to their CDN initially. Browser GitHub public API can be rate-limited. No visual screenshot run is claimed unless you verify it on your device. This is a research communication website, not a machine-learning inference API.

## ৮. Files/credits

- Three.js: https://threejs.org/
- GSAP and ScrollTrigger: https://gsap.com/
- GitHub Pages / Actions: https://docs.github.com/en/pages/
- Python official download: https://www.python.org/downloads/release/python-3152/

Visual design and website code are original for this portfolio; publicly documented tools and project scope are used without falsely declaring research publications.

## ৯. এই প্যাকেজে সম্পন্ন QA ও যা এখনো pending

- **সম্পন্ন (source-level):** JavaScript syntax checks (Node.js), HTML duplicate IDs ও anchor targets, CSS parser check, Python syntax compile, C++17 console example compile/run, JSON এবং GitHub Actions YAML parsing।
- **সম্পন্ন নয়:** Browser policy-এর কারণে এই পরিবেশে live Playwright/Chromium screenshot ও click tests বাধাপ্রাপ্ত হয়েছে। নিজের Windows VS Code/Chrome ও বাস্তব মোবাইলে প্রথম deployment-এর পরে visual test করো।
- **C# example:** `.NET SDK` এই environment-এ না থাকায় executable build test হয়নি; sampleটি `.NET 8+`-এর জন্য লেখা।
- **GitHub Action:** নতুন target repository তৈরি/যোগ না করায় cloud deployment বাস্তবে এখনও চালানো হয়নি।

## V2 — নতুন যা যোগ করা হয়েছে

- তোমার দেওয়া সর্বশেষ CV-এর **PACE-GPU** project আলাদা featured research case study করা হয়েছে।
- প্রকৃত CV অনুযায়ী **Assistant Teacher, ICT (Feb 2024–Jul 2026)**-এর দুই পর্যায়ের অভিজ্ঞতা, কাজ এবং শেখার উপর প্রভাব যুক্ত হয়েছে।
- CV থেকে portrait crop, ভাষা, skills, certifications এবং awards-এর academic context যোগ করা হয়েছে।
- 3D Atlas-এ **PACE-GPU** node/route diagram এবং ৫টি mode।
- প্রতিটি case study-তে objective, methodology, proposed novelty, evidence, limitations, future work পৃথক।
- **তথ্যগত সতর্কতা:** uploaded CV-এর পরীক্ষার সংখ্যা ও শিক্ষাগত বিবরণ independently verified নয়। PACE-GPU বা GeoFIS-FL-কে production deployment বা peer-reviewed scientific validation বলা হয়নি।

V3: নতুন পাবলিক রিপোজিটরি স্বয়ংক্রিয়ভাবে Gallery-তে আসে এবং README বা ঐচ্ছিক `portfolio.research.json`-এ প্রকাশিত উৎস-সমর্থিত তথ্য থেকে স্বয়ংক্রিয় Research Brief তৈরি হয়। স্পষ্ট evidence না থাকলে কিছু অনুমান করে লেখা হবে না। উপরে থাকা curated MSc research case study আলাদা।

## Test / quality control

কাজের folder-এ Terminal খুলে চালাও:

```powershell
py -3.15 -m unittest discover -s tests -v
```

এই tests basic HTML navigation, public project links ও evidence boundaries যাচাই করে। Deployment workflow-তেও এই checks আছে।

**Full automated visual/browser testing এই পরিবেশে করা যায়নি:** local file ও localhost-এ Chromium `ERR_BLOCKED_BY_ADMINISTRATOR` দিয়েছে। তাই responsive visual quality, WebGL availability ও বাস্তব ফোনে scroll performance তোমার VS Code local server থেকে Chrome/Firefox DevTools ব্যবহার করে যাচাই করা উচিত।

`PIAL_BARUA_Research_Atlas_V2_One_File.html` আলাদা preview হিসেবে দেওয়া আছে। এর সব page logic এক ফাইলে embedded, তাই এটিকে ডাবল-ক্লিক করেও দেখতে পারবে। Three.js/GSAP-এর CDN effect দেখতে internet connectivity প্রয়োজন। Offline অবস্থায় CSS-based static fallback থাকবে।

## V3 — নতুন প্রজেক্টের novelty, objective ও results সত্যতার সীমা মেনে অটোমেটিক আপডেট

- **নতুন public repo →** browser-এর live GitHub gallery-তে দেখা যায়।
- **পরের scheduled Action →** public README দেখে goal, method, contribution, limitations, future work, results **লেখা থাকলে সেটিই উদ্ধৃতাংশ হিসেবে** website-এর Evidence Desk-এ যোগ হয়। বাংলা/ইংরেজি যেকোনো heading ব্যবহার করা হলে automated parser-এর default English heading map-এ না পড়তে পারে; সেক্ষেত্রে manifest ব্যবহার করো।
- **স্বয়ংক্রিয় Source Check →** SHA-পিন করা public GitHub path এবং সুনির্দিষ্ট উদ্ধৃতি মিলিয়ে দেখায়। ঐচ্ছিক manifest দিয়ে result artifact-এর SHA-256-ও মিলতে পারে।
- **যা যাচাই করতে পারে না →** বিশ্বের অন্যান্য গবেষণা থেকে unique novelty, সত্যিকারের experiment replication, metric correctness, literature survey, ethical/clinical validity। ওই বিষয়গুলো কোনো evidence system ১-২টি GitHub ফাইল থেকে নিশ্চিত করতে পারে না। তাই UI-তে 'author-described' / 'not independently reproduced' দেখা যায়।

### নতুন রিপোজিটরিতে ঐচ্ছিক portfolio.research.json

Root-এ `portfolio.research.json` রাখলে heading guessing ছাড়াই exact public source excerpt দিয়ে brief update হবে। নমুনা (উদ্ধৃতাংশ অবশ্যই প্রকৃত ফাইলে সত্যিকার অর্থে মিলে থাকতে হবে):

```json
{
  "schema_version": 1,
  "fields": {
    "goal": {"source": "README.md", "quote": "Exact sentence copied from your README stating the research objective."},
    "methodology": {"source": "README.md", "quote": "Exact sentence copied from your README describing the experimental methodology."},
    "contribution": {"source": "README.md", "quote": "Exact sentence copied from your README explaining the proposed research contribution."},
    "limitations": {"source": "README.md", "quote": "Exact sentence copied from your README stating current limitations and risks."},
    "future_work": {"source": "README.md", "quote": "Exact sentence copied from your README describing plans for a later experiment."}
  },
  "results": []
}
```

Results দিতে চাইলে `results`-এ `source`, `quote`, `sha256` দিতে হবে। Quote সেই plain UTF-8 file-এ হুবহু থাকতে হবে, SHA-256 পুরো file-এর actual bytes-এর সঙ্গে মিলতে হবে। এটা artifact matching, scientific result verification নয়। Automated snapshot update সাধারণত একদিনের মধ্যে schedule অনুযায়ী হবে, তবে GitHub Actions run delay/disable হলে অপেক্ষা বা manual run প্রয়োজন।

**Security:** Untrusted public repo content HTML-escaped হয়; fixed owner, safe paths, size limits এবং maximum requests ব্যবহার হয়। কোনো private repo, secret বা medical record প্রকাশ করা হয় না। নতুন project-এর overclaim থাকলেও website সেটিকে repository self-report হিসেবে label করে।

### লোকাল টেস্ট

```powershell
py -3.15 -m unittest discover -s tests -v
```

প্রথম নতুন audit তৈরি করতে GitHub Actions চালাও: `python scripts/sync_github.py` তারপর `python scripts/audit_research.py`। এই দুই command-এ public GitHub API access প্রয়োজন। তোমার মেশিনে network access না থাকলে আগের snapshot থাকবে।
