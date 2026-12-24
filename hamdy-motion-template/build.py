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


# V20 editor upgrade: complete language UI, crop workflow, project portability and faster motion.
p = root/'index.html'
s = p.read_text(encoding='utf-8')
addon = r"""
<style id="v20-style">
.v20-tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:12px;border:1px solid var(--ui-border);border-radius:16px;background:rgba(11,27,45,.72)}
.v20-tools strong{font-size:12px;color:var(--ui-muted);margin-inline-end:auto}
.v20-tools button,.v20-crop button{border:1px solid #38536b;background:#142438;color:#f8fafc;border-radius:10px;padding:9px 12px;font:700 12px inherit;cursor:pointer}
.v20-tools button.primary,.v20-crop button.primary{background:#38bdf8;color:#06111e;border-color:#38bdf8}
.v20-tools small{color:#86efac;font-size:11px}
.v20-crop{position:fixed;inset:0;z-index:9999;display:none;align-items:center;justify-content:center;padding:14px;background:#020812dd;backdrop-filter:blur(12px)}
.v20-crop.open{display:flex}.v20-crop-card{width:min(760px,100%);max-height:94vh;overflow:auto;padding:16px;border:1px solid #33465d;border-radius:20px;background:#0b1726;color:#f8fafc}
.v20-crop-head{display:flex;justify-content:space-between;gap:12px;align-items:center;margin-bottom:12px}.v20-crop-head h2{font-size:18px}.v20-crop-head p,.v20-crop-help{font-size:12px;color:#a7b6c9}
.v20-crop-stage{position:relative;width:100%;max-width:680px;margin:auto;overflow:hidden;border-radius:12px;background:#020812;touch-action:none}
#v20CropCanvas{display:block;width:100%;height:auto;max-height:58vh}#v20CropBox{position:absolute;border:2px solid #38bdf8;box-shadow:0 0 0 9999px #0008;cursor:move;touch-action:none}
#v20CropBox:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent 33%,#fff7 33.2%,transparent 33.5%,transparent 66%,#fff7 66.2%,transparent 66.5%),linear-gradient(0deg,transparent 33%,#fff7 33.2%,transparent 33.5%,transparent 66%,#fff7 66.2%,transparent 66.5%);pointer-events:none}
#v20CropHandle{position:absolute;right:-8px;bottom:-8px;width:18px;height:18px;border-radius:50%;background:#7dd3fc;border:2px solid #06111e;cursor:nwse-resize}
.v20-crop-controls,.v20-crop-actions{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:14px}.v20-crop-controls label{font-size:12px;color:#cbd5e1}
.v20-crop-controls select{padding:8px;border-radius:8px;background:#142438;color:white;border:1px solid #33465d}.v20-crop-actions{justify-content:flex-end}.v20-crop-help{margin-top:10px}
.dropzone{cursor:pointer}.dropzone.drag-active{border-color:#38bdf8!important;background:#38bdf812!important}
@media(max-width:640px){.v20-tools strong{flex-basis:100%}.v20-tools button{flex:1 1 42%}.v20-crop-card{padding:12px}}
</style>
<div class="v20-tools" id="v20Tools"><strong id="v20ToolsTitle">إدارة المشروع</strong><button class="primary" id="v20Save" type="button">حفظ المشروع</button><button id="v20Open" type="button">فتح مشروع</button><button id="v20Export" type="button">تنزيل نسخة JSON</button><button id="v20Reset" type="button">استعادة الإعدادات</button><small id="v20SaveStatus">حفظ تلقائي مفعّل</small><input id="v20Import" type="file" accept=".json,application/json" hidden></div>
<div class="v20-crop" id="v20Crop" role="dialog" aria-modal="true"><div class="v20-crop-card">
<div class="v20-crop-head"><div><h2 id="v20CropTitle">قص الصورة وضبطها</h2><p id="v20CropIntro">اسحب الإطار لتحديد الجزء المطلوب، واسحب المقبض لتغيير حجمه.</p></div><button id="v20CropClose" type="button">✕</button></div>
<div class="v20-crop-stage" id="v20CropStage"><canvas id="v20CropCanvas" width="720" height="480"></canvas><div id="v20CropBox"><span id="v20CropHandle"></span></div></div>
<div class="v20-crop-controls"><label id="v20RatioLabel" for="v20Ratio">نسبة القص</label><select id="v20Ratio"><option value="free">حر</option><option value="1">مربع 1:1</option><option value="0.8">عمودي 4:5</option><option value="1.7777778">أفقي 16:9</option><option value="full">الصورة كاملة</option></select><label id="v20ZoomLabel" for="v20Zoom">حجم إطار القص</label><input id="v20Zoom" type="range" min="35" max="100" value="78"></div>
<p class="v20-crop-help" id="v20CropHelp">حرّك الإطار وعدّل حجمه قبل تطبيق القص. الصورة الأصلية لا تتغير.</p>
<div class="v20-crop-actions"><button id="v20CropCancel" type="button">إلغاء</button><button id="v20CropFull" type="button">استخدام الصورة كاملة</button><button class="primary" id="v20CropApply" type="button">تطبيق وإضافة الصورة</button></div>
</div></div>
<script id="v20-script">
(function(){
const $=id=>document.getElementById(id),origLang=window.setLang,origRender=window.renderAt,origToast=window.showToast;
const tr={
'استوديو قالب موشن حمدي V18':'Hamdy Motion Studio','قالب موشن حمدي V18 — مطابق للفيديو المرجعي':'Hamdy Motion Template V18 — Reference Matched',
'النقطة تقفز فوق كل كلمة عند ظهورها، بطاقات وانقسامات قابلة للتعديل بالكامل، مفتاح ON واحد نظيف، وبورتريه هافتون احترافي بدون قص.':'Kinetic motion template with word-by-word reveals, editable scenes and a professional halftone portrait.',
'معرض حمدي':'Hamdy Portfolio','صورة حمدي الافتراضية':'Default Portrait','▶ تشغيل':'▶ Play','⏸ إيقاف':'⏸ Pause',
'1 · البداية':'1 · Intro','2 · الاسم':'2 · Name','3 · المنتجات':'3 · Work','4 · الأنظمة':'4 · Systems','5 · FixelCloud':'5 · Growth','6 · Design → Code':'6 · Design → Code','7 · الفريق':'7 · Team','8 · البورتريه':'8 · Portrait',
'النصوص':'Content','البطاقات والانقسام':'Cards & Layout','الصورة':'Image','الألوان':'Colors','الشكل والصوت':'Shape & Audio',
'التحية':'Greeting','الاسم':'Name','التخصص / الوصف':'Role / Description','عدد السنوات':'Years','عنوان السنوات':'Years Caption','النطاق':'Range','عنوان النمو':'Growth Title','رقم النمو النهائي':'Final Growth Value','عنوان مشهد التصميم والكود':'Design & Code Title','اسم الأداة الأولى':'First Tool','رسالة الختام':'Closing Message','الحساب / التوقيع':'Handle / Signature','أدوات تحت ON (بفاصلة)':'Tools (comma-separated)',
'السنة':'Year','العنوان':'Title','الوصف':'Description','عنوان المشهد':'Scene Title','صورتك بالبكسلات الاحترافية (بدون أي قص)':'Your Portrait — Professional Halftone','اضغط لرفع صورتك أو اسحبها هنا':'Click to upload or drag your image here',
'بمجرد إضافة صورتك تختفي صورة حمدي الافتراضية وتُعرض صورتك كاملة بنسبة أبعادها الحقيقية.':'Upload a portrait to replace the default image. Crop it or keep the full original.',
'معالجة هافتون احترافية · بدون قص':'Professional halftone processing','نمط عرض الصورة':'Image Display Mode','بكسلات هافتون احترافية (Halftone)':'Professional Halftone','صورة أصلية كاملة (بدون قص)':'Full Original Image (No Crop)',
'دقة البكسلات (5px)':'Pixel Size (5px)','تباين البورتريه (1.25)':'Portrait Contrast (1.25)','لون التمييز (Accent)':'Accent Color','اللون الأساسي (Primary)':'Primary Color','مصدر الصوت':'Audio Source','اختر ملف الصوت':'Choose Audio File',
'دائرة مضيئة':'Glowing Circle','مربع مستدير':'Rounded Square','معيّن هندسي':'Geometric Diamond','حلقة مفرّغة':'Outline Ring',
'أزرق جليدي':'Ice Cobalt','سماوي تقني':'Tech Cyan','بنفسجي ملكي':'Royal Indigo','زمردي هادئ':'Calm Emerald','تيتانيوم فاخر':'Titanium Slate','كلاسيك حمدي':'Hamdy Classic',
'بارد · افتراضي':'Cool · Default','نقي · حديث':'Crisp · Tech','إبداعي · أنيق':'Creative · Elegant','عصري · مريح':'Fresh · Calm','بسيط · راقٍ':'Minimal · Premium','كحلي + برتقالي':'Navy + Orange',
'إدارة المشروع':'Project Tools','حفظ المشروع':'Save Project','فتح مشروع':'Open Project','تنزيل نسخة JSON':'Export JSON','استعادة الإعدادات':'Reset Settings','حفظ تلقائي مفعّل':'Auto-save enabled',
'قص الصورة وضبطها':'Crop & Position Image','اسحب الإطار لتحديد الجزء المطلوب، واسحب المقبض لتغيير حجمه.':'Drag the frame to select the crop. Drag the corner to resize.',
'نسبة القص':'Crop Ratio','حجم إطار القص':'Crop Frame Size','حرّك الإطار وعدّل حجمه قبل تطبيق القص. الصورة الأصلية لا تتغير.':'Move and resize the crop frame before applying. The original stays unchanged.',
'إلغاء':'Cancel','استخدام الصورة كاملة':'Use Full Image','تطبيق وإضافة الصورة':'Apply & Add Image','حر':'Free','مربع 1:1':'Square 1:1','عمودي 4:5':'Portrait 4:5','أفقي 16:9':'Landscape 16:9','الصورة كاملة':'Full Image'
};
const rev={};Object.keys(tr).forEach(k=>rev[tr[k]]=k);
function translate(l){
const map=l==='en'?tr:rev,w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),a=[];while(w.nextNode())a.push(w.currentNode);
a.forEach(n=>{const v=n.nodeValue.trim();if(map[v])n.nodeValue=n.nodeValue.replace(v,map[v]);});
document.querySelectorAll('select option').forEach(o=>{const v=o.textContent.trim();if(map[v])o.textContent=map[v];});
const ids={v20ToolsTitle:['إدارة المشروع','Project Tools'],v20Save:['حفظ المشروع','Save Project'],v20Open:['فتح مشروع','Open Project'],v20Export:['تنزيل نسخة JSON','Export JSON'],v20Reset:['استعادة الإعدادات','Reset Settings'],v20CropTitle:['قص الصورة وضبطها','Crop & Position Image'],v20CropIntro:['اسحب الإطار لتحديد الجزء المطلوب، واسحب المقبض لتغيير حجمه.','Drag the frame to select the crop. Drag the corner to resize.'],v20RatioLabel:['نسبة القص','Crop Ratio'],v20ZoomLabel:['حجم إطار القص','Crop Frame Size'],v20CropHelp:['حرّك الإطار وعدّل حجمه قبل تطبيق القص. الصورة الأصلية لا تتغير.','Move and resize the crop frame before applying. The original stays unchanged.'],v20CropCancel:['إلغاء','Cancel'],v20CropFull:['استخدام الصورة كاملة','Use Full Image'],v20CropApply:['تطبيق وإضافة الصورة','Apply & Add Image']};
Object.keys(ids).forEach(id=>{if($(id))$(id).textContent=ids[id][l==='en'?1:0];});
const opts=l==='en'?['Free','Square 1:1','Portrait 4:5','Landscape 16:9','Full Image']:['حر','مربع 1:1','عمودي 4:5','أفقي 16:9','الصورة كاملة'];[...$('v20Ratio').options].forEach((o,i)=>o.textContent=opts[i]);
}
window.setLang=function(l){if(origLang)origLang(l);translate(l);localStorage.setItem('hamdy-motion-language',l);};
window.renderAt=function(t){if(origRender)origRender(t);if(typeof lang!=='undefined'&&lang==='ar'){const h=$('hudScene'),a=['01 / 08 · المقدمة','02 / 08 · الاسم','03 / 08 · الأعمال','04 / 08 · التقسيم','05 / 08 · النمو','06 / 08 · الأدوات','07 / 08 · الفريق','08 / 08 · الصورة'];if(h){const i=t<2.43?0:t<5.1?1:t<10.5?2:t<13.4?3:t<16.6?4:t<19.7?5:t<23.8?6:7;h.textContent=a[i];}}};
if(origToast)window.showToast=function(m){origToast((lang==='en'?tr:rev)[m]||m);};
// Image cropper with drag, resize, aspect presets and full-image option.
const modal=$('v20Crop'),cv=$('v20CropCanvas'),ctx=cv.getContext('2d'),stage=$('v20CropStage'),box=$('v20CropBox');let image=null,file=null,ir={},cr={},drag=null,ratio='free';
function place(){const sx=stage.clientWidth/cv.width,sy=cv.clientHeight/cv.height;box.style.left=cr.x*sx+'px';box.style.top=cr.y*sy+'px';box.style.width=cr.w*sx+'px';box.style.height=cr.h*sy+'px';}
function draw(){const scale=Math.min(cv.width/image.width,cv.height/image.height),w=image.width*scale,h=image.height*scale;ir={x:(cv.width-w)/2,y:(cv.height-h)/2,w:w,h:h};ctx.fillStyle='#020812';ctx.fillRect(0,0,cv.width,cv.height);ctx.drawImage(image,ir.x,ir.y,w,h);place();}
function fit(r){ratio=r;if(r==='full'){cr={...ir};place();return;}const mw=ir.w*.78,mh=ir.h*.78;if(r==='free'){cr.w=mw;cr.h=mh;}else{cr.w=Math.min(mw,mh*Number(r));cr.h=cr.w/Number(r);}cr.x=ir.x+(ir.w-cr.w)/2;cr.y=ir.y+(ir.h-cr.h)/2;place();}
function openCrop(f){if(!f||!f.type.startsWith('image/')){showToast(lang==='en'?'Choose an image file.':'اختر ملف صورة.');return;}if(f.size>20*1024*1024){showToast(lang==='en'?'Maximum image size is 20 MB.':'الحد الأقصى 20 ميجابايت.');return;}file=f;const u=URL.createObjectURL(f);image=new Image();image.onload=()=>{URL.revokeObjectURL(u);draw();fit('free');$('v20Ratio').value='free';modal.classList.add('open');document.body.style.overflow='hidden';};image.onerror=()=>showToast(lang==='en'?'Could not read image.':'تعذرت قراءة الصورة.');image.src=u;}
function pos(e){const r=stage.getBoundingClientRect();return{x:(e.clientX-r.left)*cv.width/r.width,y:(e.clientY-r.top)*cv.height/r.height};}
box.addEventListener('pointerdown',e=>{e.preventDefault();const p=pos(e);drag={size:e.target.id==='v20CropHandle',x:p.x,y:p.y,cr:{...cr}};box.setPointerCapture(e.pointerId);});
box.addEventListener('pointermove',e=>{if(!drag)return;const p=pos(e),dx=p.x-drag.x,dy=p.y-drag.y;if(!drag.size){cr.x=Math.max(ir.x,Math.min(ir.x+ir.w-cr.w,drag.cr.x+dx));cr.y=Math.max(ir.y,Math.min(ir.y+ir.h-cr.h,drag.cr.y+dy));}else{cr.w=Math.max(40,Math.min(ir.x+ir.w-drag.cr.x,drag.cr.w+dx));cr.h=ratio==='free'?Math.max(40,Math.min(ir.y+ir.h-drag.cr.y,drag.cr.h+dy)):cr.w/Number(ratio);if(cr.h>ir.y+ir.h-drag.cr.y){cr.h=ir.y+ir.h-drag.cr.y;if(ratio!=='free')cr.w=cr.h*Number(ratio);}}place();});
box.addEventListener('pointerup',()=>drag=null);box.addEventListener('pointercancel',()=>drag=null);
$('v20Ratio').addEventListener('change',e=>fit(e.target.value));
$('v20Zoom').addEventListener('input',e=>{if(ratio==='full')return;const f=Number(e.target.value)/78,cx=cr.x+cr.w/2,cy=cr.y+cr.h/2;cr.w=Math.min(ir.w*.98,cr.w/f);cr.h=ratio==='free'?Math.min(ir.h*.98,cr.h/f):cr.w/Number(ratio);cr.x=Math.max(ir.x,Math.min(ir.x+ir.w-cr.w,cx-cr.w/2));cr.y=Math.max(ir.y,Math.min(ir.y+ir.h-cr.h,cy-cr.h/2));place();});
function close(){modal.classList.remove('open');document.body.style.overflow='';image=null;file=null;}
function apply(full){if(!image||!file)return;if(full)cr={...ir};const sx=image.width/ir.w,sy=image.height/ir.h,x=(cr.x-ir.x)*sx,y=(cr.y-ir.y)*sy,w=cr.w*sx,h=cr.h*sy,scale=Math.min(1,1600/Math.max(w,h)),out=document.createElement('canvas');out.width=Math.max(1,Math.round(w*scale));out.height=Math.max(1,Math.round(h*scale));out.getContext('2d').drawImage(image,x,y,w,h,0,0,out.width,out.height);const data=out.toDataURL('image/jpeg',.9);customPhotoDataUrl=data;$('photoDot').classList.add('custom');$('photoStatusLbl').textContent=lang==='en'?'Custom image active':'صورة مخصصة مفعّلة';$('photoFileName').textContent=file.name;$('resetPhotoBtn').style.display='inline-flex';loadPortrait(data,true);if(!playing){t=26.8;renderAt(t);}close();showToast(lang==='en'?'Cropped image added ✓':'تم قص الصورة وإضافتها ✓');save();}
$('v20CropClose').addEventListener('click',close);$('v20CropCancel').addEventListener('click',close);$('v20CropApply').addEventListener('click',()=>apply(false));$('v20CropFull').addEventListener('click',()=>apply(true));window.addEventListener('keydown',e=>{if(e.key==='Escape'&&modal.classList.contains('open'))close();});
window.handlePhoto=openCrop;
$('dropzone').addEventListener('dragenter',e=>{e.preventDefault();$('dropzone').classList.add('drag-active');});$('dropzone').addEventListener('dragleave',()=>$('dropzone').classList.remove('drag-active'));$('dropzone').addEventListener('drop',()=>$('dropzone').classList.remove('drag-active'));
// Project persistence and portable JSON backup.
const ids=[...document.querySelectorAll('.tab-pane input,.tab-pane select,.tab-pane textarea')].map(e=>e.id).filter(Boolean);
function project(){const values={};ids.forEach(id=>{const e=$(id);if(e)values[id]=e.type==='checkbox'?e.checked:e.value;});return{format:'hamdy-motion-project',version:20,language:document.documentElement.lang||'ar',values,photo:customPhotoDataUrl||null,accent:$('inAccent').value,primary:$('inPrimary').value,shape:document.querySelector('.shape-btn.active')?.dataset.shape||'circle'};}
function save(){try{localStorage.setItem('hamdy-motion-project-v20',JSON.stringify(project()));$('v20SaveStatus').textContent=lang==='en'?'Saved ✓':'تم الحفظ ✓';}catch(e){$('v20SaveStatus').textContent=lang==='en'?'Storage full':'مساحة التخزين ممتلئة';}}
function restore(d){if(!d||d.format!=='hamdy-motion-project')throw Error('Invalid project');Object.keys(d.values||{}).forEach(id=>{const e=$(id);if(e){if(e.type==='checkbox')e.checked=!!d.values[id];else e.value=String(d.values[id]);}});if(d.accent){$('inAccent').value=d.accent;$('inAccent').dispatchEvent(new Event('input'));}if(d.primary){$('inPrimary').value=d.primary;$('inPrimary').dispatchEvent(new Event('input'));}if(d.photo){customPhotoDataUrl=d.photo;loadPortrait(d.photo,true);$('photoDot').classList.add('custom');$('resetPhotoBtn').style.display='inline-flex';}if(d.shape)document.querySelector('.shape-btn[data-shape="'+d.shape+'"]')?.click();if(d.language)setLang(d.language);ids.forEach(id=>$(id)?.dispatchEvent(new Event('input')));redrawPortrait();renderAt(t);}
$('v20Save').addEventListener('click',()=>{save();showToast(lang==='en'?'Project saved ✓':'تم حفظ المشروع ✓');});
$('v20Export').addEventListener('click',()=>{const b=new Blob([JSON.stringify(project(),null,2)],{type:'application/json'}),u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download='hamdy-motion-project.json';a.click();URL.revokeObjectURL(u);});
$('v20Open').addEventListener('click',()=>$('v20Import').click());
$('v20Import').addEventListener('change',async e=>{const f=e.target.files[0];if(!f)return;try{restore(JSON.parse(await f.text()));save();showToast(lang==='en'?'Project loaded ✓':'تم فتح المشروع ✓');}catch(x){showToast(lang==='en'?'Invalid project file':'ملف المشروع غير صالح');}e.target.value='';});
$('v20Reset').addEventListener('click',()=>{if(confirm(lang==='en'?'Restore template defaults?':'استعادة إعدادات القالب الأصلية؟')){localStorage.removeItem('hamdy-motion-project-v20');location.reload();}});
let timer;document.querySelectorAll('.tab-pane input,.tab-pane select,.tab-pane textarea').forEach(e=>e.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(save,500);}));
try{const saved=localStorage.getItem('hamdy-motion-project-v20');if(saved)restore(JSON.parse(saved));}catch(e){localStorage.removeItem('hamdy-motion-project-v20');}
const preferred=localStorage.getItem('hamdy-motion-language');setLang(preferred||document.documentElement.lang||'ar');
const speed=1.22;if(window.bgm)bgm.playbackRate=speed;$('playBtn').addEventListener('click',()=>setTimeout(()=>{$('playBtn').textContent=lang==='en'?(playing?'⏸ Pause':'▶ Play'):(playing?'⏸ إيقاف':'▶ تشغيل');if(window.bgm)bgm.playbackRate=speed;},0));
})();
</script>
"""
cut = addon.index('<script id="v20-script">')
markup, script = addon[:cut], addon[cut:]
s = s.replace('<section class="studio-grid">', markup + '\n<section class="studio-grid">', 1)
s = s.replace('</body>', script + '\n</body>', 1)
s = s.replace("t += Math.min(0.08, (ts - lastTs) / 1000);", "t += Math.min(0.08, (ts - lastTs) / 1000) * 1.22;", 1)
s = s.replace("const bouncePhase = (sceneElapsed / 0.72) % 1;", "const bouncePhase = (sceneElapsed / 0.58) % 1;", 1)
s = s.replace("dotY -= bounceArc * 38;", "dotY -= bounceArc * 50;", 1)
p.write_text(s, encoding='utf-8')


# V20.1: complete remaining translations and keep soundtrack speed aligned.
p = root/'index.html'
s = p.read_text(encoding='utf-8')
extra = r"""
<script id="v201-i18n">
(function(){
const $=id=>document.getElementById(id),prior=window.setLang;
const pairs={
'استوديو القالب V18':'Hamdy Motion Studio','العربية':'Arabic','products':'المنتجات','menus & posters':'قوائم الطعام والملصقات','Music · Campaigns':'موسيقى · حملات','Selected work':'أعمال مختارة','things I\'ve built':'ما بنيته','design → code':'التصميم ← البرمجة','Claude Code':'كلود كود','استعادة صورة حمدي':'Restore Default Portrait',
'الهوية والنص الافتتاحي':'Identity & Opening Text','النمو، الأدوات، والختام':'Growth, Tools & Closing',
'بطاقات الأعمال الأربع (المشهد الثالث)':'Four Work Cards (Scene 3)','البطاقة 1':'Card 1','البطاقة 2':'Card 2','البطاقة 3':'Card 3','البطاقة 4':'Card 4',
'مصفوفة الأنظمة (المشهد الرابع)':'Systems Matrix (Scene 4)','محتوى البطاقات المنقسمة (افصل بينها بفاصلة `،` أو `,`)':'Split Card Content (comma-separated)',
'نصوص مراحل البكسلات / المصفوفة (المشهد السابع)':'Pixel Matrix Text (Scene 7)','المرحلة 1':'Stage 1','المرحلة 2':'Stage 2','المرحلة 3':'Stage 3','المرحلة 4':'Stage 4',
'دقة البكسلات (':'Pixel Size (','تباين البورتريه (':'Portrait Contrast (',
'في نمط البكسلات، يُرسم كل بكسل بحجم يتناسب مع إضاءة الصورة وتباينها (تماماً مثل الفيديو المرجعي وفيديو V16) مع إزالة الخلفية الفاتحة تلقائياً عند رفع صورة بخلفية بيضاء، ودون قصّ أي جزء من الصورة.':'In halftone mode, dot size responds to image brightness and contrast. Bright backgrounds are softened automatically. The original image is never cropped unless you choose to crop it.',
'لوحات ألوان هويات بصرية باردة وعصرية':'Cool & Modern Brand Palettes','تخصيص الألوان يدوياً':'Manual Color Customization','شكل النقطة المتحركة داخل الفيديو (بدون شعارك)':'Motion Dot Shape (No Logo)',
'الصوت والمزامنة':'Audio & Sync','الإيقاع المرجعي (31.16s مزامن)':'Reference Rhythm (31.16s synced)','رفع صوتك الخاص (MP3 / WAV)':'Upload Your Audio (MP3 / WAV)','كتم الصوت':'Mute Audio',
'إظهار مؤشر نبض الصوت (Equalizer)':'Show Audio Equalizer','إظهار الشبكة المعمارية في المشاهد الفاتحة':'Show Grid in Light Scenes',
'سنوات في التصميم':'Years of Design','مصمم جرافيكي • هويات • 3D':'Graphic Designer • Branding • 3D','أدمج بين':'Combining',
'التصميم والتصوير والمونتاج':'Design, Photography & Editing','أنظمة بصرية قابلة للتوسع':'Scalable Visual Systems',
'التصميم والتصوير والمونتاج':'Design, Photography & Editing','أدمج بين':'Combining','سنوات في التصميم':'Years of Design','مصمم جرافيكي • هويات • 3D':'Graphic Designer • Branding • 3D','أنظمة بصرية قابلة للتوسع':'Scalable Visual Systems','مسيرتي الإبداعية':'My Creative Journey','تطور يتضاعف':'Growth Multiplied','شغف ودقة في كل تفصيلة':'Passion and precision in every detail',
'تطور مستمر عاماً بعد عام':'Continuous progress year after year','نقطة واحدة':'One Point','3+ سنوات في التصميم':'3+ Years in Design','حمدي يحيى':'Hamdy Yahya'
};
const rev={};Object.keys(pairs).forEach(k=>rev[pairs[k]]=k);
const defaults={
inHi:["Hi, I'm","مرحباً، أنا"],inName:["Hammad Mahmood","حمدي يحيى"],
inRole:["Product Designer · Design Director","مصمم جرافيكي • هويات • 3D"],
inYearsSub:["years of design","سنوات في التصميم"],
inS4Title:["Design, Photography & Editing","التصميم والتصوير والمونتاج"],
inTools:["Photoshop, Illustrator, 3D, Motion","فوتوشوب، إليستريتور، 3D، موشن"],
inSplitItems:["Logos, branding, 3D, editing, ads, motion graphics, product photography, social media, posters, UI, animation, art direction, packaging, typography","شعارات، هوية بصرية، 3D، مونتاج، إعلانات، موشن جرافيك، تصوير منتجات، سوشيال ميديا، بوسترات، واجهات UI، تحريك، إخراج فني، تغليف، تايبوجرافي، عروض، أنيميشن"]
};
function apply(l){
const map=l==='en'?pairs:rev,w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),nodes=[];while(w.nextNode())nodes.push(w.currentNode);
nodes.forEach(n=>{const v=n.nodeValue.trim();if(map[v])n.nodeValue=n.nodeValue.replace(v,map[v]);});
Object.keys(defaults).forEach(id=>{const e=$(id),d=defaults[id];if(e&&(e.value===d[0]||e.value===d[1]))e.value=d[l==='en'?0:1];});
const scene={'v-ysub':defaults.inYearsSub,'v-role':defaults.inRole,'v-s4title':defaults.inS4Title};
Object.keys(scene).forEach(id=>{const e=$(id),d=scene[id];if(e&&(e.textContent===d[0]||e.textContent===d[1]))e.textContent=d[l==='en'?0:1];});
const split=$('inSplitItems');if(split){const ar='شعارات، هوية بصرية، 3D، مونتاج، إعلانات، موشن جرافيك، تصوير منتجات، سوشيال ميديا، بوسترات، واجهات UI، تحريك، إخراج فني، تغليف، تايبوجرافي، عروض، أنيميشن';const en='Logos, branding, 3D, editing, ads, motion graphics, product photography, social media, posters, UI, animation, art direction, packaging, typography, presentations';if(split.value===ar||split.value===en)split.value=l==='en'?en:ar;}
if($('langAr'))$('langAr').textContent=l==='en'?'Arabic':'العربية';
if($('langEn'))$('langEn').textContent='English';
const play=$('playBtn');if(play)play.textContent=l==='en'?(playing?'⏸ Pause':'▶ Play'):(playing?'⏸ إيقاف':'▶ تشغيل');
}
window.setLang=function(l){if(prior)prior(l);apply(l);};
apply(document.documentElement.lang||'ar');
if(typeof bgm!=='undefined')bgm.playbackRate=1.22;
$('playBtn')?.addEventListener('click',()=>setTimeout(()=>{if(typeof bgm!=='undefined')bgm.playbackRate=1.22;},0));
$('inAudio')?.addEventListener('change',()=>{if(typeof bgm!=='undefined')bgm.playbackRate=1.22;});
$('inAudioFile')?.addEventListener('change',()=>{if(typeof bgm!=='undefined')bgm.playbackRate=1.22;});
})();
</script>
"""
s = s.replace('</body>', extra + '\n</body>', 1)
p.write_text(s, encoding='utf-8')

