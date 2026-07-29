// Multilingual dictionary object to manage labels dynamically if needed
const dictionary = {
  af: {
    statusOnline: "Stelsel Aanlyn",
    requiresAction: "Vereis Aksie",
    btnApprove: "Keur Goed & Skeduleer",
    btnReject: "Verwerp",
    btnEdit: "Wysig"
  },
  en: {
    statusOnline: "System Online",
    requiresAction: "Action Required",
    btnApprove: "Approve & Schedule",
    btnReject: "Reject",
    btnEdit: "Edit"
  }
};

let currentLanguage = 'af';

// Theme toggler
function toggleTheme() {
  const body = document.body;
  const themeToggleIcon = document.querySelector('#theme-toggle i');

  if (body.classList.contains('light-theme')) {
    body.classList.replace('light-theme', 'dark-theme');
    themeToggleIcon.className = 'fas fa-sun';
  } else {
    body.classList.replace('dark-theme', 'light-theme');
    themeToggleIcon.className = 'fas fa-moon';
  }
}

// Language handler
function setLanguage(lang) {
  currentLanguage = lang;

  // Toggle buttons active status
  document.getElementById('lang-af').classList.toggle('active', lang === 'af');
  document.getElementById('lang-en').classList.toggle('active', lang === 'en');

  // Translate nodes with dynamic values
  document.querySelectorAll('.lang-node').forEach(node => {
    const translation = node.getAttribute(`data-${lang}`);
    if (translation) {
      // Keep any internal HTML if present or simple text
      node.innerHTML = translation;
    }
  });

  // Re-populate sections that have dynamic translations
  populateAgentSelector();
  populateDatabaseSchemaSelector();
  populatePromptLibrary();
}

// Navigation / Tab Switcher
function switchTab(tabId) {
  // Update nav link active state
  document.querySelectorAll('.sidebar-nav .nav-item').forEach(item => {
    const isTarget = item.getAttribute('href') === `#${tabId}`;
    item.classList.toggle('active', isTarget);
  });

  // Show active tab, hide others
  document.querySelectorAll('.tab-pane').forEach(pane => {
    pane.classList.toggle('active', pane.id === `tab-${tabId}`);
  });

  // Ensure dynamic contents render correctly
  if (tabId === 'agents') {
    populateAgentSelector();
  } else if (tabId === 'database') {
    populateDatabaseSchemaSelector();
  } else if (tabId === 'prompts') {
    populatePromptLibrary();
  }
}

// Countdown timer setup (National Senior Certificate or exams count down)
function startCountdown() {
  const countdownEl = document.getElementById('countdown');
  // Target date is set to 32 days in the future for simulation
  const targetDate = new Date().getTime() + (32 * 24 * 60 * 60 * 1000) + (14 * 60 * 60 * 1000);

  function updateTimer() {
    const now = new Date().getTime();
    const distance = targetDate - now;

    const days = Math.floor(distance / (1000 * 60 * 60 * 24));
    const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((distance % (1000 * 60)) / 1000);

    countdownEl.innerHTML = `${days}d : ${hours}h : ${minutes}m : ${seconds}s`;
  }

  updateTimer();
  setInterval(updateTimer, 1000);
}

// 14 Specialized AI Agent Definitions
const aiAgents = [
  {
    id: "ceo",
    nameAF: "CEO Agent",
    nameEN: "CEO Agent",
    icon: "fa-user-tie",
    roleAF: "Beplan bemarkings-strategie en veldtogte, ontleed prestasie.",
    roleEN: "Plans marketing strategy, campaigns, reviews performance.",
    tasksAF: [
      "Definieer kwartaallikse bemarkingsvlakke en doelwitte",
      "Evalueer analitiese KPI's en skakel eienaar-goedkeurings in",
      "Stel begrotingsreëls op vir betaalde advertensies"
    ],
    tasksEN: [
      "Defines quarterly marketing levels and objectives",
      "Evaluates analytical KPIs and manages owner approvals",
      "Sets budgeting parameters for paid advertising"
    ],
    simulatedOutputAF: `🚀 [CEO Agent Strategie Memo]
Doelwit: Graad 12 Eksamenvoorbereiding Veldtog (Sertifikaat-fokus)
Primêre kanale: Facebook Ads, WhatsApp e-poslyste, en Instagram Reels.
Maatstawwe van sukses: Verhoging van digitale studiekaart downloads met 25%.
Volgende stappe: Content Manager moet 'n 30-dae kalender skep wat gefokus is op Wiskunde en Natuurwetenskappe.`,
    simulatedOutputEN: `🚀 [CEO Agent Strategy Memo]
Objective: Grade 12 Exam Prep Campaign (Certificate focus)
Primary channels: Facebook Ads, WhatsApp broadcast lists, and Instagram Reels.
Target KPI: Increase digital study card downloads by 25%.
Next Action: Content Manager to create a 30-day calendar focusing on Mathematics and Physical Sciences.`
  },
  {
    id: "content-manager",
    nameAF: "Inhoudsbestuurder",
    nameEN: "Content Manager",
    icon: "fa-calendar-alt",
    roleAF: "Skep inhoudskalenders en skeduleer veldtogte vir skoolseisoene.",
    roleEN: "Creates content calendars and schedules seasonal campaigns.",
    tasksAF: [
      "Stel weeklikse sosiale media roosters op",
      "Hou dop dat skoolvakansies en nasionale kalenders belyn is",
      "Delegeer skryfwerk aan die Copywriter Agent"
    ],
    tasksEN: [
      "Sets weekly social media schedules",
      "Ensures alignment with school holidays and national calendars",
      "Delegates writing tasks to the Copywriter Agent"
    ],
    simulatedOutputAF: `🗓️ [Inhoudskalender Oorsig - Kwartaal 3 Hersiening]
- Maandag: Graad 11 Wiskunde Wenke (FB/IG)
- Woensdag: Skoolvakansie Planners (IG Story)
- Vrydag: Gratis Laerskool Werkkaarte (Email/Blog)`,
    simulatedOutputEN: `🗓️ [Content Calendar Overview - Term 3 Revision]
- Monday: Grade 11 Math Tips (FB/IG)
- Wednesday: School Holiday Planners (IG Story)
- Friday: Free Primary School Worksheets (Email/Blog)`
  },
  {
    id: "copywriter",
    nameAF: "Kopieskrywer",
    nameEN: "Copywriter Agent",
    icon: "fa-pen-nib",
    roleAF: "Skryf boeiende sosiale media plasings, e-posse en blog-artikels.",
    roleEN: "Writes engaging social media posts, emails, and blog posts.",
    tasksAF: [
      "Skep belynde Afrikaanse en Engelse weergawes vir elke platform",
      "Formuleer dwingende oproepe tot aksie (CTA's)",
      "Skep nuusbriewe vir onderwysers en ouers"
    ],
    tasksEN: [
      "Creates aligned Afrikaans and English versions for each channel",
      "Formulates compelling calls to action (CTAs)",
      "Drafts newsletters for teachers and parents"
    ],
    simulatedOutputAF: `✍️ [Gegenereerde Facebook-kopie]
"Moeg vir eksamenstres? 📚 Ons nuwe Graad 12 Studiegidse breek moeilike konsepte op in maklike, verstaanbare stappe. Kry joune vandag en maak seker jou kind is gereed vir die eindeksamen! Skakel in bio."`,
    simulatedOutputEN: `✍️ [Generated Facebook Copy]
"Tired of exam stress? 📚 Our new Grade 12 Study Guides break down complex concepts into simple, understandable steps. Get yours today and ensure your child is ready for the final exams! Link in bio."`
  },
  {
    id: "graphic-designer",
    nameAF: "Grafiese Ontwerper",
    nameEN: "Graphic Designer",
    icon: "fa-palette",
    roleAF: "Genereer hoë-kwaliteit beeld-prompts vir Midjourney en ChatGPT.",
    roleEN: "Generates high-quality image prompts for Midjourney and DALL-E.",
    tasksAF: [
      "Ontwikkel Midjourney en Stable Diffusion prompts",
      "Skep strukturele Canva sjabloon-idees",
      "Verseker dat visuele ontwerpe minimalisties is (Swart & Wit-fokus)"
    ],
    tasksEN: [
      "Develops Midjourney and Stable Diffusion prompts",
      "Designs structural Canva template briefs",
      "Ensures visual layouts adhere to minimalist black-and-white identity"
    ],
    simulatedOutputAF: `🎨 [Midjourney Prompt]
"/imagine prompt: minimalist educational poster layout for Die Projekkamer, South African classroom theme, bold black and white typography, clean line-art representation of school supplies, chalkboard texture accents, ultra high-definition, studio lighting --ar 4:5"`,
    simulatedOutputEN: `🎨 [Midjourney Prompt]
"/imagine prompt: minimalist educational poster layout for Die Projekkamer, South African classroom theme, bold black and white typography, clean line-art representation of school supplies, chalkboard texture accents, ultra high-definition, studio lighting --ar 4:5"`
  },
  {
    id: "video-agent",
    nameAF: "Video Agent",
    nameEN: "Video Agent",
    icon: "fa-video",
    roleAF: "Ontwerp Reels, TikTok-skrifte en YouTube Shorts met skoot-lyste.",
    roleEN: "Designs Reels, TikTok scripts, and YouTube Shorts with shot-lists.",
    tasksAF: [
      "Skep kort-vorm video draaiboeke (Afrikaans / Engels)",
      "Ontwerp agter-die-skerms skootlyste vir klaskamer-hulpbronne",
      "Voeg outomatiese onderskrifte en klankaanbevelings by"
    ],
    tasksEN: [
      "Drafts short-form video scripts (Afrikaans / English)",
      "Creates behind-the-scenes shot lists for classroom resource demos",
      "Recommends trending audio tracks and caption timings"
    ],
    simulatedOutputAF: `🎬 [TikTok / Reel Script - 15 Sekondes]
[Skoot 1: Hand wat 'n minimalistiese flitskaart vashou]
Oudio (Oorvertelling): "Die maklikste manier om vir geskiedenis te leer..."
[Skoot 2: Tik op die skakel op die foon]
Oudio: "Laai dit nou af by Die Projekkamer."`,
    simulatedOutputEN: `🎬 [TikTok / Reel Script - 15 Seconds]
[Shot 1: Hand holding a minimalist study flashcard]
Audio (Voice-over): "The easiest way to study history..."
[Shot 2: Hand tapping download link on phone]
Audio: "Download it now from Die Projekkamer."`
  },
  {
    id: "seo-specialist",
    nameAF: "SEO Spesialis",
    nameEN: "SEO Specialist",
    icon: "fa-search-plus",
    roleAF: "Sleutelwoord-navorsing en blog strategieë vir skoolhulpbronne.",
    roleEN: "Keyword research and blog strategies for school resources.",
    tasksAF: [
      "Evalueer nasionale kurrikulum soekvolume (KABV/CAPS)",
      "Skryf meta-beskrywings en beplan interne skakels",
      "Moniteer Google Search Console vir organiese verkeer"
    ],
    tasksEN: [
      "Evaluates national curriculum search volume (CAPS focus)",
      "Writes meta descriptions and plans internal linking strategies",
      "Monitors Google Search Console for organic traffic gains"
    ],
    simulatedOutputAF: `🔍 [SEO Analise & Sleutelwoorde]
Teiken-sleutelwoord: "Wiskunde vraestelle graad 12 met memorandums"
Soekvolume (Suid-Afrika): 14,200 p.m.
Aanbevole Blog-titel: "Laai Graad 12 Wiskunde Vraestelle & Memo's af (CAPS)"`,
    simulatedOutputEN: `🔍 [SEO Keyword Analysis]
Target Keyword: "Mathematics past papers grade 12 with memos"
Search Volume (South Africa): 14,200 p.m.
Recommended Blog Title: "Download Grade 12 Math Past Papers & Memos (CAPS)"`
  },
  {
    id: "social-media-manager",
    nameAF: "Sosiale Media Bestuurder",
    nameEN: "Social Media Manager",
    icon: "fa-hashtag",
    roleAF: "Skeduleer sosiale media plasings en monitor algemene neigings.",
    roleEN: "Schedules social media posts and monitors general trends.",
    tasksAF: [
      "Publiseer outomaties na Meta Business Suite",
      "Pas plasings aan om by Instagram, Facebook en LinkedIn aan te pas",
      "Evalueer daaglikse sosiale interaksie"
    ],
    tasksEN: [
      "Publishes automatically via Meta Business Suite API",
      "Customizes post styles for Instagram, Facebook, and LinkedIn",
      "Evaluates daily social interaction rates"
    ],
    simulatedOutputAF: `📱 [Plasing Skeduleringsgids]
Status: Gereed vir Facebook & Instagram API-stoot.
Belyning: 100% korrekte skrifte en minimalistiese kleure gebruik.
Hashtags: #dieprojekkamer #studiehulpmiddels #skoolondersteuning`,
    simulatedOutputEN: `📱 [Post Scheduling Guide]
Status: Ready for Facebook & Instagram API push.
Alignment: 100% correct fonts and minimalist palette applied.
Hashtags: #dieprojekkamer #studiehulpmiddels #skoolondersteuning`
  },
  {
    id: "community-manager",
    nameAF: "Gemeenskapsbestuurder",
    nameEN: "Community Manager",
    icon: "fa-comments",
    roleAF: "Beantwoord Facebook-kommentaar, boodskappe en WhatsApp navrae.",
    roleEN: "Responds to Facebook comments, inbox messages, and WhatsApp enquiries.",
    tasksAF: [
      "Beantwoord algemene vrae oor aflaaie binne 2 minute",
      "Eskaleer ingewikkelde navrae na die eienaar",
      "Stuur skakels na spesifieke graad-hulpbronne"
    ],
    tasksEN: [
      "Answers common download queries within 2 minutes",
      "Escalates complex queries to the owner",
      "Provides links to specific grade resources"
    ],
    simulatedOutputAF: `💬 [Kliëntediens Antwoord (Outomaties)]
"Hallo Gertruida! 👋 Die Graad 4 Geografie notas is beskikbaar as 'n PDF-aflaai op ons webtuiste. Jy kan dit hier vind: dieprojekkamer.co.za/graad4-geografie. Laat weet as ons met enigiets anders kan help!"`,
    simulatedOutputEN: `💬 [Customer Support Response (Automated)]
"Hi Gertruida! 👋 The Grade 4 Geography notes are available as a PDF download on our website. You can find them here: dieprojekkamer.co.za/graad-4-geografie. Let us know if you need any other assistance!"`
  },
  {
    id: "facebook-ads",
    nameAF: "Facebook Ads Spesialis",
    nameEN: "Facebook Ads Specialist",
    icon: "fa-ad",
    roleAF: "Skep en optimeer Meta veldtogte, teiken-gehore, en A/B toetse.",
    roleEN: "Creates and optimizes Meta campaigns, audiences, and A/B tests.",
    tasksAF: [
      "Teiken Suid-Afrikaanse ouers van kinders in grade 1-12",
      "Toets verskillende minimalistiese advertensie-ontwerpe",
      "Spoor omskakelings (aflaaie en verkope) op"
    ],
    tasksEN: [
      "Targets South African parents of children in grades 1-12",
      "A/B tests minimalist ad visual variations",
      "Tracks pixel conversions (downloads and store sales)"
    ],
    simulatedOutputAF: `🎯 [Meta Ad Campaign Set]
Veldtognaam: [DPK-Laerskool_Herfs_Hersiening]
Teikenmark: Ouers (Ouderdom 28-55) in Suid-Afrika.
Daaglikse Begroting: R150.00
Boodskap-fokus: Skakel stres uit tydens hersiening.`,
    simulatedOutputEN: `🎯 [Meta Ad Campaign Set]
Campaign Name: [DPK-Primary_School_Autumn_Revision]
Target Audience: Parents (Age 28-55) in South Africa.
Daily Budget: R150.00
Core Message: Eliminate homework stress.`
  },
  {
    id: "email-marketing",
    nameAF: "E-pos Bemarker",
    nameEN: "Email Specialist",
    icon: "fa-envelope-open-text",
    roleAF: "Skep e-pos reekse, welkoms-boodskappe en eksamen herinneringe.",
    roleEN: "Creates email sequences, welcome messages, and exam reminders.",
    tasksAF: [
      "Skryf weeklikse nuusbriewe met gratis hulpbronne",
      "Stel outomatiese e-posse op vir verlate mandjies",
      "Stuur kwartaallikse eksamen-countdown herinneringe"
    ],
    tasksEN: [
      "Drafts weekly newsletter containing free resources",
      "Sets up abandoned cart automation sequences",
      "Sends quarterly exam-countdown notifications"
    ],
    simulatedOutputAF: `✉️ [Welkoms E-pos Nuusbrief]
Onderwerp: Jou kind se sukses begin hier! 🌟
"Welkom by Die Projekkamer-familie. As 'n spesiale geskenk is hier 'n gratis graad-spesifieke studiebeplanner..."`,
    simulatedOutputEN: `✉️ [Welcome Email Newsletter]
Subject: Your child's success starts here! 🌟
"Welcome to Die Projekkamer family. As a special gift, here is a free grade-specific study planner..."`
  },
  {
    id: "analytics",
    nameAF: "Analise Agent",
    nameEN: "Analytics Agent",
    icon: "fa-chart-bar",
    roleAF: "Moniteer webverkeer, verkope en inhoudsprestasie.",
    roleEN: "Monitors website traffic, sales, and content performance.",
    tasksAF: [
      "Ontleed top-verkopende studiegidse op die winkel",
      "Identifiseer watter sosiale media plasings die meeste verkeer bring",
      "Stel weeklikse prestatieverslae saam vir die eienaar"
    ],
    tasksEN: [
      "Analyzes top-selling study guides on the online shop",
      "Identifies which social media posts generate the highest CTR",
      "Compiles weekly performance reports for the owner"
    ],
    simulatedOutputAF: `📊 [Analise Verslag - Week 32]
- Totale Organiese Verkeer: +12.4% (Danksy nuwe CAPS blog)
- Top Produk: Graad 11 Wiskunde Flitskaarte
- Omskakelingskoers: 3.12%`,
    simulatedOutputEN: `📊 [Analytics Report - Week 32]
- Total Organic Traffic: +12.4% (Driven by CAPS blog posts)
- Top Product: Grade 11 Mathematics Flashcards
- Conversion Rate: 3.12%`
  },
  {
    id: "competitor-research",
    nameAF: "Mededinger Navorser",
    nameEN: "Competitor Research",
    icon: "fa-user-secret",
    roleAF: "Volg mededingers en stel verslae saam oor hul promosies.",
    roleEN: "Tracks competitors and generates reports on their promotions.",
    tasksAF: [
      "Ontleed ander Suid-Afrikaanse opvoedkundige webwerwe",
      "Identifiseer gapings in studiemateriaal-aanbiedinge",
      "Spoor mededingers se sosiale media veldtogte op"
    ],
    tasksEN: [
      "Monitors other South African educational support sites",
      "Identifies gaps in their revision package catalogues",
      "Tracks competitor pricing models and special offers"
    ],
    simulatedOutputAF: `🕵️‍♂️ [Mededinger Oorsig]
- Waarneming: Mededingers bied nie flitskaarte in Afrikaans vir Wetenskap aan nie.
- Aanbeveling: Die Projekkamer moet hierdie week fokus op die vrystelling van Graad 10-12 Wetenskap flitskaarte.`,
    simulatedOutputEN: `🕵️‍♂️ [Competitor Observation]
- Gaps Identified: Competitors lack high-quality science study cards in Afrikaans.
- Opportunity: Recommend launching Grade 10-12 Science flashcards immediately.`
  },
  {
    id: "trend-research",
    nameAF: "Tendens Navorser",
    nameEN: "Trend Research Agent",
    icon: "fa-fire",
    roleAF: "Vind opvoedkundige neigings, skoolvakansies en eksamenskedules.",
    roleEN: "Finds educational trends, school holidays, and exam schedules.",
    tasksAF: [
      "Volg skoolvakansie-kalenders (DBE skoolkwartale)",
      "Spoor sosiale media neigings en opvoedkundige memes op",
      "Identifiseer nasionale eksamenroosters vir CAPS"
    ],
    tasksEN: [
      "Tracks South African Department of Basic Education school terms",
      "Finds educational hashtags and viral visual styles",
      "Identifies exam schedule shifts for timely marketing alignment"
    ],
    simulatedOutputAF: `🔥 [Tendens Alert - Nasionale Senior Sertifikaat]
Eksamen Countdown begin nou gewild raak op sosiale media.
Aanbeveling: Aktiveer die 'Eksamen Countdown' beheerpaneel en stuur daaglikse hersienings-motivering na e-poslyste.`,
    simulatedOutputEN: `🔥 [Trend Alert - National Senior Certificate]
Exam countdown keywords are picking up traffic on search engines.
Recommended Action: Display 'Exam Countdown' prominent on social channels and trigger automated study tips.`
  },
  {
    id: "brand-guardian",
    nameAF: "Handelsmerkbeskermer",
    nameEN: "Brand Guardian Agent",
    icon: "fa-shield-halved",
    roleAF: "Verseker dat alle inhoud belyn is met ons streng riglyne.",
    roleEN: "Ensures all content adheres to our brand visual & tone guidelines.",
    tasksAF: [
      "Kontroleer logo-plasings en skrif-voldoening",
      "Gaan linguistiese kwaliteit van Afrikaans en Engels na",
      "Verseker dat slegs die minimalistiese kleurpalette gebruik word"
    ],
    tasksEN: [
      "Validates logo usage and typography guidelines",
      "Ensures linguistic tone is professional, premium, and friendly",
      "Checks that visuals remain strictly black-and-white with occasional accents"
    ],
    simulatedOutputAF: `🛡️ [Handelsmerk-Beoordelingsverslag]
Status: GOEDGEKEUR
- Kleure: 100% Swart, wit, met chalkboard-groen as aksent.
- Skrifte: Inter en Playfair Display belyn.
- Taalkwaliteit: Korrekte Afrikaans en Engels geverifieer.`,
    simulatedOutputEN: `🛡️ [Brand Review Report]
Status: APPROVED
- Palette: 100% compliant black & white, chalkboard green accent.
- Typography: Inter and Playfair Display correct.
- Voice/Tone: Grade-specific friendly but professional.`
  }
];

let selectedAgentId = "ceo";

function populateAgentSelector() {
  const container = document.getElementById('agent-selector-list');
  if (!container) return;

  container.innerHTML = "";

  aiAgents.forEach(agent => {
    const isSelected = agent.id === selectedAgentId;
    const name = currentLanguage === 'af' ? agent.nameAF : agent.nameEN;

    const btn = document.createElement('button');
    btn.className = `agent-btn ${isSelected ? 'active' : ''}`;
    btn.onclick = () => selectAgent(agent.id);
    btn.innerHTML = `<i class="fas ${agent.icon}"></i> <span>${name}</span>`;

    container.appendChild(btn);
  });

  renderAgentDetail();
}

function selectAgent(agentId) {
  selectedAgentId = agentId;
  populateAgentSelector();
}

function renderAgentDetail() {
  const detailContainer = document.getElementById('agent-detail-view');
  if (!detailContainer) return;

  const agent = aiAgents.find(a => a.id === selectedAgentId);
  if (!agent) return;

  const name = currentLanguage === 'af' ? agent.nameAF : agent.nameEN;
  const role = currentLanguage === 'af' ? agent.roleAF : agent.roleEN;
  const tasks = currentLanguage === 'af' ? agent.tasksAF : agent.tasksEN;
  const simulatedOutput = currentLanguage === 'af' ? agent.simulatedOutputAF : agent.simulatedOutputEN;

  const tasksHTML = tasks.map(t => `<li>${t}</li>`).join('');

  const titleTasks = currentLanguage === 'af' ? "Sleuteltake" : "Key Responsibilities";
  const titleSandbox = currentLanguage === 'af' ? "Agent Simulasie Workspace" : "Agent Simulation Workspace";
  const btnRun = currentLanguage === 'af' ? "Inisieer Agent Taak" : "Run Agent Task";
  const outputPlaceholder = currentLanguage === 'af' ? "Kliek hierbo om die agent te laat loop..." : "Click above to trigger the agent's work...";

  detailContainer.innerHTML = `
    <div class="agent-detail-header">
      <div>
        <h3 class="agent-name"><i class="fas ${agent.icon} text-accent"></i> ${name}</h3>
        <p class="agent-role-title">${role}</p>
      </div>
      <span class="status-badge connected">
        <span class="status-dot"></span>
        <span class="lang-node" data-af="Koppeling aktief" data-en="Agent Ready">Ready</span>
      </span>
    </div>

    <div class="agent-architecture-grid">
      <div class="architecture-block">
        <h5>${titleTasks}</h5>
        <ul>
          ${tasksHTML}
        </ul>
      </div>
      <div class="architecture-block">
        <h5>System Specifications</h5>
        <ul>
          <li>LLM Engine: Claude 3.5 Sonnet / GPT-4o</li>
          <li>System Role: Die Projekkamer Expert Assistant</li>
          <li>Integrations: Airtable, n8n, Slack, WhatsApp</li>
        </ul>
      </div>
    </div>

    <div class="sandbox-section">
      <div class="sandbox-header">
        <h4 class="sandbox-title">${titleSandbox}</h4>
        <button class="btn btn-primary btn-sm" onclick="runAgentSimulation('${agent.id}')">
          <i class="fas fa-play"></i> ${btnRun}
        </button>
      </div>
      <div class="sandbox-output-block" id="sandbox-output">
        <div class="output-loader" id="sandbox-placeholder">
          <span>${outputPlaceholder}</span>
        </div>
      </div>
    </div>
  `;
}

function runAgentSimulation(agentId) {
  const outputBlock = document.getElementById('sandbox-output');
  if (!outputBlock) return;

  const agent = aiAgents.find(a => a.id === agentId);
  const text = currentLanguage === 'af' ? agent.simulatedOutputAF : agent.simulatedOutputEN;
  const loadingText = currentLanguage === 'af' ? "Agent voer tans die taak uit..." : "Agent running task...";

  outputBlock.innerHTML = `
    <div class="output-loader">
      <i class="fas fa-spinner"></i>
      <span>${loadingText}</span>
    </div>
  `;

  setTimeout(() => {
    outputBlock.innerHTML = `
      <pre class="simulated-text" style="white-space: pre-wrap; font-family: monospace;">${text}</pre>
    `;
  }, 1000);
}

// Database Schema Visualizer Definitions
const databaseSchemas = [
  {
    id: "products",
    nameAF: "Produkte",
    nameEN: "Products",
    sql: `CREATE TABLE products (
    product_id VARCHAR(50) PRIMARY KEY,
    title_af VARCHAR(255) NOT NULL,
    title_en VARCHAR(255),
    grade VARCHAR(20) NOT NULL, -- e.g. "Grade 11", "Graad 4"
    subject VARCHAR(100) NOT NULL, -- e.g. "Mathematics", "Wiskunde"
    resource_type VARCHAR(50), -- e.g. "Study Guide", "Flashcards", "Exam Papers"
    price DECIMAL(10, 2) DEFAULT 0.00,
    download_url_pdf VARCHAR(512),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);`
  },
  {
    id: "customers",
    nameAF: "Kliënte",
    nameEN: "Customers",
    sql: `CREATE TABLE customers (
    customer_id VARCHAR(50) PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone_number VARCHAR(20),
    preferred_language CHAR(2) DEFAULT 'af', -- 'af' or 'en'
    role VARCHAR(20) DEFAULT 'Parent', -- 'Parent', 'Teacher', 'Learner', 'School'
    school_name VARCHAR(150),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);`
  },
  {
    id: "content_campaigns",
    nameAF: "Veldtogte & Inhoud",
    nameEN: "Campaigns & Content",
    sql: `CREATE TABLE content_campaigns (
    campaign_id VARCHAR(50) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    status VARCHAR(20) DEFAULT 'Draft', -- 'Draft', 'Pending Approval', 'Scheduled', 'Published'
    scheduled_date TIMESTAMP,
    platforms VARCHAR(100), -- e.g. 'Facebook, Instagram, WhatsApp'
    copytext_af TEXT,
    copytext_en TEXT,
    midjourney_prompt TEXT,
    approved_by_owner BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);`
  },
  {
    id: "analytics_reports",
    nameAF: "Analise & Prestasie",
    nameEN: "Analytics & Performance",
    sql: `CREATE TABLE analytics_reports (
    report_id SERIAL PRIMARY KEY,
    campaign_id VARCHAR(50) REFERENCES content_campaigns(campaign_id),
    reach INTEGER DEFAULT 0,
    clicks INTEGER DEFAULT 0,
    conversions INTEGER DEFAULT 0,
    revenue_generated DECIMAL(10, 2) DEFAULT 0.00,
    sentiment_score DECIMAL(3, 2), -- scale -1.0 to 1.0
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);`
  }
];

let selectedSchemaId = "products";

function populateDatabaseSchemaSelector() {
  const container = document.getElementById('schema-tabs-container');
  if (!container) return;

  container.innerHTML = "";

  databaseSchemas.forEach(schema => {
    const isSelected = schema.id === selectedSchemaId;
    const name = currentLanguage === 'af' ? schema.nameAF : schema.nameEN;

    const btn = document.createElement('button');
    btn.className = `schema-tab-btn ${isSelected ? 'active' : ''}`;
    btn.onclick = () => selectSchema(schema.id);
    btn.innerText = name;

    container.appendChild(btn);
  });

  renderSchemaCode();
}

function selectSchema(schemaId) {
  selectedSchemaId = schemaId;
  populateDatabaseSchemaSelector();
}

function renderSchemaCode() {
  const codeBlock = document.getElementById('schema-code-block');
  const titleEl = document.getElementById('schema-current-title');
  if (!codeBlock) return;

  const schema = databaseSchemas.find(s => s.id === selectedSchemaId);
  if (!schema) return;

  const name = currentLanguage === 'af' ? schema.nameAF : schema.nameEN;
  titleEl.innerText = `${name} (SQL Schema)`;
  codeBlock.textContent = schema.sql;
}

function copySchema() {
  const codeBlock = document.getElementById('schema-code-block');
  if (!codeBlock) return;

  navigator.clipboard.writeText(codeBlock.textContent)
    .then(() => {
      alert(currentLanguage === 'af' ? "Skema na knipbord gekopieer!" : "Schema copied to clipboard!");
    })
    .catch(err => {
      console.error('Failed to copy text: ', err);
    });
}

// Prompt Library Data
const promptsData = [
  {
    titleAF: "CEO Agent: Kwartaallikse Strategie Generator",
    titleEN: "CEO Agent: Quarterly Strategy Generator",
    agent: "CEO Agent",
    prompt: `You are the CEO Agent of Die Projekkamer, a South African educational company providing bilingual (Afrikaans first, English second) notes, examination papers, planners, and templates for school learners, teachers, and parents.
Your goal is to formulate a high-level marketing campaign strategy for the upcoming South African School Quarter.

Analyze the parameters below and output a comprehensive campaign outline:
- Target Quarter: [Quarter]
- Focus Grades: [Primary / High School Grades]
- Target Audience: [Parents / Teachers / Learners / Schools]
- Core Promotional Offer: [Products / Discounts / New Downloads]

Ensure the output contains:
1. Primary Marketing Objective & Key Results (OKRs)
2. Strategic Timeline tied to Department of Basic Education (DBE) school terms and exams.
3. Content distribution matrix (Facebook, Instagram, WhatsApp, Email, WordPress blog).
4. Direct instructions for the Content Manager to produce a daily calendar.`
  },
  {
    titleAF: "Kopieskrywer: Graad-Spesifieke Eksamenhulp Promosie",
    titleEN: "Copywriter: Grade-Specific Exam Prep Promotion",
    agent: "Copywriter Agent",
    prompt: `You are an expert bilingual South African Copywriter for Die Projekkamer.
Write a conversion-focused social media post for Facebook & Instagram.
The tone must be professional, friendly, premium, and trustworthy.

Post Subject: [Subject, e.g., Grade 11 Mathematics Exam Pack]
Languages: Produce BOTH an Afrikaans version (Primary) and an English version (Secondary).

Include in the post:
- Bullet points highlighting the benefits (e.g., CAPS syllabus, past papers, memos, print or digital).
- An interactive countdown reminder reference.
- Strong, local CTA pointing to dieprojekkamer.co.za
- Relevant hashtags (#dieprojekkamer, #onderwys, #skool, #wiskunde etc.).`
  },
  {
    titleAF: "Brand Guardian: Riglyn & Kwaliteit Beoordeling",
    titleEN: "Brand Guardian: Guideline & QA Assessment",
    agent: "Brand Guardian Agent",
    prompt: `You are the Brand Guardian Agent of Die Projekkamer. Your sole job is to review marketing assets (text and visual layout plans) for quality control and alignment with the visual identity.

Guidelines to enforce:
- Visual identity is minimalist, premium black-and-white.
- Only seasonal accents are allowed (chalkboard green or warm ochre yellow).
- Language must be professionally written in South African Afrikaans (main) or South African English. No spelling or grammatical mistakes.
- Fonts used in graphics must be bold sans-serif or clean elegant serif.
- CTA must be clear and direct.

Analyze the following draft and provide a detailed PASS/FAIL report with specific correction notes:
[Draft Content]`
  }
];

function populatePromptLibrary() {
  const container = document.querySelector('.prompt-grid');
  if (!container) return;

  container.innerHTML = "";

  promptsData.forEach((item, index) => {
    const title = currentLanguage === 'af' ? item.titleAF : item.titleEN;
    const btnCopyText = currentLanguage === 'af' ? "Kopieer Prompt" : "Copy Prompt";

    const card = document.createElement('div');
    card.className = 'prompt-card';
    card.innerHTML = `
      <div class="prompt-card-header">
        <span class="prompt-agent-title">${title}</span>
        <span class="badge badge-accent">${item.agent}</span>
      </div>
      <div class="prompt-card-body">
        <pre><code id="prompt-code-${index}">${item.prompt}</code></pre>
        <div style="display: flex; justify-content: flex-end; margin-top: 1rem;">
          <button class="btn btn-secondary btn-sm" onclick="copyPromptText(${index})">
            <i class="far fa-copy"></i> ${btnCopyText}
          </button>
        </div>
      </div>
    `;

    container.appendChild(card);
  });
}

function copyPromptText(index) {
  const codeEl = document.getElementById(`prompt-code-${index}`);
  if (!codeEl) return;

  navigator.clipboard.writeText(codeEl.textContent)
    .then(() => {
      alert(currentLanguage === 'af' ? "Prompt suksesvol gekopieer!" : "Prompt successfully copied!");
    })
    .catch(err => {
      console.error('Failed to copy: ', err);
    });
}

// Action handlers for Approval Queue
function editItem(itemId) {
  alert(currentLanguage === 'af' ? `Laai redigeerder vir Item ${itemId}...` : `Loading editor for Item ${itemId}...`);
}

function rejectItem(itemId) {
  const card = document.getElementById(`appr-item-${itemId}`);
  if (card) {
    card.style.opacity = '0.5';
    setTimeout(() => {
      card.remove();
      alert(currentLanguage === 'af' ? `Item ${itemId} is verwerp en na her-ontwerp gestuur.` : `Item ${itemId} rejected and sent back to production queue.`);
    }, 500);
  }
}

function approveItem(itemId) {
  const card = document.getElementById(`appr-item-${itemId}`);
  if (card) {
    card.style.borderColor = 'var(--success)';
    card.style.background = 'rgba(22, 163, 74, 0.05)';
    setTimeout(() => {
      card.remove();
      alert(currentLanguage === 'af' ? `Item ${itemId} is goedgekeur en geskeduleer via die API!` : `Item ${itemId} approved and scheduled successfully!`);
    }, 600);
  }
}

// Global initialization
window.addEventListener('DOMContentLoaded', () => {
  startCountdown();
  populateAgentSelector();
  populateDatabaseSchemaSelector();
  populatePromptLibrary();
});
