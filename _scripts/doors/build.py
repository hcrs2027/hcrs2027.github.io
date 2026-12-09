"""Build the "Doors of Dublin" theme pages into themes/doors/.

Run: python3 _scripts/doors/build.py, then python3 _scripts/apply_theme.py
"""
import hashlib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from glyphs import hand_svg

# Pages are written to themes/doors/. Their asset paths are relative to the site root,
# because _scripts/apply_theme.py copies them to the root when "doors" is the active theme.
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'themes', 'doors'))
A = 'themes/doors/'


def ver(name):
    """Short content hash, appended to asset URLs so browsers fetch the new file after each change."""
    with open(os.path.join(OUT, name), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()[:8]
OR = 'https://openreview.net/group?id=ACM.org/TheWebConf/2027/Workshop/HCRS'
FORM = 'https://forms.gle/F37HzSX4QHWNZDPa6'
WWW = 'https://www2027.thewebconf.org/'
EXT = 'target="_blank" rel="noopener noreferrer"'
ARR = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
RIGHT = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

PAGES = [('index.html', 'Home'), ('cfp.html', 'CFP'), ('program.html', 'Program'), ('keynote.html', 'Keynote'),
         ('papers.html', 'Accepted Papers'), ('committee.html', 'Committee')]


COLORS = {'red': '#c9202b', 'yellow': '#f4b81a', 'blue': '#1b3f8f'}


def door_svg(color, cls='doorway', frame='#dfe3df'):
    """A small Georgian doorway: fanlight over a panelled door with a brass knob."""
    c = COLORS[color]
    return (f'<svg class="{cls}" viewBox="0 0 64 128" aria-hidden="true">'
            f'<path d="M4 40a28 28 0 0 1 56 0z" fill="#c9d4dc" stroke="{frame}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M32 40V14M32 40 14 22M32 40 50 22M32 40 7 32M32 40 57 32" stroke="#fff" stroke-width="1.6"/>'
            f'<rect x="2" y="40" width="60" height="5" fill="{frame}"/>'
            f'<rect x="6" y="45" width="52" height="77" fill="{c}" stroke="{frame}" stroke-width="4"/>'
            f'<rect x="13" y="52" width="38" height="34" fill="none" stroke="rgba(0,0,0,.28)" stroke-width="1.4"/>'
            f'<rect x="13" y="96" width="38" height="20" fill="none" stroke="rgba(0,0,0,.28)" stroke-width="1.4"/>'
            f'<circle cx="49" cy="91" r="2.6" fill="#d9a63a"/>'
            f'<rect x="0" y="122" width="64" height="6" fill="{frame}"/></svg>')


FANLIGHT = ('<svg class="fanlight" viewBox="0 0 400 210" aria-hidden="true"><path d="M8 204a192 192 0 0 1 384 0z"/>'
            '<path d="M200 204V22M200 204 64 68M200 204 336 68M200 204 22 130M200 204 378 130M140 204a60 60 0 0 1 120 0"/></svg>')



def head(title, desc, current, body_class=''):
    AC = ' aria-current="page"'
    nav = ''.join(f'<a href="{h}"{AC if h == current else ""}>{n}</a>' for h, n in PAGES)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="index, follow">
<meta name="description" content="{desc}">
<meta name="author" content="HCRS@WebConf 2027">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://hcrs2027.github.io/{'' if current == 'index.html' else current}">
<meta property="og:image" content="https://hcrs2027.github.io/img/hero-beckett-bridge-dusk-full.jpg">
<link rel="icon" href="favicon.ico" type="image/x-icon">
<link rel="preload" href="fonts/NotoSans-Bold.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="{A}doors.css?v={ver('doors.css')}">
<noscript><style>.menu{{display:none!important}}.nav{{display:flex!important;position:static;box-shadow:none;flex-wrap:wrap;flex-direction:row;gap:6px 18px;padding:0}}.nav>a,.nav summary{{border-bottom:0}}</style></noscript>
</head>
<body class="{body_class}" id="top">
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="index.html" aria-label="HCRS@WebConf 2027, home"><svg class="glyph" viewBox="0 0 30 16" aria-hidden="true"><path fill="#c9202b" d="M0 16V5a4 4 0 0 1 8 0v11z"/><path fill="#f4b81a" d="M11 16V6a4 4 0 0 1 8 0v10z"/><path fill="#1b3f8f" d="M22 16V5a4 4 0 0 1 8 0v11z"/></svg>HCRS<span>@WebConf 2027</span></a>
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8h18M3 16h18"/></svg></button>
  <nav class="nav" id="nav" aria-label="Main">{nav}
    <details class="prev"><summary>Previous <svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></summary>
      <div><a href="https://hcrec.github.io/" {EXT}><span>2nd HCRS@WWW 2026</span>{ARR}</a><a href="https://human-centeredrec.github.io/" {EXT}><span>1st HCRS@WWW 2025</span>{ARR}</a></div>
    </details>
    <a class="nav-cta" href="{OR}">Submit Paper {ARR}</a>
  </nav>
</header>
'''


FOOT = f'''<footer class="foot">
  <div class="wrap">
    <div class="grid">
      <div>
        <a class="brand" href="index.html">HCRS<span>@WebConf 2027</span></a>
        <p>A venue for discussing problems of human‑centered recommender systems.</p>
        <p class="credit">Website by <a href="https://ch3nweilun.github.io/">Weilun Chen</a>, <a href="https://ofey.me/">Fei Sun</a>, and <a href="https://claude.com/claude-code">Claude Code</a></p>
      </div>
      <div class="contact">
        <h2>Contact &amp; Venue</h2>
        <a class="mail" href="mailto:hc.recsys@gmail.com">hc.recsys@gmail.com</a>
        <p>Accepted workshop at <a href="{WWW}">The Web Conference 2027</a><br>May 10–14, 2027 · Dublin, Ireland</p>
      </div>
      <a class="totop" href="#top" aria-label="Back to top"><svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 13.5V2.5M3 7.5l5-5 5 5"/></svg></a>
    </div>
  </div>
</footer>
<script src="{A}doors.js?v={ver('doors.js')}" defer></script>
</body>
</html>
'''

PILLARS = [
    ('agency', 'Agency', 'Human control over goals and delegation',
     'Extending human capabilities while preserving meaningful control over preference representation, memory, tools, permissions, and consequential actions. Topics include:',
     ['Personal agents for discovery and decision support.',
      'Goal expression, revision, and mixed-initiative interaction.',
      'User control of memory, tools, data, and permissions.',
      'Consent, contestability, correction, and human override.',
      'Recommendations interpreted jointly by people and agents.',
      'Platform access, competition, and user choice.'],
     'Six topics', 'Personal agents · Goal revision · Control of memory &amp; tools · Consent &amp; override · Joint interpretation · Platform choice'),
    ('alignment', 'Alignment', 'Systems aligned with human intentions and values',
     'Keeping user-facing agents and self-evolving recommendation systems responsive to human intentions through feedback, verification, and accountable oversight. Topics include:',
     ['Preference elicitation under ambiguity, conflict, and drift.',
      'Human and agent feedback, rubrics, and reward models.',
      'Verified agent harnesses for recommender-system development and deployment.',
      'Provenance, revision, deletion, and contamination of user and agent memory.',
      'Safe tool use, reflection, coordination, and self-improvement in recommendation pipelines.',
      'Reward hacking, capability drift, and failed exploration in adaptive recommender systems.',
      'Reproducibility, privacy, fairness, and accountable audits of recommender systems.'],
     'Seven topics', 'Preference elicitation · Feedback &amp; rubrics · Verified harnesses · Memory provenance · Safe tool use · Reward hacking · Privacy, fairness &amp; audits'),
    ('long-term-value', 'Long-term Value', 'Benefits for people and ecosystems over time',
     'Moving beyond one-step relevance and short-term engagement to assess cumulative effects on users, creators, communities, and platforms. Topics include:',
     ['Long-horizon user modeling and preference formation.',
      'Satisfaction, learning, well-being, and autonomy.',
      'Continual adaptation and delayed feedback.',
      'Value for users, creators, and communities.',
      'Simulation-based and longitudinal evaluation.',
      'Process evaluation, attribution, and red teaming.',
      'Manipulation, dependency, filter bubbles, and harm.'],
     'Seven topics', 'Long-horizon modeling · Well-being &amp; autonomy · Delayed feedback · Value for creators · Longitudinal evaluation · Red teaming · Manipulation &amp; harm'),
]
SHORT = {'agency': 'Human control over goals &amp; delegation', 'alignment': 'Systems aligned with human intentions &amp; values',
         'long-term-value': 'Benefits for people &amp; ecosystems over time'}

FAN = ('<svg class="fan" viewBox="0 0 200 100" aria-hidden="true"><path class="glass" d="M5 100A95 95 0 0 1 195 100Z"/>'
       '<path class="bars" d="M100 100V9M100 100 33 33M100 100 167 33M100 100 14 64M100 100 186 64"/><path class="bars" d="M70 100a30 30 0 0 1 60 0"/></svg>')


def door(i, p, href):
    key, name = p[0], p[1]
    return f'''    <a class="door" href="{href}" aria-label="{name}: {p[2]}">
      {FAN}<span class="no" aria-hidden="true">{i}</span>
      <span class="transom"></span>
      <span class="frame"><span class="inside" aria-hidden="true"><b>{p[5]}</b><span class="kw">{''.join(f'<span>{k}</span>' for k in p[6].split(' · '))}</span></span>
        <span class="leaf"><span class="panel"><span class="name">{name}</span><span class="sub">{SHORT[key]}</span></span><span class="rail"><span class="knob"></span></span><span class="panel low"><span class="slot"></span></span></span></span>
      <span class="step"></span>
      <span class="cap" aria-hidden="true">{name}</span>
    </a>'''


RING = ('<svg class="ring" viewBox="0 0 300 120" preserveAspectRatio="none" aria-hidden="true"><path d="M150 8 C60 4 6 30 8 62 C10 98 80 114 160 112 C240 110 294 90 292 56 C290 22 220 2 120 12" '
        'pathLength="1" style="--d:{d}s;animation-duration:.7s" vector-effect="non-scaling-stroke"/></svg>')

SEAL = ('<button class="seal" type="button" aria-expanded="false" aria-controls="seal-note" aria-label="Why three doors?"><svg viewBox="0 0 160 160" aria-hidden="true"><circle class="disc" cx="80" cy="80" r="77"/>'
        '<circle class="rim" cx="80" cy="80" r="77" stroke-width="2.4"/><circle class="rim" cx="80" cy="80" r="49" stroke-width="1.1"/>'
        '<path id="sealpath" d="M80 21a59 59 0 1 1-.01 0" fill="none"/><g class="spin"><text class="around"><textPath href="#sealpath" textLength="364" lengthAdjust="spacing">THIRD EDITION · DUBLIN · WEBCONF 2027 ·</textPath></text></g>'
        '<text class="num" x="64" y="104" text-anchor="middle">3</text><text class="ord" x="81" y="80">rd</text></svg></button>'
        '<div class="seal-note" id="seal-note" role="note"><b>Why three doors?</b>'
        '<p>They are drawn after Dublin\u2019s Georgian doorways: brightly painted doors beneath fanlight windows, lining the city\u2019s eighteenth-century squares and terraces. The workshop meets in Dublin, so each door here opens onto one of its three themes.</p>'
        '<i>See you in Dublin.</i></div>')


def speaker(img, w, h, url, name, affil, status, bio, headtag='h3', extra=''):
    st = '<span class="status ok">Keynote · Confirmed</span>' if status == 'c' else '<span class="status tba">Keynote · Tentative</span>'
    return f'''<article class="speaker">
        <a class="pic" href="{url}" {EXT} tabindex="-1" aria-hidden="true"><img src="{A}img/{img}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></a>
        <div>
          {st}
          <{headtag}><a href="{url}" {EXT}>{name}</a></{headtag}>
          <p class="affil">{affil}</p>
          <p class="meta">30-min slot incl. Q&amp;A · Afternoon (IST, UTC+1)</p>
          <p class="bio">{bio}</p>{extra}
        </div>
      </article>'''


MDR = ('keynote-maarten-de-rijke.jpg', 514, 640, 'https://staff.fnwi.uva.nl/m.derijke/', 'Maarten de Rijke', 'University of Amsterdam', 't',
       'Distinguished University Professor of Artificial Intelligence and Information Retrieval at the University of Amsterdam; Fellow of the ACM and member of the Royal Netherlands Academy of Arts and Sciences.')
YH = ('keynote-yupeng-hou.jpg', 640, 640, 'https://yupenghou.com/', 'Yupeng Hou', 'Google DeepMind', 'c',
      'Research Scientist at Google DeepMind, focusing on generative recommendation and LLMs, with publications at ICML, KDD, and WWW.')

PEOPLE = [
    ('tjk.jpg', 'https://tangjiakai.github.io/', 'Jiakai Tang', 'Renmin University of China, China'),
    ('weixinchen.jpg', 'https://weixinchen.com/', 'Weixin Chen', 'Kuaishou, China'),
    ('yuanhaoliu.jpg', 'https://unitdan.github.io/', 'Yuanhao Liu', 'Institute of Computing Technology, CAS, China'),
    ('cq2.jpg', 'https://caoqi92.github.io/', 'Qi Cao', 'Institute of Computing Technology, CAS, China'),
    ('lsc.jpg', 'https://scholar.google.com/citations?user=kivnB4QAAAAJ&amp;hl=en', 'Shuchang Liu', 'Kuaishou, China'),
    ('tunlu.jpg', 'https://scholar.google.com/citations?user=VYEL_GQAAAAJ&amp;hl=en', 'Tun Lu', 'Fudan University, China'),
    ('renzhaochun.jpg', 'https://scholar.google.com/citations?user=fPcIPt0AAAAJ&amp;hl=en', 'Zhaochun Ren', 'Leiden University, Netherlands'),
    ('chenli.jpg', 'https://scholar.google.com/citations?user=1kIvpVQAAAAJ&amp;hl=en', 'Li Chen', 'Hong Kong Baptist University, Hong Kong, China'),
    ('ofey.jpg', 'https://ofey.me/', 'Fei Sun', 'University of Chinese Academy of Sciences, China'),
]


def people(tag='b'):
    return '\n'.join(f'''      <li class="person"><a href="{u}" {EXT}><img src="{A}img/{i}" alt="" width="76" height="76" loading="lazy" decoding="async"><span><b>{n}</b><span>{a}</span></span></a></li>''' for i, u, n, a in PEOPLE)


DESC = ('The 3rd Workshop on Human-Centered Recommender Systems (HCRS@WebConf 2027), an accepted in-person half-day afternoon workshop on May 10-11, 2027 '
        '(specific day TBA), at The Web Conference 2027 in Dublin, Ireland. Topics: agency, alignment, and long-term value.')

# ------------------------------------------------------------------ home
pillar_cards = '\n'.join(f'''      <article class="pillar" id="{p[0]}">
        <header><span class="no">{i}</span><h3>{p[1]}</h3><p>{p[2]}</p></header>
        <div class="body"><p class="lede">{p[3]}</p><ul class="topics">{''.join(f'<li>{t}</li>' for t in p[4])}</ul></div>
      </article>''' for i, p in enumerate(PILLARS, 1))

home = head('HCRS@WebConf 2027 - The 3rd Workshop on Human-Centered Recommender Systems', DESC, 'index.html', 'home') + f'''
<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <div class="copy">
    <div class="title">
      <h1 id="hero-title"><span class="vh">The 3rd Workshop on </span>{hand_svg()}<span class="vh">Human-Centered </span><span class="set">Recommender<br>Systems</span></h1>
      {SEAL}
    </div>
    <p class="tagline">Agents recommend.<br><em>People decide.</em></p>
    <div class="actions">
      <a class="btn" href="{OR}">Submit on OpenReview {ARR}</a>
      <a class="link" href="cfp.html">Call for Papers</a>
    </div>
    <dl class="facts">
      <div class="next"><dt>Papers due</dt><dd><b>January 4, 2027{RING.format(d=2.3)}</b><span><abbr title="Anywhere on Earth">AoE</abbr><i data-count></i></span></dd></div>
      <div><dt>Workshop</dt><dd>May 10 or 11, 2027<span>Day TBA · half-day, in person</span></dd></div>
      <div><dt>Venue</dt><dd>Dublin, Ireland<span><a href="{WWW}">The Web Conference 2027</a></span></dd></div>
    </dl>
  </div>
  <nav class="street" aria-label="Research themes">
{chr(10).join(door(i, p, 'cfp.html#t-' + p[0]) for i, p in enumerate(PILLARS, 1))}
  </nav>
</section>

<section class="band white" id="overview" aria-labelledby="about-title">
  <div class="wrap">
    <div class="head about-head"><div><h2 id="about-title">About the workshop</h2><ul class="disc" aria-label="Disciplines"><li>Recommender systems</li><li>Information retrieval</li><li>Human–computer interaction</li><li>Responsible AI</li><li>Social computing</li></ul></div>
    <p class="statement">Rather than centering on agent architectures and system capabilities, the workshop foregrounds the human stakes of agent-mediated recommendation: <em>whose goals are served, who retains oversight, and who bears the consequences.</em></p></div>
    <div class="two">
      <div>
        <h3>Overview</h3>
        <p>Recommender systems now shape what people know, choose, and experience. In the generative AI era, recommendation is becoming an ongoing relationship among people, agents, and platforms. User-facing agents can interpret goals, maintain memory, use tools, and act across multiple steps, while agentic workflows can revise, evaluate, and deploy recommendation models. These capabilities promise more adaptive support, but they may also shift control over how preferences are represented, decisions are executed, and systems evolve. Human-centered recommendation must therefore ask whose goals agents serve, how people can inspect and correct their behavior, and whether their effects remain beneficial over time. Organized around <strong>agency, alignment, and long-term value</strong>, the 3rd Workshop on Human-Centered Recommender Systems (HCRS@WebConf 2027) brings together recommender systems, information retrieval, human-computer interaction, responsible AI, and social computing to develop methods, evaluations, and safeguards that keep agent-mediated recommendation accountable to people.</p>
      </div>
      <div id="objectives">
        <h3>Workshop Objectives</h3>
        <p>This workshop encourages new theoretical frameworks, inter&shy;disciplinary approaches, and perspectives for human-centered recommender systems in the generative AI era. We advocate rigorous evaluation through user studies, simulation-based protocols, and off-policy metrics that move beyond engagement to capture satisfaction, trust, and long-term welfare. Participants will explore how large language models and autonomous agents can strengthen, rather than undermine, meaningful human control over recommendation.</p>
      </div>
    </div>
  </div>
</section>

<section class="band" id="important-dates" aria-labelledby="dates-title">
  <div class="wrap">
    <div class="head lone"><h2 id="dates-title">Important dates</h2></div>
    <dl class="timeline">
      <div class="now"><dt>Paper submission deadline</dt><dd><b>January 4, 2027{RING.format(d=0.2)}</b><span>Anywhere on Earth (UTC−12)</span></dd></div>
      <div><dt>Author notification</dt><dd>February 1, 2027<span>Double-blind review</span></dd></div>
      <div><dt>Camera-ready</dt><dd>February 16, 2027<span>Companion Proceedings</span></dd></div>
      <div><dt>Workshop day</dt><dd>May 10 or 11, 2027<span>Specific day TBA · Dublin</span></dd></div>
    </dl>
    <p class="tz">Timezone: Anywhere On Earth (UTC−12) for paper deadlines; session times will be announced in IST (Irish Standard Time, UTC+1).</p>
    <p class="more-links"><a class="link" href="cfp.html#guidelines">Submission guidelines {RIGHT}</a><a class="link" href="program.html">Afternoon program {RIGHT}</a></p>
  </div>
</section>

<section class="band white" id="keynotes" aria-labelledby="kn-title">
  <div class="wrap">
    <div class="head"><h2 id="kn-title">Invited speakers</h2><div><p>Two 30-minute talks (including Q&amp;A) from academia and industry.</p><p style="margin-top:14px"><a class="link" href="keynote.html">Keynote Page {RIGHT}</a></p></div></div>
    <div class="speakers">
      {speaker(*MDR)}
      {speaker(*YH)}
    </div>
  </div>
</section>

<section class="band" id="organizers" aria-labelledby="org-title">
  <div class="wrap">
    <div class="head"><h2 id="org-title">Organizing team</h2><div><p>Researchers across academia and industry organizing HCRS@WebConf 2027.</p><p style="margin-top:14px"><a class="link" href="committee.html">Committee Directory {RIGHT}</a></p></div></div>
    <ul class="people">
{people()}
    </ul>
  </div>
</section>

<section class="call" id="reviewers" aria-labelledby="rev-title">
  <div class="wrap">
    <div><h2 id="rev-title">Call for Reviewers</h2><p>Help shape HCRS@WebConf 2027 by contributing to the program review process.</p></div>
    <a class="btn" href="{FORM}" {EXT}>Volunteer to Review {ARR}</a>
  </div>
</section>
</main>
''' + FOOT


MINI = '<svg class="minidoors" viewBox="0 0 30 16" aria-hidden="true"><path fill="#c9202b" d="M0 16V5a4 4 0 0 1 8 0v11z"/><path fill="#f4b81a" d="M11 16V6a4 4 0 0 1 8 0v10z"/><path fill="#1b3f8f" d="M22 16V5a4 4 0 0 1 8 0v11z"/></svg>'


def page_head(h1_html, deck, ornament=''):
    return f'''<main id="main">
<section class="page-head">
  <div class="wrap">
    <div>{MINI}<h1>{h1_html}</h1><p class="deck">{deck}</p></div>{ornament}
  </div>
</section>
'''


def pmeta(*items):
    return '<dl class="pmeta">' + ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items) + '</dl>'

# ------------------------------------------------------------------ cfp
themes = '\n'.join(f'''      <section class="theme" aria-labelledby="t-{p[0]}">{door_svg(c)}<h3 id="t-{p[0]}">{p[1]}<span>{p[2]}</span></h3><p>{p[3]}</p><ul>{''.join(f'<li>{t}</li>' for t in p[4])}</ul></section>''' for p, c in zip(PILLARS, ('red', 'yellow', 'blue')))
cfp = head('Call for Papers - HCRS@WebConf 2027', 'Call for papers for HCRS@WebConf 2027: agency, alignment, and long-term value in human-centered recommendation. Submissions due January 4, 2027 (AoE).', 'cfp.html') + page_head(
    'Call for Papers',
    'Agency, alignment, and long-term value in human‑centered recommendation.') + f'''
<div class="wrap doc">
  <article class="prose">
    <p class="lead">The 3rd Workshop on Human-Centered Recommender Systems (HCRS@WebConf 2027) has been accepted as an in-person half-day afternoon workshop at <a href="{WWW}">The Web Conference 2027 (ACM Web 2027)</a>, to be held May 10–14, 2027 in Dublin, Ireland.</p>
    <p>The workshop provides an interdisciplinary forum for human-centered recommendation in the generative AI era, and welcomes original research papers that explore technical innovations, evaluation methodologies, and governance mechanisms for keeping agent-mediated recommendation accountable to people.</p>

    <h2 id="scope">Scope and Topics</h2>
    <p>The workshop provides an interdisciplinary forum for human-centered recommendation in the generative AI era. By fostering dialogue among recommender systems, HCI, information retrieval, AI safety, and social computing, it aims to connect technical advances with meaningful human outcomes. While the underlying agent architectures continue to evolve rapidly, our emphasis is on how they shape recommendation and affect users, creators, communities, and platforms.</p>
    <p>We welcome empirical, theoretical, and position papers, as well as demos, datasets, and user studies addressing the following themes in concrete recommendation settings:</p>
{themes}

    <h2 id="guidelines">Submission Guidelines</h2>
    <p>We invite submissions of <strong>4–8 pages</strong>, with unlimited pages allowed for references, covering the topics above. The program committee will use <strong>double-blind review</strong>. Authors must anonymize their submissions by removing author names, affiliations, acknowledgments, and any other information that reveals their identity. Evaluation criteria are adapted to each contribution type, including relevance to the workshop, originality, soundness, clarity, and potential value to the human-centered recommendation community. Accepted submissions will be presented either as oral talks or posters during the workshop. A <strong>Best Paper Award</strong> will be presented.</p>
    <h3>Publication Policy</h3>
    <p>Papers accepted by the workshop can be included in the <strong>Companion Proceedings of the Web Conference 2027</strong>, subject to meeting the camera-ready timeline. Workshop papers that have been previously published or are under review for another journal, conference or workshop should not be considered for publication but can be presented in a non-archival workshop.</p>
    <h3 id="format">Paper Format</h3>
    <p>All submissions must be in English and must adhere to the <a href="https://www.acm.org/publications/proceedings-template">ACM Web Conference 2027 template and format</a> (also <a href="https://www.overleaf.com/latex/templates/association-for-computing-machinery-acm-sig-proceedings-template/bmvfhcdnxfty">available in Overleaf</a>), with the following options:</p>
    <div class="code"><code>\\setcopyright{{none}}</code><button type="button" data-copy="\\setcopyright{{none}}">Copy</button></div>
    <ul class="dots">
      <li>For LaTeX submissions, add <code>anonymous</code> to the <code>acmart</code> document class options.</li>
      <li>CCS class and keywords sections are optional.</li>
      <li>Papers must be between 4 and 8 pages, with unlimited pages allowed for references.</li>
    </ul>
    <h3>Submission Portal</h3>
    <p>Please submit your paper through the official <a href="{OR}">HCRS@WebConf 2027 submission portal on OpenReview</a>.</p>

    <h2 id="dates">Important Dates</h2>
    <ul class="datelist">
      <li><b>January 4, 2027</b><span>Submission Deadline</span></li>
      <li><b>February 1, 2027</b><span>Paper Acceptance Notification</span></li>
      <li><b>February 16, 2027</b><span>Camera-Ready Submission</span></li>
      <li><b>May 10–11, 2027</b><span>HCRS Workshop, Dublin, Ireland — the workshop will be held as an in-person half-day afternoon session on one of these dates (specific day TBA).</span></li>
    </ul>
    <p>Timezone: Anywhere On Earth (UTC−12) for paper deadlines; session times will be announced in IST (Irish Standard Time, UTC+1).</p>
    <p>We look forward to your contributions and to fostering discussions on creating ethical, user-friendly, and socially responsible recommender systems in the generative AI era.</p>
  </article>
  <aside class="side" aria-labelledby="qs-title">
    <h2 id="qs-title">Submission Quick Sheet</h2>
    <dl>
      <div><dt>Submission</dt><dd>Jan 4, 2027 (AoE)</dd></div>
      <div><dt>Notification</dt><dd>Feb 1, 2027</dd></div>
      <div><dt>Camera-Ready</dt><dd>Feb 16, 2027</dd></div>
      <div><dt>Workshop</dt><dd>May 10 or 11, 2027</dd></div>
      <div><dt>Location</dt><dd>Dublin, Ireland</dd></div>
      <div><dt>Format</dt><dd>In-person · Afternoon</dd></div>
      <div><dt>Page Limit</dt><dd>4–8 pp. + refs</dd></div>
      <div><dt>Review Mode</dt><dd>Double-blind</dd></div>
      <div><dt>Proceedings</dt><dd>WWW ’27 Companion</dd></div>
    </dl>
    <a class="btn" href="{OR}">Submit on OpenReview {ARR}</a>
  </aside>
</div>
</main>
''' + FOOT

# ------------------------------------------------------------------ program
ROWS = [('14:00–14:10', 'Welcome', 'Opening Remarks', ''), ('14:10–14:40', 'Keynote', 'Keynote Talk #1 followed by Q&amp;A', 'key'),
        ('14:40–15:10', 'Oral', 'Paper Session I — oral presentations', ''), ('15:10–15:40', 'Keynote', 'Keynote Talk #2 followed by Q&amp;A', 'key'),
        ('15:40–16:10', 'Oral', 'Paper Session II — oral presentations', ''), ('16:10–16:30', 'Break', 'Tea Break', ''),
        ('16:30–17:15', 'Poster', 'Poster Session', ''), ('17:15–17:30', 'Award', 'Best Paper Award &amp; Closing Remarks', '')]
rows = '\n'.join(f'        <tr class="{c}"><td>{t}</td><td><span class="kind">{k}</span> {e}</td></tr>' for t, k, e, c in ROWS)
program = head('Program - HCRS@WebConf 2027', 'Tentative afternoon program for HCRS@WebConf 2027: keynotes, oral paper sessions, a poster session, and the Best Paper Award.', 'program.html') + page_head(
    'Workshop Program',
    'An afternoon of keynotes, oral presentations, posters, and scholarly exchange.') + f'''
<div class="wrap doc single">
  <div class="prose">
    {pmeta(('Date', 'May 10 or 11, 2027<span>Specific day TBA</span>'), ('Time', 'Half-day afternoon<span>IST (UTC+1)</span>'))}
    <p class="lead">HCRS is an in-person, half-day afternoon workshop at <a href="{WWW}">The Web Conference 2027</a> (May 10–14, Dublin, Ireland). The workshop will take place on <strong>May 10 or 11, 2027</strong>; the specific day will be announced once the conference program is finalized.</p>
    <p>The planned program features <strong>two keynote talks</strong>, <strong>two paper sessions</strong> (oral presentations), a <strong>poster session</strong>, and the <strong>Best Paper Award &amp; closing remarks</strong>. All times below are shown in <strong>Irish Standard Time (IST, UTC+1)</strong> and are tentative.</p>
    <h2 id="schedule">Program Schedule</h2>
    <table class="schedule">
      <caption>Half-day afternoon workshop · May 10–11, 2027 (specific day TBA) · Dublin, Ireland · all times IST (UTC+1) · <span class="status tba">Tentative</span></caption>
      <thead><tr><th scope="col">Time (IST)</th><th scope="col">Event</th></tr></thead>
      <tbody>
{rows}
      </tbody>
    </table>
    <h2 id="notes">Notes</h2>
    <ul class="notes">
      <li>The exact workshop date (May 10 or 11, 2027) and the final session times will be published here once the conference program is finalized.</li>
      <li>Accepted papers will be split between <strong>oral presentations</strong> in the two paper sessions and <strong>posters</strong> in the poster session. The oral / poster assignment and the per-talk duration will be announced together with the accepted paper list.</li>
      <li>Keynote speaker names, talk titles, and abstracts will appear on the <a href="keynote.html">Keynote</a> page as invitations are confirmed.</li>
      <li>The workshop is an <strong>in-person</strong> event, consistent with The Web Conference 2027 policy that workshops take place in person.</li>
    </ul>
  </div>
</div>
</main>
''' + FOOT

# ------------------------------------------------------------------ keynote
keynote = head('Keynote Talks - HCRS@WebConf 2027', 'Keynote speakers at HCRS@WebConf 2027: Maarten de Rijke (tentative) and Yupeng Hou (confirmed).', 'keynote.html') + page_head(
    'Keynote Talks',
    'Perspectives from academia and industry on agency, alignment, and long-term value.') + f'''
<div class="wrap doc single">
  <div class="prose">
    {pmeta(('Talks', 'Two 30-min slots<span>Including Q&amp;A</span>'), ('Time', 'Afternoon<span>IST (UTC+1)</span>'))}
    <p class="lead">Two keynote talks (30-minute slots including Q&amp;A) are planned for HCRS@WebConf 2027, covering the workshop’s three thematic pillars of agency, alignment, and long-term value in human-centered recommendation, spanning academic and industrial perspectives.</p>
    <p>Talk titles and abstracts will be announced on this page as they are confirmed.</p>
  </div>
  <div class="speakers" style="margin-top:48px">
    {speaker(*MDR, headtag='h2')}
    {speaker(*YH, headtag='h2')}
  </div>
  <p class="tz" style="margin-top:28px">All keynote slots and times are tentative and subject to the final workshop schedule, which will be published closer to the conference.</p>
</div>
</main>
''' + FOOT

# ------------------------------------------------------------------ papers
papers = head('Accepted Papers - HCRS@WebConf 2027', 'Accepted papers for HCRS@WebConf 2027 will be published following author notification on February 1, 2027.', 'papers.html') + page_head(
    'Accepted Papers',
    'Research from the human‑centered recommendation community.', FANLIGHT) + f'''
<div class="wrap doc single">
  <div class="prose">
    {pmeta(('Notification', 'February 1, 2027'), ('Submission deadline', 'January 4, 2027<span>AoE</span>'))}
    <p class="lead">The list of accepted papers will be published on this page following the paper acceptance notification (February&nbsp;1,&nbsp;2027).</p>
  </div>
  <div class="split" style="margin-top:48px">
    <section class="empty" aria-labelledby="oral"><h2 id="oral" class="h2" style="font-size:1.6rem">Oral Presentations</h2><p>To be announced following author notification on February&nbsp;1,&nbsp;2027.</p></section>
    <section class="empty" aria-labelledby="poster"><h2 id="poster" class="h2" style="font-size:1.6rem">Poster Presentations</h2><p>To be announced following author notification on February&nbsp;1,&nbsp;2027.</p></section>
  </div>
  <div class="award">
    <p><b>Best Paper Award.</b> A Best Paper Award will be presented at the workshop.</p>
    <a class="link" href="cfp.html">Read Call for Papers {RIGHT}</a>
  </div>
</div>
</main>
''' + FOOT

# ------------------------------------------------------------------ committee
committee = head('Organizing Committee - HCRS@WebConf 2027', 'The organizing committee of HCRS@WebConf 2027.', 'committee.html') + page_head(
    'Organizing Committee',
    'The researchers and practitioners bringing HCRS@WebConf 2027 together.') + f'''
<div class="wrap doc single">
  <ul class="people">
{people()}
  </ul>
</div>
<section class="call" aria-labelledby="rev-title">
  <div class="wrap">
    <div><h2 id="rev-title">Call for Reviewers</h2><p>Interested in serving on the Program Committee? Volunteer to help review submissions for HCRS@WebConf 2027. Contact: <a class="inline-link" href="mailto:hc.recsys@gmail.com">hc.recsys@gmail.com</a></p></div>
    <a class="btn" href="{FORM}" {EXT}>Volunteer to Review {ARR}</a>
  </div>
</section>
</main>
''' + FOOT

for name, html in [('index.html', home), ('cfp.html', cfp), ('program.html', program), ('keynote.html', keynote), ('papers.html', papers), ('committee.html', committee)]:
    open(os.path.join(OUT, name), 'w').write(html)
    print(name, len(html))
