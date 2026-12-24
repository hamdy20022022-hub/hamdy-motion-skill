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
