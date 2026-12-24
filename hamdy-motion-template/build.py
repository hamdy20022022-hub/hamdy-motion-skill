from pathlib import Path
from zipfile import ZipFile
import re
root=Path(__file__).parent
archive=root.parent/'hamdy-motion-template-V18-ref-sync-github-vercel.zip'
with ZipFile(archive) as z:
    prefix='hamdy-motion-template-v18-ref-sync/'
    for name in z.namelist():
        if name.startswith(prefix) and not name.endswith('/'):
            rel=name[len(prefix):]
            dest=root/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(z.read(name))
p=root/'index.html'
s=p.read_text(encoding='utf-8')
# Replace stale V16 identity defaults with the reference-template identity.
pairs={
'value="أهلاً، أنا"':'value="Hi, I\'m"',
'value="حمدي يحيى"':'value="Hammad Mahmood"',
'value="مصمم جرافيكي • هويات • 3D"':'value="Product Designer · Design Director"',
'value="3"':'value="6"',
'value="سنوات في التصميم"':'value="years of design"',
'value="2023 → 2026"':'value="6+"',
'value="@7mdyd"':'value="Product Designer · Design Director"',
'value="تصميم + ذكاء اصطناعي"':'value="Claude Code"',
'value="100%"':'value="$800K"',
'value="تطور يتضاعف"':'value="FixelCloud"',
'value="2023"':'value="2021"',
'value="الشعارات والهوية البصرية"':'value="Warner Music"',
'value="نظام بصري متكامل من الصفر"':'value="Music · Campaigns"',
'value="2024"':'value="2023"',
'value="إعلانات 3D والأنيميشن"':'value="American Express"',
'value="تحريك احترافي يلفت الانتباه"':'value="Brand · Digital"',
'value="2025"':'value="2020"',
'value="تصوير منتجات ومونتاج"':'value="Fiserv"',
'value="تصميم يوقف التمرير ويحكي قصتك"':'value="Fintech · Products"',
}
for a,b in pairs.items(): s=s.replace(a,b)
# Replace scene 3 and scene 6 markup with reference-oriented content.
s=re.sub(r'            <!-- Scene 3:.*?\n            <!-- Scene 4:', '''            <!-- Scene 3: Four editorial product case studies -->
            <div class="scene" id="sc3">
              <div class="s3-head" id="s3Head">
                <div class="s3-eyebrow ltr-t" id="v-s3eye">products</div>
                <div class="s3-title ltr-t" id="v-s3title">menus &amp; posters</div>
              </div>
              <div class="s3-card" id="s3Card">
                <div class="s3-dots" id="s3Dots"><i class="on"></i><i></i><i></i><i></i></div>
                <div class="s3-mini-bars"><span></span><span style="width:92%;"></span><span style="width:54%;"></span></div>
                <div class="s3-ctitle ltr-t" id="v-cTitle">Warner Music</div>
                <div class="s3-csub ltr-t" id="v-cSub">Music · Campaigns</div>
              </div>
              <div class="s3-foot ltr-t" id="s3Foot"><span id="v-cFoot">Selected work</span><span class="s3-year" id="v-cYear">2021</span></div>
            </div>
            <!-- Scene 4:''',s,count=1,flags=re.S)
s=re.sub(r'            <!-- Scene 6:.*?\n            <!-- Scene 7:', '''            <!-- Scene 6: Design → Code → Claude Code → Plugins → Jarvis -->
            <div class="scene" id="sc6">
              <div class="s6-wrap">
                <div class="s6-eyebrow ltr-t" id="v-s6eye">things I've built</div>
                <div class="s6-title ltr-t" id="v-s6title">design → code</div>
                <div class="s6-feature" id="s6Feature"></div>
                <div class="s6-caption ltr-t" id="v-ooCap">Claude Code</div>
                <div class="s6-chips ltr-t" id="s6Chips"></div>
              </div>
            </div>
            <!-- Scene 7:''',s,count=1,flags=re.S)
s=s.replace('data-t="7.4">3 · البطاقات','data-t="7.8">3 · المنتجات')
s=s.replace('data-t="12.5">4 · التضاعف','data-t="12.0">4 · الأنظمة')
s=s.replace('data-t="15.8">5 · النمو','data-t="15.0">5 · FixelCloud')
s=s.replace('data-t="18.6">6 · ON واحد','data-t="19.0">6 · Design → Code')
s=s.replace('data-t="22.1">7 · المصفوفة','data-t="22.4">7 · الفريق')
s=s.replace('بطاقات العرض الـ 3 (المشهد الثالث)','بطاقات الأعمال الأربع (المشهد الثالث)')
s=s.replace('بطاقات الانقسام والتضاعف (المشهد الرابع ×1 → ×16)','مصفوفة الأنظمة (المشهد الرابع)')
s=s.replace('النمو ومفتاح ON/OFF والختام','النمو، الأدوات، والختام')
s=s.replace('value="تصميم + ذكاء اصطناعي"','value="Claude Code"')
# Four-card editor: add the fourth editable item before the next section.
if 'id="c4Title"' not in s:
    marker='''        <div class="sec-title">مصفوفة الأنظمة'''
    card='''        <div class="card-editor"><div class="card-editor-hd">البطاقة 4</div><div class="grid-3">
          <div class="field"><label>السنة</label><input id="c4Year" type="text" value="2021" /></div>
          <div class="field"><label>العنوان</label><input id="c4Title" type="text" value="Macy's" /></div>
          <div class="field"><label>الوصف</label><input id="c4Sub" type="text" value="Retail · Digital" /></div>
        </div></div>
'''
    s=s.replace(marker,card+marker)
p.write_text(s,encoding='utf-8')
print('Built reference-matched template')

# Add the editable title field and reference-matched scene-six motion engine.
s=s.replace('<div class="field"><label>عنوان التحول (ON)</label><input id="inOOTitle"', '<div class="field"><label>عنوان مشهد التصميم والكود</label><input id="inS6Title" type="text" value="design → code" /></div>\\n          <div class="field"><label>اسم الأداة الأولى</label><input id="inOOTitle"')
s=s.replace("'inRange','inS5Title','inS5Val','inOOTitle'", "'inRange','inS5Title','inS5Val','inS6Title','inOOTitle'")
s=s.replace("'c3Year','c3Title','c3Sub',", "'c3Year','c3Title','c3Sub','c4Year','c4Title','c4Sub',")
s=re.sub(r'  /\* ── Scene 6: SINGLE Clean OFF.*?  /\\* ── Scene 7:', '''  /* ── Scene 6: Design → Code → Claude Code → Plugins → Jarvis ── */
  .s6-wrap { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px; padding:42px 24px; }
  .s6-eyebrow { font-size:12px; font-weight:800; letter-spacing:2px; color:#CBD5E1; text-transform:uppercase; }
  .s6-title { font-size:29px; line-height:1.15; font-weight:950; color:#FFF; text-align:center; }
  .s6-feature { width:248px; height:176px; border-radius:18px; border:1px solid rgba(255,255,255,.14); background:linear-gradient(145deg,rgba(255,255,255,.09),rgba(255,255,255,.025)); box-shadow:0 18px 42px rgba(0,0,0,.28); display:flex; align-items:center; justify-content:center; overflow:hidden; }
  .s6-code-window { width:190px; padding:12px; border-radius:12px; background:#090F18; border:1px solid rgba(255,255,255,.12); text-align:left; }
  .s6-code-window i { display:block; height:5px; border-radius:8px; margin:8px 0; background:linear-gradient(90deg,var(--tpl-accent),rgba(255,255,255,.18)); }
  .s6-plugin-grid { display:grid; grid-template-columns:repeat(2,1fr); gap:8px; width:190px; }
  .s6-plugin-grid span { padding:13px 5px; border-radius:10px; background:#F8FAFC; color:#0B2540; font-size:10px; font-weight:900; text-align:center; }
  .s6-chat { width:202px; padding:12px; border-radius:12px; background:#0B1220; border:1px solid rgba(255,255,255,.12); color:#E2E8F0; text-align:left; font-size:11px; }
  .s6-chat b { display:block; color:var(--tpl-accent); margin-bottom:10px; font-size:12px; }
  .s6-chat span { display:block; padding:7px 9px; margin-top:6px; border-radius:8px; background:rgba(255,255,255,.07); }
  .s6-caption { font-size:22px; font-weight:900; color:var(--tpl-accent); margin-top:8px; min-height:30px; text-align:center; }
  .s6-chips { display:flex; flex-wrap:wrap; gap:6px; justify-content:center; margin-top:4px; }
  .s6-chips span { font-size:11px; font-weight:700; color:#CBD5E1; padding:4px 10px; border-radius:999px; background:rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.14); }
  /* ── Scene 7:''',s,count=1,flags=re.S)
s=re.sub(r'    // Scene 6: SINGLE Clean OFF.*?  \} else if \(idx === 6\) \{', '''    // Scene 6: Design → Code, Claude Code, plugins and Jarvis.
    const tools = getTools();
    const phase = tau < 17.55 ? 0 : tau < 18.55 ? 1 : tau < 19.55 ? 2 : tau < 20.55 ? 3 : 4;
    const feature = document.getElementById('s6Feature');
    const caption = document.getElementById('v-ooCap');
    document.getElementById('v-s6title').textContent = document.getElementById('inS6Title').value;
    const captions = ['', document.getElementById('inOOTitle').value, tools[0] || 'Plugins & extensions', tools[1] || 'Jarvis', tools[2] || '1 designer'];
    caption.textContent = captions[phase];
    const chips = phase === 1 ? ['AI coding','Terminal','Workflow'] : phase === 2 ? ['Plugins','Extensions','Tools'] : phase === 3 ? ['Assistant','Automations'] : [];
    document.getElementById('s6Chips').innerHTML = chips.map(x => `<span>${esc(x)}</span>`).join('');
    const views = [
      `<div class="s6-code-window"><b style="color:var(--tpl-accent)">DESIGN</b><i style="width:88%"></i><i style="width:62%"></i><i style="width:74%"></i></div>`,
      `<div class="s6-code-window"><b style="color:var(--tpl-accent)">CLAUDE CODE</b><i style="width:84%"></i><i style="width:65%"></i><i style="width:91%"></i><i style="width:48%"></i></div>`,
      `<div class="s6-plugin-grid"><span>Plugins</span><span>Extensions</span><span>Tools</span><span>Workflows</span></div>`,
      `<div class="s6-chat"><b>JARVIS</b><span>Ready when you are.</span><span>Task completed ✓</span></div>`,
      `<div style="width:24px;height:24px;border-radius:50%;background:var(--tpl-accent);box-shadow:0 0 34px var(--tpl-accent-glow)"></div>`
    ];
    feature.innerHTML = views[phase];
    if (phase === 0) { const q=easeInOutCubic(seg(tau,16.65,17.50)); dotX=lerp(78,282,q); dotY=248-Math.sin(q*Math.PI)*20; }
    else if (phase === 1) { dotX=268; dotY=232-Math.sin(seg(tau,17.55,18.55)*Math.PI)*12; }
    else if (phase === 2) { const q=easeInOutCubic(seg(tau,18.55,19.55)); dotX=lerp(92,268,q); dotY=254-Math.sin(q*Math.PI)*14; }
    else if (phase === 3) { const q=easeInOutCubic(seg(tau,19.55,20.55)); dotX=lerp(268,180,q); dotY=232-Math.sin(q*Math.PI)*18; }
    else { dotX=180; dotY=250; }
    dotS=1.0+en*0.25;
  } else if (idx === 6) {''',s,count=1,flags=re.S)
p.write_text(s,encoding='utf-8')




# ── V19 motion pass: continuous glossy ball, bounce physics and word-hit pulses ──
s = p.read_text(encoding='utf-8')

def replace_once(source, old, new, label):
    if old not in source:
        raise SystemExit('Motion upgrade could not find expected source: ' + label)
    return source.replace(old, new, 1)

s, css_count = re.subn(
    r"  #hero-geo \{.*?\n  \}\n  #geo-ring \{.*?\n  \}",
    """  #hero-geo {
    position: absolute; left: 0; top: 0; z-index: 82; pointer-events: none;
    width: 26px; height: 26px; border-radius: 50%;
    background: radial-gradient(circle at 30% 24%, #FFFFFF 0%, #FFFFFF 7%, var(--tpl-accent) 29%, var(--tpl-accent) 57%, #07314B 100%);
    box-shadow: 0 0 24px var(--tpl-accent-glow), inset -4px -5px 8px rgba(0,0,0,.30), inset 3px 3px 7px rgba(255,255,255,.72);
    will-change: transform, opacity;
  }
  #geo-ring {
    position: absolute; left: 0; top: 0; z-index: 78; pointer-events: none;
    width: 42px; height: 42px; opacity: 0;
    border: 2px solid var(--tpl-accent); border-radius: 50%;
    box-shadow: 0 0 16px var(--tpl-accent-glow);
    will-change: transform, opacity;
  }""",
    s,
    count=1,
    flags=re.S
)
if css_count != 1:
    raise SystemExit('Motion upgrade could not replace the ball CSS block')

s = replace_once(s, "      const hop = Math.sin(p * Math.PI) * 32;", "      const hop = Math.sin(p * Math.PI) * 48;", "word hop arc")
s = replace_once(s, "  let dotX = 180, dotY = 300, dotS = 1.0, dotOp = 1;", "  let dotX = 180, dotY = 300, dotS = 1.0, dotOp = 1, wordHit = 0;", "ball hit state")
s = replace_once(
    s,
    """    dotX = hop.x; dotY = hop.y; dotS = 1.0 + en * 0.25;
    // Update pulse triggers dynamically
    if (allCount > 0 && Math.abs(tau - (times[times.length - 1])) < 0.04) dotS = 1.4;""",
    """    dotX = hop.x; dotY = hop.y;
    wordHit = times.reduce((hit, at) => Math.max(hit, Math.max(0, 1 - Math.abs(tau - at) / 0.16)), 0);
    dotS = 1.0 + en * 0.16 + wordHit * 0.34;""",
    "per-word bounce impact"
)
s = replace_once(
    s,
    "    dotX = hop.x; dotY = hop.y; dotS = 0.85 + en * 0.2;",
    """    dotX = hop.x; dotY = hop.y;
    wordHit = times.reduce((hit, at) => Math.max(hit, Math.max(0, 1 - Math.abs(tau - at) / 0.16)), 0);
    dotS = 0.9 + en * 0.14 + wordHit * 0.32;""",
    "closing word bounce impact"
)
s = replace_once(
    s,
    "  heroGeo.style.background = heroShape === 'ring' ? 'transparent' : 'var(--tpl-accent)';",
    """  heroGeo.style.background = heroShape === 'ring' ? 'transparent' : heroShape === 'circle'
    ? 'radial-gradient(circle at 30% 24%, #FFFFFF 0%, #FFFFFF 7%, var(--tpl-accent) 29%, var(--tpl-accent) 57%, #07314B 100%)'
    : 'var(--tpl-accent)';
  heroGeo.style.boxShadow = heroShape === 'circle'
    ? '0 0 24px var(--tpl-accent-glow), inset -4px -5px 8px rgba(0,0,0,.30), inset 3px 3px 7px rgba(255,255,255,.72)'
    : '0 0 22px var(--tpl-accent-glow)';""",
    "glossy ball shading"
)

s, motion_count = re.subn(
    r"  const rot = heroShape === 'diamond' \? 45 : 0;\n  heroGeo\.style\.opacity = dotOp\.toFixed\(3\);\n  heroGeo\.style\.transform = .*?;\n",
    """  const sceneStart = [0, 2.43, 5.10, 10.50, 13.40, 16.60, 19.70, 23.80][idx];
  const sceneElapsed = Math.max(0, tau - sceneStart);
  const bouncePhase = (sceneElapsed / 0.72) % 1;
  const bounceArc = Math.sin(Math.PI * bouncePhase);
  const impact = (idx === 1 || idx === 7) ? 0 : Math.pow(Math.max(0, 1 - Math.min(bouncePhase, 1 - bouncePhase) / 0.15), 2);
  if (idx !== 1 && idx !== 7) {
    dotY -= bounceArc * 38;
    dotX += Math.sin(sceneElapsed * 3.2) * 10;
  }
  const scaleX = dotS * (1 + impact * 0.24 + wordHit * 0.16 - bounceArc * 0.05);
  const scaleY = dotS * (1 - impact * 0.22 - wordHit * 0.10 + bounceArc * 0.13);
  const rot = heroShape === 'diamond' ? 45 : 0;
  heroGeo.style.opacity = dotOp.toFixed(3);
  heroGeo.style.transform = 'translate(' + (dotX - 13).toFixed(1) + 'px, ' + (dotY - 13).toFixed(1) + 'px) rotate(' + rot + 'deg) scaleX(' + scaleX.toFixed(3) + ') scaleY(' + scaleY.toFixed(3) + ')';
""",
    s,
    count=1,
    flags=re.S
)
if motion_count != 1:
    raise SystemExit('Motion upgrade could not replace the ball transform block')

s, ring_count = re.subn(
    r"  geoRing\.style\.opacity = rOp\.toFixed\(3\);\n  geoRing\.style\.transform = .*?;\n",
    """  rOp = Math.max(rOp, wordHit * 0.86, impact * 0.5);
  rSc = Math.max(rSc, 0.7 + wordHit * 2.5, 0.7 + impact * 2.0);
  geoRing.style.opacity = rOp.toFixed(3);
  geoRing.style.transform = 'translate(' + (dotX - 21).toFixed(1) + 'px, ' + (dotY - 21).toFixed(1) + 'px) rotate(' + rot + 'deg) scale(' + rSc.toFixed(2) + ')';
""",
    s,
    count=1,
    flags=re.S
)
if ring_count != 1:
    raise SystemExit('Motion upgrade could not replace the shockwave transform block')

p.write_text(s, encoding='utf-8')


# ── Word-by-word kinetic typography: the ball lands on each heading word ──
s = p.read_text(encoding='utf-8')
anchor = "  // Apply Hero Dot Style & Transform"
if anchor not in s:
    raise SystemExit('Word timing upgrade could not find the hero transform anchor')
word_motion = """  // The ball leads the headline: one landing, one revealed word.
  const animateHeading = (elementId, rawText, startAt, stepAt) => {
    const el = document.getElementById(elementId);
    if (!el || !rawText || !rawText.trim()) return;
    const words = rawText.trim().split(/\\\\s+/).filter(Boolean);
    el.innerHTML = buildWordsHtml(rawText, 'ball-word', tau, startAt, stepAt, true);
    const times = words.map((_, i) => startAt + i * stepAt);
    const hop = hopAboveWord(el, '.ball-word', times, tau, dotX, dotY);
    dotX = hop.x; dotY = hop.y;
    wordHit = times.reduce((hit, at) => Math.max(hit, Math.max(0, 1 - Math.abs(tau - at) / 0.16)), 0);
    dotS = 1.0 + en * 0.14 + wordHit * 0.32;
    const lastAt = times[times.length - 1] + 0.42;
    if (tau > lastAt) {
      const drift = tau - lastAt;
      dotX += Math.sin(drift * 4.4) * 28;
      dotY -= Math.abs(Math.sin(drift * 5.2)) * 24;
    }
  };
  if (idx === 2) {
    const title = document.getElementById('v-s3title');
    const raw = title.dataset.ballText || title.textContent.trim();
    title.dataset.ballText = raw;
    animateHeading('v-s3title', raw, 5.32, 0.30);
  } else if (idx === 3) {
    const title = document.getElementById('v-s4title');
    const raw = title.dataset.ballText || title.textContent.trim();
    title.dataset.ballText = raw;
    animateHeading('v-s4title', raw, 10.72, 0.27);
  } else if (idx === 4) {
    const title = document.getElementById('v-s5title');
    const raw = title.dataset.ballText || title.textContent.trim();
    title.dataset.ballText = raw;
    animateHeading('v-s5title', raw, 13.62, 0.27);
  } else if (idx === 5) {
    const raw = document.getElementById('inS6Title').value;
    animateHeading('v-s6title', raw, 16.82, 0.26);
  }
"""
s = s.replace(anchor, word_motion + anchor, 1)

# Do not layer a second generic jump over a word-following trajectory.
s = s.replace(
    "  const impact = (idx === 1 || idx === 7) ? 0 : Math.pow(Math.max(0, 1 - Math.min(bouncePhase, 1 - bouncePhase) / 0.15), 2);",
    "  const hasWordTrack = idx >= 2 && idx <= 5;\\n  const impact = (idx === 1 || idx === 7 || hasWordTrack) ? 0 : Math.pow(Math.max(0, 1 - Math.min(bouncePhase, 1 - bouncePhase) / 0.15), 2);",
    1
)
s = s.replace(
    "  if (idx !== 1 && idx !== 7) {",
    "  if (idx !== 1 && idx !== 7 && !hasWordTrack) {",
    1
)
p.write_text(s, encoding='utf-8')


# Ensure generic bounce is skipped when the ball is following a word track.
s = p.read_text(encoding='utf-8')
s = s.replace(
    "  const impact = (idx === 1 || idx === 7) ? 0 : Math.pow(Math.max(0, 1 - Math.min(bouncePhase, 1 - bouncePhase) / 0.15), 2);",
    "  const hasWordTrack = idx >= 2 && idx <= 5;\n  const impact = (idx === 1 || idx === 7 || hasWordTrack) ? 0 : Math.pow(Math.max(0, 1 - Math.min(bouncePhase, 1 - bouncePhase) / 0.15), 2);",
    1
)
p.write_text(s, encoding='utf-8')


# Repair escaped newline and regex characters in the generated browser script.
s = p.read_text(encoding='utf-8')
s = s.replace(
    "const hasWordTrack = idx >= 2 && idx <= 5;\\n  const impact",
    """const hasWordTrack = idx >= 2 && idx <= 5;
  const impact""",
    1
)
s = s.replace("split(/\\\\\\\\s+/)", "split(/\\\\s+/)", 1)
p.write_text(s, encoding='utf-8')


# Preserve natural spacing between inline kinetic words in headline rows.
s = p.read_text(encoding='utf-8')
anchor = "  /* ── Choreographed Hopping Dot / Geometric Hero ── */"
if anchor not in s:
    raise SystemExit('Word spacing upgrade could not find the motion CSS anchor')
s = s.replace(
    anchor,
    """  .ball-word { margin-inline: 0.12em; }
  
  /* ── Choreographed Hopping Dot / Geometric Hero ── */""",
    1
)
p.write_text(s, encoding='utf-8')
