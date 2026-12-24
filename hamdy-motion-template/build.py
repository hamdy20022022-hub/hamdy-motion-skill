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
    const words = rawText.trim().split(/\\\s+/).filter(Boolean);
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
s = s.replace("split(/\\\\\\\s+/)", "split(/\\\s+/)", 1)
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


# ── V20 Pro editor upgrade: crop workspace, UI language pass, faster playback ──
s = p.read_text(encoding='utf-8')
speed_markup = '''
<label class="speed-control" for="motionSpeed"><span id="speedLabel">السرعة</span>
<select id="motionSpeed" aria-label="Playback speed"><option value="0.75">0.75×</option><option value="1" selected>1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option><option value="1.75">1.75×</option><option value="2">2×</option></select></label>
'''
if 'id="motionSpeed"' not in s:
    s=s.replace('<span class="time-lbl" id="timeLbl">0.0s</span>','<span class="time-lbl" id="timeLbl">0.0s</span>'+speed_markup,1)
crop_markup = '''
<div id="hmCropModal" class="hm-crop-modal" aria-hidden="true"><section class="hm-crop-panel" role="dialog" aria-modal="true" aria-labelledby="hmCropTitle">
<header class="hm-crop-head"><div><strong id="hmCropTitle">قص الصورة وضبطها</strong><small id="hmCropHint">اسحب داخل الصورة لتحديد الجزء المطلوب</small></div><button type="button" id="hmCropClose" class="hm-crop-close" aria-label="Close">×</button></header>
<div class="hm-crop-stage"><canvas id="hmCropCanvas" width="900" height="620"></canvas></div>
<div class="hm-crop-tools"><label><span id="hmAspectLabel">نسبة القص</span><select id="hmCropAspect"><option value="free">حر</option><option value="1">1:1</option><option value="0.8">4:5</option><option value="1.7777778">16:9</option><option value="1.5">3:2</option></select></label>
<label class="hm-zoom"><span id="hmZoomLabel">تكبير</span><input id="hmCropZoom" type="range" min="1" max="2.5" step="0.05" value="1"></label>
<button type="button" id="hmCropReset" class="hm-secondary">إعادة ضبط</button><button type="button" id="hmCropApply" class="hm-primary">اعتماد القص وإضافة الصورة</button></div></section></div>
'''
if 'id="hmCropModal"' not in s: s=s.replace('<script>',crop_markup+'<script>',1)
crop_css = '''
.speed-control{display:flex;align-items:center;gap:7px;color:#94a3b8;font-size:11px;font-weight:800;white-space:nowrap}.speed-control select{background:#0b1727;color:#f8fafc;border:1px solid rgba(148,163,184,.25);border-radius:9px;padding:7px 9px;font-weight:800}
.hm-crop-modal{position:fixed;inset:0;z-index:9999;display:none;align-items:center;justify-content:center;padding:16px;background:rgba(2,8,18,.84);backdrop-filter:blur(12px)}.hm-crop-modal.open{display:flex}
.hm-crop-panel{width:min(760px,100%);max-height:94dvh;overflow:auto;background:#101b2b;color:#f8fafc;border:1px solid rgba(255,255,255,.13);border-radius:20px;padding:16px;box-shadow:0 28px 90px rgba(0,0,0,.5)}
.hm-crop-head{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:12px}.hm-crop-head strong{display:block;font-size:16px}.hm-crop-head small{display:block;color:#9fb0c5;margin-top:4px;font-size:12px}
.hm-crop-close{width:36px;height:36px;border:0;border-radius:10px;background:#253348;color:white;font-size:24px;cursor:pointer}.hm-crop-stage{width:100%;height:min(58dvh,480px);min-height:220px;background:#07101c;border:1px solid rgba(255,255,255,.12);border-radius:14px;overflow:hidden;display:grid;place-items:center;touch-action:none}#hmCropCanvas{display:block;width:100%;height:100%;object-fit:contain;touch-action:none;cursor:crosshair}
.hm-crop-tools{display:flex;align-items:end;gap:10px;flex-wrap:wrap;margin-top:14px}.hm-crop-tools label{display:flex;flex-direction:column;gap:6px;color:#aebdd0;font-size:11px;font-weight:800}.hm-crop-tools select{background:#1b2a3e;color:#fff;border:1px solid #35465e;border-radius:9px;padding:9px;min-width:88px}.hm-zoom{flex:1;min-width:120px}.hm-zoom input{width:100%}
.hm-primary,.hm-secondary{border:0;border-radius:10px;padding:10px 14px;font-weight:900;cursor:pointer}.hm-primary{background:var(--tpl-accent,#F8951D);color:#07111e}.hm-secondary{background:#26364b;color:#fff}
@media(max-width:560px){.hm-crop-panel{padding:12px;border-radius:16px}.hm-crop-tools{display:grid;grid-template-columns:1fr 1fr}.hm-crop-tools .hm-primary{grid-column:1/-1}.hm-crop-stage{height:48dvh}.speed-control{font-size:10px}}
'''
if '.hm-crop-modal{' not in s: s=s.replace('</style>',crop_css+'</style>',1)
v20_js = r"""
// V20 playback speed.
let hmPlaybackSpeed=1;
const hmSpeed=document.getElementById('motionSpeed');
if(hmSpeed) hmSpeed.addEventListener('change',()=>{hmPlaybackSpeed=Math.max(.5,Math.min(2,Number(hmSpeed.value)||1));showToast((lang==='ar'?'سرعة التشغيل: ':'Playback speed: ')+hmPlaybackSpeed+'×');});
function loop(ts){if(!playing)return;if(!lastTs)lastTs=ts;const delta=Math.min(.08,Math.max(0,(ts-lastTs)/1000));t+=delta*hmPlaybackSpeed;lastTs=ts;if(t>=DURATION){t=0;bgm.currentTime=0;}renderAt(t);requestAnimationFrame(loop);}

// Translate fixed UI copy, tabs, form labels, controls and cropper; preserve user-entered values.
const hmI18n={
'استوديو قالب موشن حمدي V18 — متزامن مع الفيديو المرجعي':'Hamdy Motion Template Studio — Reference Sync','استوديو القالب V18':'TEMPLATE STUDIO V20','معرض حمدي':'Hamdy Portfolio',
'قالب موشن حمدي V18 — مطابق للفيديو المرجعي':'Hamdy Motion Template — Pro Motion Editor','النقطة تقفز فوق كل كلمة عند ظهورها، بطاقات وانقسامات قابلة للتعديل بالكامل، مفتاح ON واحد نظيف، وبورتريه هافتون احترافي بدون قص.':'A fully editable motion template with kinetic typography, dynamic transitions and a professional halftone portrait.',
'صورة حمدي الافتراضية':'Default portrait','أزرق جليدي':'Ice Blue','سنوات في التصميم':'Years in design','مصمم جرافيكي • هويات • 3D':'Graphic Designer · Branding · 3D','أصمّم وأنفّذ':'I DESIGN & BUILD','شعارات • 3D • تصوير':'Logos · 3D · Photography','الشعارات والهوية البصرية':'Brand identity','نظام بصري متكامل من الصفر':'A complete visual system from scratch','تصميم وهويات بصرية':'Design & branding','أدمج بين':'I BRING TOGETHER','التصميم والتصوير والمونتاج':'Design, photography & editing','أنظمة بصرية قابلة للتوسع':'Scalable visual systems','مسيرتي الإبداعية':'MY CREATIVE JOURNEY','تطور يتضاعف':'Growth in motion','شغف ودقة في كل تفصيلة':'Passion and precision in every detail','تطور مستمر عاماً بعد عام':'Continuous growth, year after year','أدواتي':'MY TOOLKIT','الفكرة ← التنفيذ':'IDEA → EXECUTION','تصميم + ذكاء اصطناعي':'Design + AI','نقطة واحدة':'ONE DOT','حمدي يحيى':'Hammad Yahia',
'▶ تشغيل':'▶ Play','⏸ إيقاف':'⏸ Pause','السرعة':'Speed','1 · البداية':'1 · Intro','2 · الاسم':'2 · Name','3 · البطاقات':'3 · Cards','4 · التضاعف':'4 · Multiply','5 · النمو':'5 · Growth','6 · ON واحد':'6 · Switch','7 · المصفوفة':'7 · Matrix','8 · البورتريه':'8 · Portrait',
'النصوص':'Text','البطاقات والانقسام':'Cards & split','الصورة':'Image','الألوان':'Colors','الشكل والصوت':'Shape & audio','الهوية والنص الافتتاحي':'Identity & intro','التحية':'Greeting','الاسم':'Name','التخصص / الوصف':'Role / description','عدد السنوات':'Years','عنوان السنوات':'Years label','النطاق':'Range','عنوان النمو':'Growth title','رقم النمو النهائي':'Final growth value','عنوان التحول (ON)':'Switch title','رسالة الختام':'Closing message','الحساب / التوقيع':'Handle / signature','أدوات تحت ON (بفاصلة)':'Tools (comma separated)',
'بطاقات العرض الـ 3 (المشهد الثالث)':'Showcase cards (scene 3)','البطاقة 1':'Card 1','البطاقة 2':'Card 2','البطاقة 3':'Card 3','السنة':'Year','العنوان':'Title','الوصف':'Description','بطاقات الانقسام والتضاعف (المشهد الرابع ×1 → ×16)':'Split & multiply cards (scene 4)','عنوان المشهد':'Scene title','نصوص مراحل البكسلات / المصفوفة (المشهد السابع)':'Pixel / matrix stage labels (scene 7)','المرحلة 1':'Stage 1','المرحلة 2':'Stage 2','المرحلة 3':'Stage 3','المرحلة 4':'Stage 4',
'صورتك بالبكسلات الاحترافية (بدون أي قص)':'Your professional halftone portrait','اضغط لرفع صورتك أو اسحبها هنا':'Click to upload or drag your image here','بمجرد إضافة صورتك تختفي صورة حمدي الافتراضية وتُعرض صورتك كاملة بنسبة أبعادها الحقيقية.':'Your image replaces the default portrait and keeps its original proportions.','معالجة هافتون احترافية · بدون قص':'Professional halftone processing · No crop','استعادة صورة حمدي':'Restore default portrait','نمط عرض الصورة':'Image display mode','بكسلات هافتون احترافية (Halftone)':'Professional halftone pixels','صورة أصلية كاملة (بدون قص)':'Full original image (no crop)','تباين البورتريه (':'Portrait contrast (',
'قص الصورة وضبطها':'Crop & adjust image','اسحب داخل الصورة لتحديد الجزء المطلوب':'Drag over the image to select the area you want to keep','نسبة القص':'Aspect ratio','حر':'Free','تكبير':'Zoom','إعادة ضبط':'Reset','اعتماد القص وإضافة الصورة':'Apply crop & add image'
,'العربية':'Arabic','3 · المنتجات':'3 · Products','4 · الأنظمة':'4 · Systems','7 · الفريق':'7 · Team',
'النمو، الأدوات، والختام':'Growth, tools & finale','عنوان مشهد التصميم والكود':'Design & code scene title','اسم الأداة الأولى':'First tool name',
'بطاقات الأعمال الأربع (المشهد الثالث)':'Four showcase cards (scene 3)','مصفوفة الأنظمة (المشهد الرابع)':'System matrix (scene 4)',
'محتوى البطاقات المنقسمة (افصل بينها بفاصلة ، أو ,)':'Split-card content (separate with commas)',
'شعارات، هوية بصرية، 3D، مونتاج، إعلانات، موشن جرافيك، تصوير منتجات، سوشيال ميديا، بوسترات، واجهات UI، تحريك، إخراج فني، تغليف، تايبوجرافي، عروض، أنيميشن':'Logos, visual identity, 3D, editing, ads, motion graphics, product photography, social media, posters, UI, animation, art direction, packaging, typography, presentations',
'صورتك بالبكسلات الاحترافية (بدون أي قص)':'Your professional halftone portrait (no crop)','اضغط لرفع صورتك أو اسحبها هنا':'Click to upload your image or drag it here',
'بمجرد إضافة صورتك تختفي صورة حمدي الافتراضية وتُعرض صورتك كاملة بنسبة أبعادها الحقيقية.':'Your image replaces the default portrait and keeps its original aspect ratio.',
'استعادة صورة حمدي':'Restore default portrait','نمط عرض الصورة':'Image display mode','صورة أصلية كاملة (بدون قص)':'Full original image (no crop)',
'دقة البكسلات (':'Dot size (','تباين البورتريه (':'Portrait contrast (',
'في نمط البكسلات، يُرسم كل بكسل بحجم يتناسب مع إضاءة الصورة وتباينها (تماماً مثل الفيديو المرجعي وفيديو V16) مع إزالة الخلفية الفاتحة تلقائياً عند رفع صورة بخلفية بيضاء، ودون قصّ أي جزء من الصورة.':'In pixel mode, dot size follows image luminance and contrast. Light backgrounds are reduced automatically; the original image is never stretched.',
'لوحات ألوان هويات بصرية باردة وعصرية':'Modern, cool brand palettes','تخصيص الألوان يدوياً':'Custom colors','لون التمييز (Accent)':'Accent color','اللون الأساسي (Primary)':'Primary color',
'شكل النقطة المتحركة داخل الفيديو (بدون شعارك)':'Animated shape inside the video (not your logo)','دائرة مضيئة':'Glowing circle','مربع مستدير':'Rounded square','معيّن هندسي':'Geometric diamond','حلقة مفرّغة':'Hollow ring',
'الصوت والمزامنة':'Audio & sync','مصدر الصوت':'Audio source','الإيقاع المرجعي (31.16s مزامن)':'Reference beat (31.16s synced)','رفع صوتك الخاص (MP3 / WAV)':'Upload your audio (MP3 / WAV)','كتم الصوت':'Mute audio','اختر ملف الصوت':'Choose audio file',
'إظهار مؤشر نبض الصوت (Equalizer)':'Show audio pulse indicator (equalizer)','إظهار الشبكة المعمارية في المشاهد الفاتحة':'Show architectural grid in bright scenes',
'هويتك القادمة تبدأ هنا':'Your next identity starts here','فوتوشوب، إليستريتور، 3D، موشن':'Photoshop, Illustrator, 3D, Motion','التصميم والتصوير والمونتاج':'Design, photography & editing',
'نقطة واحدة':'One dot','تتضاعف':'Multiply','ويتطور الأثر':'Impact evolves','بكسلات تصنع صورتك':'Pixels shape your portrait','إعادة':'Restart'
};
function hmTranslate(language){
 const english=language==='en';
 const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);const list=[];
 while(walker.nextNode())list.push(walker.currentNode);
 list.forEach(node=>{const raw=node.nodeValue.trim();if(!raw)return;if(node.__hmOriginal===undefined)node.__hmOriginal=node.nodeValue;const original=node.__hmOriginal.trim();const leading=node.__hmOriginal.match(/^\s*/)[0],trailing=node.__hmOriginal.match(/\s*$/)[0];node.nodeValue=leading+(english?(hmI18n[original]||original):original)+trailing;});
 document.querySelectorAll('input[placeholder],input[value],textarea[placeholder],button[title]').forEach(el=>{['placeholder','value','title'].forEach(attr=>{if(!el.hasAttribute(attr))return;const key='hmOrig'+attr;if(el.dataset[key]===undefined)el.dataset[key]=el.getAttribute(attr);const original=el.dataset[key];if(hmI18n[original]){const translated=english?hmI18n[original]:original;el.setAttribute(attr,translated);if(attr==='value'&&'value' in el)el.value=translated;}});});if(typeof syncTexts==='function')syncTexts();
 document.documentElement.lang=language;document.documentElement.dir=english?'ltr':'rtl';
 document.title=english?'Hamdy Motion Studio V20 — Pro Motion Template':'استوديو موشن حمدي V20 — قالب احترافي';
 const set=(id,value)=>{const el=document.getElementById(id);if(el)el.textContent=value;};
 set('speedLabel',english?'Speed':'السرعة');set('hmCropTitle',english?'Crop & adjust image':'قص الصورة وضبطها');set('hmCropHint',english?'Drag to select the area to keep':'اسحب داخل الصورة لتحديد الجزء المطلوب');set('hmAspectLabel',english?'Aspect ratio':'نسبة القص');set('hmZoomLabel',english?'Zoom':'تكبير');set('hmCropReset',english?'Reset':'إعادة ضبط');set('hmCropApply',english?'Apply crop & add image':'اعتماد القص وإضافة الصورة');
 const close=document.getElementById('hmCropClose');if(close)close.setAttribute('aria-label',english?'Close crop editor':'إغلاق محرر القص');
}
const hmSetLangOriginal=setLang;
setLang=function(language){hmSetLangOriginal(language);hmTranslate(language);};
document.getElementById('langAr').addEventListener('click',()=>hmTranslate('ar'));
document.getElementById('langEn').addEventListener('click',()=>hmTranslate('en'));

// Interactive cropper: responsive pointer selection, preset aspect ratios, zoom and safe image validation.
const hmModal=document.getElementById('hmCropModal'),hmCanvas=document.getElementById('hmCropCanvas'),hmCtx=hmCanvas.getContext('2d'),hmImage=new Image();
let hmDraw=null,hmRect=null,hmStart=null,hmDragging=false,hmZoom=1;
function hmFit(){const iw=hmImage.naturalWidth,ih=hmImage.naturalHeight,scale=Math.min(hmCanvas.width/iw,hmCanvas.height/ih)*hmZoom,w=iw*scale,h=ih*scale;hmDraw={x:(hmCanvas.width-w)/2,y:(hmCanvas.height-h)/2,w,h,scale};hmRect={x:hmDraw.x+w*.08,y:hmDraw.y+h*.08,w:w*.84,h:h*.84};hmPaint();}
function hmPaint(){const c=hmCanvas,x=hmCtx,d=hmDraw,r=hmRect;x.clearRect(0,0,c.width,c.height);x.fillStyle='#07101c';x.fillRect(0,0,c.width,c.height);if(!hmImage.complete||!d)return;x.drawImage(hmImage,d.x,d.y,d.w,d.h);if(!r)return;x.fillStyle='rgba(2,8,18,.62)';x.fillRect(d.x,d.y,d.w,d.h);x.clearRect(r.x,r.y,r.w,r.h);x.save();x.beginPath();x.rect(r.x,r.y,r.w,r.h);x.clip();x.drawImage(hmImage,d.x,d.y,d.w,d.h);x.restore();x.strokeStyle='#fff';x.lineWidth=2;x.strokeRect(r.x,r.y,r.w,r.h);x.strokeStyle='rgba(255,255,255,.45)';x.lineWidth=1;for(let i=1;i<3;i++){x.beginPath();x.moveTo(r.x+r.w*i/3,r.y);x.lineTo(r.x+r.w*i/3,r.y+r.h);x.stroke();x.beginPath();x.moveTo(r.x,r.y+r.h*i/3);x.lineTo(r.x+r.w,r.y+r.h*i/3);x.stroke();}}
function hmPoint(e){const r=hmCanvas.getBoundingClientRect();return{x:(e.clientX-r.left)*hmCanvas.width/r.width,y:(e.clientY-r.top)*hmCanvas.height/r.height};}
function hmOpenCrop(file){if(!file||!file.type.startsWith('image/')){showToast(lang==='ar'?'اختر ملف صورة صالحاً':'Choose a valid image file');return;}if(file.size>20*1024*1024){showToast(lang==='ar'?'حجم الصورة يتجاوز 20 ميجابايت':'Image exceeds 20 MB');return;}const reader=new FileReader();reader.onerror=()=>showToast(lang==='ar'?'تعذر قراءة الصورة':'Could not read image');reader.onload=()=>{hmImage.onload=()=>{hmZoom=1;document.getElementById('hmCropZoom').value='1';hmFit();hmModal.classList.add('open');hmModal.setAttribute('aria-hidden','false');hmTranslate(lang);};hmImage.onerror=()=>showToast(lang==='ar'?'الصورة غير مدعومة':'Unsupported image');hmImage.src=reader.result;};reader.readAsDataURL(file);}
function handlePhoto(file){hmOpenCrop(file);}
function hmApplyCrop(){if(!hmRect||!hmDraw)return;const d=hmDraw,r=hmRect,scale=d.scale,sx=Math.max(0,(r.x-d.x)/scale),sy=Math.max(0,(r.y-d.y)/scale),sw=Math.min(hmImage.naturalWidth-sx,r.w/scale),sh=Math.min(hmImage.naturalHeight-sy,r.h/scale);if(sw<2||sh<2){showToast(lang==='ar'?'حدد مساحة أكبر للقص':'Select a larger crop area');return;}const out=document.createElement('canvas');out.width=Math.round(sw);out.height=Math.round(sh);out.getContext('2d').drawImage(hmImage,sx,sy,sw,sh,0,0,out.width,out.height);customPhotoDataUrl=out.toDataURL('image/png');document.getElementById('photoDot').classList.add('custom');document.getElementById('photoStatusLbl').textContent=lang==='ar'?'صورتك مفعّلة':'Your image is active';document.getElementById('photoFileName').textContent=lang==='ar'?'صورة مخصصة':'Custom image';document.getElementById('resetPhotoBtn').style.display='inline-flex';loadPortrait(customPhotoDataUrl,true);if(!playing){t=26.8;renderAt(t);}hmModal.classList.remove('open');hmModal.setAttribute('aria-hidden','true');showToast(lang==='ar'?'تم قص الصورة وإضافتها ✓':'Image cropped and added ✓');}
hmCanvas.addEventListener('pointerdown',e=>{if(!hmDraw)return;hmCanvas.setPointerCapture(e.pointerId);hmStart=hmPoint(e);hmRect={x:hmStart.x,y:hmStart.y,w:1,h:1};hmDragging=true;hmPaint();});
hmCanvas.addEventListener('pointermove',e=>{if(!hmDragging||!hmStart)return;const p=hmPoint(e),d=hmDraw;let x=Math.min(hmStart.x,p.x),y=Math.min(hmStart.y,p.y),w=Math.abs(p.x-hmStart.x),h=Math.abs(p.y-hmStart.y),aspect=document.getElementById('hmCropAspect').value;if(aspect!=='free'&&w>0&&h>0){const a=Number(aspect);if(w/h>a)w=h*a;else h=w/a;if(p.x<hmStart.x)x=hmStart.x-w;if(p.y<hmStart.y)y=hmStart.y-h;}x=Math.max(d.x,Math.min(x,d.x+d.w-2));y=Math.max(d.y,Math.min(y,d.y+d.h-2));w=Math.max(2,Math.min(w,d.x+d.w-x));h=Math.max(2,Math.min(h,d.y+d.h-y));hmRect={x,y,w,h};hmPaint();});
hmCanvas.addEventListener('pointerup',()=>{hmDragging=false;hmStart=null;});
document.getElementById('hmCropAspect').addEventListener('change',()=>{if(hmImage.complete)hmFit();});
document.getElementById('hmCropZoom').addEventListener('input',e=>{hmZoom=Number(e.target.value)||1;hmFit();});
document.getElementById('hmCropReset').addEventListener('click',()=>{hmZoom=1;document.getElementById('hmCropZoom').value='1';hmFit();});
document.getElementById('hmCropApply').addEventListener('click',hmApplyCrop);
document.getElementById('hmCropClose').addEventListener('click',()=>{hmModal.classList.remove('open');hmModal.setAttribute('aria-hidden','true');});
hmModal.addEventListener('click',e=>{if(e.target===hmModal){hmModal.classList.remove('open');hmModal.setAttribute('aria-hidden','true');}});
hmTranslate(lang);
"""
if 'V20 playback speed.' not in s:
    s=s.replace('</script>',v20_js+'\n</script>',1)
p.write_text(s,encoding='utf-8')
print('V20 pro editor patch appended')

# V20 build pipeline marker: regenerate the standalone site on the upgrade branch.
