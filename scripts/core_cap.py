# יכולת ליבה -> יכולת ליבה (כמו במסמך משרד החינוך)
import re,sys,os
PAT=re.compile(r'(^|[^\u05D0-\u05EA])([ובלמשכ]{0,2})תת(י?)[- ](ה?)מיומנו(ת|יות)(?![\u05D0-\u05EA])')
def fix(s):
    def r(m):
        pre,pfx,_,the,num=m.groups()
        base='יכולת' if num=='ת' else 'יכולות'
        return pre+pfx+base+(' הליבה' if the else ' ליבה')
    return PAT.sub(r,s)
if __name__=='__main__':
    root=sys.argv[1];tot=0;files=0
    for dp,dn,fn in os.walk(root):
        if '.git' in dp or '__pycache__' in dp:continue
        for f in fn:
            if not f.endswith(('.html','.md','.py','.js','.json','.txt','.csv')):continue
            p=os.path.join(dp,f)
            try:s=open(p,encoding='utf-8').read()
            except:continue
            n=len(PAT.findall(s))
            if n:
                open(p,'w',encoding='utf-8').write(fix(s));tot+=n;files+=1
    print(files,'files',tot,'replacements')
