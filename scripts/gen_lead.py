# Pages for principals and staff. Run by gen_site.py (exec, shares its globals: page, E, ITEMS, AB, SK, CORE, LEVELS ...).
#   glossary.html        מילון מונחים
#   lead.html            hub: למנהלים ולצוותים
LEAD_STY = '--fam:#29275E;--fam-d:#29275E;--fam-l:#ECEBF5'

def load_mod(path):
    spec = importlib.util.spec_from_file_location('m_' + os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def lead_hero(eyebrow, title, lead, crumbs=True):
    cr = '<p class="crumbs"><a href="lead.html">למנהלים ולצוותים</a> › %s</p>' % E(title) if crumbs else ''
    return ('<section class="fam-hero" style="%s"><div class="wrap">%s<p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p></div></section>'
            % (LEAD_STY, cr, E(eyebrow), E(title), lead))

LEAD_NOTE = ('<p class="muted small">הרמות, הצעדים והיעדים הם הצעה של מרכז הל"ה למיומנויות, ואינם ניסוח של משרד החינוך. '
             'המתודולוגיה מבוססת על "למידה מבוססת מיומנויות: ארגז כלים למורה ולמנהל/ת", מרכז פואנטה, 2021.</p>')

LEAD_CSS = '''
.gl-pair{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:1rem 0}
.gl-pair div{border-radius:var(--radius);padding:1rem 1.2rem;background:var(--bg)}
.gl-pair b{display:block;font-family:"Secular One",sans-serif;font-weight:400;font-size:1.35rem;color:var(--navy)}
.gl-pair .gl-step{background:#FDEBE8}
.gl-list{display:flex;flex-direction:column;gap:1rem;margin:0;padding:0}
.gl{border:1px solid var(--line);border-inline-start:6px solid var(--navy);border-radius:var(--radius);padding:1rem 1.3rem;background:#fff;scroll-margin-top:140px}
.gl dt{font-family:"Secular One",sans-serif;font-size:1.4rem;color:var(--navy)}
.gl .gl-short{font-weight:700;margin:.2rem 0 .4rem}
.gl p{margin:.3rem 0}
.gl .gl-ex{background:var(--bg);border-radius:10px;padding:.5rem .8rem}
.gl .gl-where{font-size:.92rem}
.gl-toc{display:flex;flex-wrap:wrap;gap:.5rem;list-style:none;padding:0;margin:1rem 0}
.gl-toc a{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:.25rem .9rem;text-decoration:none;color:var(--navy);font-weight:700}
.gl-toc a:hover{background:var(--bg)}
.lead-grid .core-card b{font-size:1.3rem}
@media (max-width:820px){.gl-pair{grid-template-columns:1fr}}
'''
LEAD_CSS_MARK = '/* === lead pages (gen_lead) === */'
_css = open('styles.css', encoding='utf-8').read()
if LEAD_CSS_MARK in _css: _css = _css[:_css.index(LEAD_CSS_MARK)]
LEAD_PARTS = {}   # name -> css, filled by each section below
LEAD_TOOLS = []   # (href, title, text) for the hub

# ---------- glossary ----------
GL = load_mod(os.path.join(R, 'data', 'glossary.py')).TERMS
gl_items = ''
for g in GL:
    where = ' · '.join('<a href="%s">%s</a>' % (h, E(t)) for h, t in g['where'])
    gl_items += ('<div class="gl" id="%s"><dt>%s</dt><dd><p class="gl-short">%s</p><p>%s</p>'
                 '<p class="gl-ex"><b>דוגמה:</b> %s</p><p class="gl-where muted">באתר: %s</p></dd></div>') % (
        g['id'], E(g['term']), E(g['short']), E(g['long']), E(g['ex']), where)
gl_body = (lead_hero('מילון מונחים', 'מילון מונחים', 'שש מילים שכל הצוות משתמש בהן באותה משמעות: באתר, במליאת המנהלים, בחדר המורים ובתעודה.')
    + '<div style="%s"><section class="wrap block"><h2>רמה וצעד</h2>'
      '<div class="gl-pair"><div><b>רמה = איפה אני</b>מתחיל, מתפתח, מיומן, מוביל. תמונת מצב של התלמיד ביכולת אחת.</div>'
      '<div class="gl-step"><b>צעד = איך מתקדמים</b>צעד קטן ומדיד מרמה לרמה הבאה, עם פעילות מוכנה בכיתה.</div></div>'
      '<ul class="gl-toc">%s</ul><dl class="gl-list">%s</dl></section>'
      '<section class="wrap block">%s</section></div>') % (
        LEAD_STY, ''.join('<li><a href="#%s">%s</a></li>' % (g['id'], E(g['term'])) for g in GL), gl_items, LEAD_NOTE)
page('glossary.html', 'מילון מונחים | מרכז הל"ה למיומנויות',
     'מילון מונחים קצר: מיומנות, יכולת, רמה, צעד, אשכול, הערכה מעצבת.', gl_body)
LEAD_TOOLS.append(('glossary.html', 'מילון מונחים', 'מיומנות, יכולת, רמה, צעד, אשכול, הערכה מעצבת: שפה אחת לכל הצוות.'))

# ---------- more sections are added here (statements, calibration, bagrut, staff meetings) ----------
for _f in ['gen_lead_statements.py', 'gen_lead_calib.py', 'gen_lead_bagrut.py', 'gen_lead_staff.py']:
    if os.path.exists(os.path.join(HERE, _f)):
        exec(open(os.path.join(HERE, _f), encoding='utf-8').read())

# ---------- hub ----------
cards = ''.join('<li><a class="core-card" href="%s" style="%s"><b>%s</b><span>%s</span></a></li>' % (h, LEAD_STY, E(t), E(x)) for h, t, x in LEAD_TOOLS)
hub = (lead_hero('מרכז הל"ה למיומנויות · תשפ"ז', 'למנהלים ולצוותים',
                 'כלים להובלת מיומנויות בבית הספר, בשפה של מליאת המנהלים העירונית: צעדים קטנים ומדידים, הערכה מעצבת ו"תעודה מדברת".', crumbs=False)
       + '<section class="wrap block"><ul class="core-grid lead-grid">%s</ul></section><section class="wrap block">%s</section>') % (cards, LEAD_NOTE)
page('lead.html', 'למנהלים ולצוותים | מרכז הל"ה למיומנויות',
     'כלים למנהלים ולצוותים: מילון מונחים, בנק היגדים לתעודה מדברת, דוגמאות לכל רמה, מענה לעל-יסודי וערכות לישיבת צוות.', hub)

open('styles.css', 'w', encoding='utf-8').write(_css + LEAD_CSS_MARK + LEAD_CSS + ''.join(LEAD_PARTS.values()))
