"""Generate the companion text after Tectonic with --keep-intermediates."""
import os,re,subprocess,shutil
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]/'paper')
pandoc=shutil.which('pandoc')
if not pandoc:
    from pypandoc import get_pandoc_path
    pandoc=get_pandoc_path()
src=Path('main.tex').read_text(encoding='utf8')
title=' '.join(re.search(r'\\bfseries (.*?)\}\n\\author',src,re.S)[1].replace(r'\\[3pt]',' ').replace(r'\\',' ').split())
abstract=src.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0].strip()
cmd=[pandoc,'-f','latex','-t','gfm+tex_math_dollars','--wrap=none']
body=subprocess.check_output(cmd+['--citeproc','--bibliography=references.bib','--metadata','reference-section-title=References','main.tex']).decode().replace('\r','')
head=subprocess.check_output(cmd,input=abstract.encode()).decode().replace('\r','')
refs=dict(re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}',Path('main.aux').read_text(encoding='utf8')))
body=re.sub('<a href="#([^"]+)" data-reference-type="[^"]+" .*?</a>',lambda m:refs[m[1]],body)
body=re.sub(r'<figure id="([^"]+)".*?<embed src="(.*?)\.pdf".*?<figcaption>(.*?)</figcaption>\s*</figure>',
    lambda m:'![Figure '+refs[m[1]]+']('+m[2]+'.png)\n\n*Figure '+refs[m[1]]+'. '+m[3]+'*',body,flags=re.S)
body=re.sub(r'<div id="(tab:[^"]+)">',lambda m:'**Table '+refs[m[1]]+'**',body).replace('</div>','')
body=re.sub(r'<(?:div|span) [^>]*>|</span>','',body)
body=re.sub(r'\\label\{.*?\}','',body)
numbers=iter(range(1,13))
body=re.sub(r'\\begin\{equation\}(.+?)\\end\{equation\}',lambda m:m[1].strip()+r' \tag{'+str(next(numbers))+'}',body,flags=re.S)
body=body.replace('**Keywords**','**Keywords**  ').replace('**JEL**','**JEL**  ')
body=body.replace('# Estimation details','# Appendix A. Estimation details').replace('# Calendar inference','# Appendix B. Calendar inference')
# Mirror the numbered sections referenced in the text.
levels=iter(range(1,10))
body=re.sub(r'^# (.+)$',lambda m:'# '+str(next(levels))+'. '+m[1] if m[1] in ('Introduction','Institutional background and prior evidence','Data and measurement','Information and temporal design','Methodology and hypothesis','Empirical results','Prespecified robustness analyses','Post-test diagnostics of selection','Limitations and conclusion') else m[0],body,flags=re.M)
body=re.sub(r'^#',r'##',body,flags=re.M)
text='# '+title+'\n\n**Satyam** · Undergraduate student, IIIT Delhi · [ORCID 0009-0004-4487-3564](https://orcid.org/0009-0004-4487-3564)\n\nRevised draft · AuctionLens v1.0.0 · December 2026\n\n## Abstract\n\n'+head+'\n'+body
assert text.count('![Figure')==12 and text.count('**Table ')==8 and text.count(r'\tag{')==12
Path('paper.md').write_bytes(re.sub('\n{3,}','\n\n',text).rstrip().encode()+b'\n')
