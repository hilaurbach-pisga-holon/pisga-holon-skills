# מחשב המסלול מוסתר מהאתר (20.12.2026): route.html נשאר בריפו לשימוש בהמשך,
# אבל אף עמוד לא מקשר אליו. הסקריפט מסיר את כל הקישורים. gen_site.py מריץ אותו בסוף.
# שימוש: python3 scripts/hide_route.py -w   (בלי -w: רק מציג מה נשאר)
import re,glob,sys
PATS=[
 (r' · <a href="route\.html">מחשב המסלול</a>',''),
 (r'<li><a href="route\.html">מחשב המסלול</a></li>',''),
 (r'<a class="btn" href="route\.html#[\w.]+">פתיחה במחשב המסלול</a> ?',''),
 (r'<p class="cta-row"><a class="btn ghost" href="route\.html#[\w.]+">לבניית מסלול במחשב המסלול</a></p>',''),
 (r' ?<p class="find"><a href="route\.html#[\w.]+">פתיחה במחשב המסלול</a></p>',''),
 (r'<a class="btn ghost" href="route\.html">מחשב המסלול</a>',''),
 (r' <a href="route\.html">מחשב המסלול</a> עוזר לבנות את הרצף\.',''),
]
def run(write=True, root='.'):
    import os; os.chdir(root)
    for f in sorted(glob.glob('*.html')):
        if f=='route.html':continue
        s=open(f,encoding='utf-8').read();o=s
        for p,r in PATS:s=re.sub(p,r,s)
        for m in re.finditer(r'route\.html|מחשב המסלול|מחשב מסלול',s):
            print(f,'|',s[max(0,m.start()-150):m.end()+100].replace('\n',' '))
        if write and s!=o:open(f,'w',encoding='utf-8').write(s)

if __name__=='__main__':
    run('-w' in sys.argv)
