/* EDIT YOUR RESEARCH STORIES HERE. Each status and claim deliberately separates evidence from future work. */
window.PB_CONTENT = {
  identity: {
    name: 'PIAL BARUA', initials: 'PB', email: 'pial.barua.academic@gmail.com',
    github: 'https://github.com/PialBarua1999',
    linkedin: 'https://www.linkedin.com/in/pial-baruapb/',
    tagline: 'Researcher in the making. Engineer at heart.',
    intro: 'I design reproducible research systems across trustworthy AI, geospatial intelligence, education and sustainable computing — asking not only whether a model works, but when, why, and under what conditions.',
    degree: 'BSc in Computer Science & Engineering · Bandarban University',
    location: 'Bangladesh · Open to MSc research opportunities',
    cv: '' // Set to assets/PIAL_BARUA_CV.pdf after adding your actual PDF; omitted to avoid a broken link.
  },
  projects: [
    {
      id:'pace', no:'01', title:'PACE-GPU', subtitle:'Can AI inference be carbon-aware and deadline-aware?',
      group:'GREEN COMPUTING', status:'v0.5.0 · auditable synthetic research simulator', year:'Aug 2025 — ongoing', theme:'orange', model:'carbon',
      oneLine:'What is the cost of choosing cleaner compute when requests still have strict latency deadlines?',
      overview:'PACE-GPU is a reproducible Python research laboratory for comparing spatial, temporal, optimization-based and workload-aware GPU inference scheduling under synthetic request workloads. It is not yet a calibrated production GPU-serving system.',
      goal:'Evaluate how carbon-aware request scheduling changes estimated emissions, throughput, energy, GPU utilization, completion latency and service-level violations across policy choices.',
      method:'Simulate event-driven GPU request queues, deadline constraints, placement, geographic routing, temporal deferral, batching eligibility and synthetic power/carbon signals. Use seeded experiments, baselines, ablations, metrics and audit scripts to compare policies under shared conditions.',
      novelty:'Research hypothesis, not an established first: combine workload-adaptive spatial/temporal placement with calibrated uncertainty and SLA risk controls in a reproducible policy-comparison framework. Verify distinctness through a systematic literature review and matched external benchmarks.',
      findings:'The supplied CV reports 2,000 synthetic requests, 11 scheduling policies and 18 visualizations. The public v0.5.0 repository includes an auditable synthetic simulator and ingestion/measurement hooks, but not verified real-hardware carbon savings, calibrated p99 guarantees or a completed PRISMA review.',
      limits:'Results are simulation-dependent; GPU power, carbon-intensity, queueing behavior, SLA guarantees and literature-screening counts are not independently validated on hardware. A 20-row Azure trace excerpt is context, not the central experimental workload.',
      future:'Ingest timestamped public grid traces; gather matched same-model GPU power/latency measurements; calibrate prediction uncertainty; benchmark robust scheduling and fairness against fixed baselines on real serving traces.',
      evidence:[['2,000','Synthetic requests · CV'],['11','Policies in résumé prototype'],['18','Research figures · résumé']],
      steps:['Simulate requests','Compare policies','Model constraints','Audit metrics','Future hardware calibration'],
      repo:'https://github.com/PialBarua1999/PACE-GPU', tags:['GPU inference','Carbon-aware AI','Latency / SLA','Python','Scheduling'],
      source:'Uploaded CV + public PACE-GPU v0.5.0 README'
    },
    {
      id:'geofis', no:'02', title:'GeoFIS-FL', subtitle:'Federated intelligence for ecological data.',
      group:'FEDERATED AI', status:'Research prototype · v1.1', year:'2025 — ongoing', theme:'lime', model:'geo',
      oneLine:'Can regions learn from one another without centralising the observations they hold?',
      overview:'A reproducible, single-machine simulation of geography-aware federated learning on freshwater species occurrence records. Research centres on evaluation under geographic heterogeneity, not a deployed warning system.',
      goal:'Compare centralised and simulated federated methods when observational data varies across places, time and class prevalence.',
      method:'Audit occurrence-data provenance; construct IID/non-IID, spatial and chronological protocols; compare FedAvg, FedProx, a record-level spatial comparator and personalised local models; report calibration, classification metrics and conceptual communication payload.',
      novelty:'Research contribution explored: explicit geography-aware personalisation with ablations and leakage-aware spatial/temporal validation. Novelty relative to the wider literature is a hypothesis, not a proven first-in-field claim.',
      findings:'The supplied résumé reports audits of 467 GBIF occurrence records, 14 outer experimental cases, 300 metric rows and 488 paired comparisons for v1.1. These are process counts, not species forecast accuracy.',
      limits:'The repository explicitly describes retrospective classification using a coarse native-versus-introduced status proxy; it is not an independently validated invasion forecast or an institutionally private distributed deployment.',
      future:'Validate with independently labelled invasion outcomes and prospective data; examine regional distribution shifts, measured network cost, calibration and cross-institutional governance.',
      evidence:[['467','GBIF records audited · résumé'],['14','Outer cases · résumé'],['488','Paired comparisons · résumé']],
      steps:['Evidence audit','Regional partitions','FedAvg / FedProx','Geo personalisation','Spatial stress tests'],
      repo:'https://github.com/PialBarua1999/GeoFIS-FL', tags:['Federated learning','Geospatial ML','Calibration','Python'],
      source:'Résumé + public repository README'
    },
    {
      id:'mri', no:'03', title:'Brain MRI + XAI', subtitle:'Trust begins before model training.',
      group:'MEDICAL AI', status:'Data audit complete · modelling in progress', year:'2026 — in progress', theme:'violet', model:'mri',
      oneLine:'What if hidden duplicates make a medical model look better than it is?',
      overview:'An explainable brain-tumour classification research direction. The currently public repository documents a source-level MRI duplicate-and-similarity audit; a trained clinical model is not claimed.',
      goal:'Design a careful multiclass MRI research workflow that limits duplicate-related leakage and supports clinically meaningful error analysis.',
      method:'The public audit examined SHA-256 identity, decoded-pixel equality and similarity candidates. Proposed follow-up: verify labels and provenance, apply patient/source-separated splits where metadata permits, then compare baselines and explanations.',
      novelty:'Proposed research angle: connect image-level duplicate/provenance auditing to robustness, explanation fidelity and uncertainty checks. A contribution must be tested against established medical-imaging QA and XAI literature.',
      findings:'Public repository reports 13 selected images, 78 pairwise comparisons, 3 exact SHA-256 pairs, 9 exact decoded-pixel pairs and no cross-class exact SHA/pixel matches in 30 cross-class comparisons.',
      limits:'The repository states that ResNet18 training was not started and similarity signals do not establish patient identity or label error. No validated multiclass accuracy, clinical performance or patient diagnosis is available.',
      future:'Obtain a lawful, sufficiently sized dataset; complete source/patient-disjoint data partitioning; train controlled baselines; evaluate external shift, calibration, saliency stability and fairness.',
      evidence:[['13','Images in selected audit'],['78','Image comparisons'],['0','Cross-class exact SHA/pixel matches']],
      steps:['Source inventory','Duplicate detection','Split safeguards','Future modelling','Future XAI checks'],
      repo:'https://github.com/PialBarua1999/Brain_MRI_XAI_Research', tags:['Medical imaging','Dataset audit','Explainable AI','Research design'],
      source:'Public repository README + GitHub profile research direction'
    },
    {
      id:'carbon', no:'04', title:'Carbon-Aware DES', subtitle:'Energy-aware computation under deadlines.',
      group:'GREEN COMPUTING', status:'Working simulation framework · synthetic inputs', year:'2026 — ongoing', theme:'orange', model:'carbon',
      oneLine:'Could a scheduler consider grid carbon intensity without breaking latency promises?',
      overview:'An event-driven Python simulation for comparing FIFO, earliest-deadline-first and carbon-aware deferral/routing under synthetic grid conditions and SLA deadlines.',
      goal:'Characterise the trade-off between estimated carbon emissions, job completion time and deadline compliance across scheduling choices.',
      method:'Heap-based discrete-event simulation with arrivals, completions, dispatch checks and policy ticks; compare synthetic carbon curves, Poisson arrivals, regional capacity and transfer delay.',
      novelty:'Candidate follow-up: uncertainty-aware, multi-region and SLA-safe policy selection with fairness/regret baselines. This is a research direction, not a demonstrated novel algorithm or published reduction result.',
      findings:'The public repository contains single-region and multi-region simulation code plus policy definitions. No independently validated real-grid CO₂ reductions or production SLA improvements are claimed here.',
      limits:'Synthetic carbon-intensity signals and workloads are illustrative. Real deployment needs measured power, verified emissions factors, deadline heterogeneity and transfer overhead.',
      future:'Benchmark on public grid-intensity traces and realistic workloads; conduct ablations on predictive error, routing delay, regional capacity and service-level risk.',
      evidence:[['03','Policies compared'],['02','Simulation scopes'],['SLA','Explicit deadline constraints']],
      steps:['Synthetic arrivals','Carbon trajectories','Policy dispatch','Deadline evaluation','Ablation & validation'],
      repo:'https://github.com/PialBarua1999/carbon-aware-des', tags:['Discrete-event simulation','Green AI','Scheduling','Python'],
      source:'Public repository README'
    },
    {
      id:'education', no:'05', title:'Pedagogical Triad', subtitle:'Education data, equity and digital literacy.',
      group:'ICT4D / EDUCATION', status:'Research software prototype', year:'2025 — ongoing', theme:'blue', model:'education',
      oneLine:'How do philosophy, teacher digital literacy and educational equity connect?',
      overview:'An independent Python-based educational research workflow linking historical secondary-education indicators with a bilingual teacher-survey prototype and exploratory analysis.',
      goal:'Build an inspectable foundation for studying education trends alongside teacher-centred digital access and practice in Bangladesh.',
      method:'Validate 147 World Bank secondary-education records covering 1973–2024; inspect longitudinal trends; prototype a bilingual survey, exploratory diagnostics, dashboard and downloadable reports.',
      novelty:'Proposed interdisciplinary framing: connect macro-level education indicators and future teacher-level constructs within one auditable workflow. Cross-level association and causal claims remain unestablished.',
      findings:'The résumé reports 147 records, a bilingual survey prototype and a research dashboard; teacher-level empirical validation is listed as a future objective.',
      limits:'No completed teacher-sample validation, causal inference or field-tested claim of improving educational outcomes is established.',
      future:'Ethics review and consent; pilot instrument reliability and validity; stratified school recruitment; multi-level analysis with documented uncertainty.',
      evidence:[['147','World Bank records · résumé'],['1973','Start of coverage'],['2024','End of coverage']],
      steps:['Indicators','Data validation','Survey prototype','Exploratory analysis','Future field study'],
      repo:'https://github.com/PialBarua1999/pedagogical-triad-framework', tags:['ICT4D','Data analytics','Educational research','Python'],
      source:'Résumé + public repository README'
    },
    {
      id:'benchmark', no:'06', title:'ML Model Benchmarking', subtitle:'Make performance claims reproducible.',
      group:'ML EVALUATION', status:'Benchmark implementation · reported CV result', year:'2026', theme:'rose', model:'benchmark',
      oneLine:'How much of a good score survives a leakage-aware experiment?',
      overview:'An offline evaluation toolkit on the Wisconsin Diagnostic Breast Cancer dataset comparing four classification approaches with controlled pipelines and held-out testing.',
      goal:'Evaluate conventional models using shared splits, stratified cross-validation, appropriate metrics and an untouched test partition.',
      method:'Compare Dummy Classifier, Logistic Regression, Random Forest and Histogram Gradient Boosting. Keep StandardScaler inside cross-validation pipelines and report ROC AUC alongside balanced accuracy and macro F1.',
      novelty:'Contribution is a transparent, repeatable evaluation protocol rather than a new classifier. Further research could examine shifted cohorts, uncertainty and decision-theoretic risk.',
      findings:'The supplied résumé reports mean CV ROC AUC of 0.9957 ± 0.0053 and held-out ROC AUC of 0.9954 for Logistic Regression. The repository cautions that scores must be generated locally; do not treat these figures as independently replicated.',
      limits:'A public benchmark dataset does not imply clinical utility, external generalisation or diagnostic readiness.',
      future:'Re-run with versioned environments, publish traceable metrics, add external/test-shift evaluation, subgroup error analysis and calibration curves.',
      evidence:[['0.9954','Test ROC AUC · résumé-reported'],['04','Models'],['03','Test suites · résumé-reported']],
      steps:['Fixed splits','Pipeline CV','Model selection','Held-out test','Metric traceability'],
      repo:'https://github.com/PialBarua1999/ml-model-benchmarking', tags:['Reproducibility','Scikit-learn','Model evaluation','Python'],
      source:'Résumé + public repository README'
    }
  ],
  futureDirections:[
    {no:'A', title:'Explainable medical AI', detail:'Robustness to scanner and population shift; calibration, duplicate control and clinically interpretable explanations.', stage:'Graduate research direction'},
    {no:'B', title:'Sustainable AI systems', detail:'Scheduling methods that consider carbon intensity and SLA constraints under noisy forecasts, with measured rather than assumed savings.', stage:'Graduate research direction'},
    {no:'C', title:'Human-centred data systems', detail:'Methodologically careful investigations of digital literacy and technology access in underserved educational contexts.', stage:'Graduate research direction'}
  ],
  experience: [
    {dates:'JAN 2025 — JUL 2026', role:'Assistant Teacher, ICT', organisation:'Chemi Dolu Para High School', description:'Prepared structured ICT lessons and practical exercises, mentored learners with different levels of digital literacy, used continuous assessment, and supported accessible technology education.'},
    {dates:'FEB 2024 — JAN 2025', role:'Assistant Teacher, ICT', organisation:'Chemi Dolu Para High School', description:'Introduced everyday digital tools through step-by-step instruction, facilitated class activities, and developed student-facing explanations and learning materials.'}
  ],
  skills:['Python','Machine Learning','Federated Learning','Experimental Design','Data Validation','Geospatial Analytics','Statistics','HTML / CSS','C++','C#','Scientific Communication'],
  languages:['Bangla · Native','English · Proficient (CV)','Hindi · Intermediate (CV)'],
  credentials: {
    education:[['2018—2022','BSc · Computer Science & Engineering','Bandarban University · CGPA 3.51/4.00 (GitHub profile)'],['2025—2026','BEd (Professional) · Teaching Psychology','Chattogram Government Teachers’ Training College']],
    certificates:['Cyber Safety for Teachers · UNICEF','Recent Change in International Trade and Commercial Terms · BGMEA University of Fashion & Technology','Classroom Management · USAID','Digital Literacy for the General People · ICT Division','ICT4E District Ambassador Teacher · a2i','Principles of Networking · PING-BD','Basic Electronics · Department of Youth Development','Microsoft Office Specialist · BTEB','Graphics Design & Multimedia Programming · BTEB','Basic Teachers Training ICT · Ministry of Education'],
    awards:['Various cultural competition prizes (CV-reported)','Hult Prize on Campus Winner (profile-reported)','Best Presentation & Drill · University','Academic scholarship · CHT Development Authority','Academic scholarship · Bandarban Hill District Council','Debate participant · Bangladesh Television'],
    training:['CCNA & MikroTik basics','Computer Office Application · BTEB','Graphics Design & Multimedia Programming','Learning and Earning Development · Digital Marketing','Light Engineering','Recent changes in international trade and commercial terms']
  }
};
