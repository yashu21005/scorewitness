"""Runs the exams in tests/library_plan.md. Needs spacy, lingua-language-detector, the listed models and the PUD .conllu files in this folder.\nWrites right/wrong counts only, never text. Usage: python library_score.py tag de es ... | python library_score.py lingua"""
import sys,json,re
def sents(c):
    out=[];w=[];t=''
    for l in open(c+'.conllu',encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('# text ='):t=l[8:].strip()
        elif not l:
            if w:out.append((t,w));w=[]
        elif l[0]!='#':
            f=l.split('\t')
            if f[0].isdigit():w.append((f[1],f[3],f[4]))
    return out
k=sys.argv[1]
if k=='lingua':
    from lingua import LanguageDetectorBuilder as B
    det=B.from_all_languages().build();res={}
    for c in 'de es fi fr it pl pt ru sv en hi ar cs id is tr ja ko zh th'.split():
        r=[]
        for t,_ in sents(c):
            g=det.detect_language_of(t);r.append(int(g is not None and g.iso_code_639_1.name.lower()==c))
        res[c]=r
    json.dump(res,open('r_lingua.json','w'));print('lingua done')
else:
    import spacy
    from spacy.tokens import Doc
    for c in sys.argv[2:]:
        n=spacy.load(c+('_core_web_sm' if c=='en' else '_core_news_sm'),exclude=['ner','lemmatizer','parser','senter']);S=sents(c)
        D=n.pipe(Doc(n.vocab,words=[x[0] for x in w]) for _,w in S)
        r=[];g={}
        for (t,w),d in zip(S,D):
            a=[(x[2] if c=='en' else x[1]) for x in w];p=[(q.tag_ if c=='en' else q.pos_) for q in d];r.append([sum(i==j for i,j in zip(a,p)),len(a)])
            for i,j in zip(a,p):
                if i!=j:g[i+'>'+j]=g.get(i+'>'+j,0)+1
        json.dump({'r':r,'top':sorted(g.items(),key=lambda z:-z[1])[:5]},open(f'r_{c}.json','w'));print(c,sum(x[0] for x in r)/sum(x[1] for x in r),sum(x[1] for x in r),sorted(g.items(),key=lambda z:-z[1])[:3])
