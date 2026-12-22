from pathlib import Path
def apply(s):
 a='@media(max-width:370px){.viewer .lvbar .timeline'
 assert s.count(a)==1
 return s.replace(a,'@media(max-width:389px){.viewer .lvbar .timeline').replace('.viewer .lvbar #rewind{order:0}', '''.viewer .lvbar #rewind{order:-1}
 .viewer .lvbar #play,.viewer .lvbar:has(#openReport:not([hidden])) #play{width:100%;min-width:84px;font-size:13px;gap:6px}
 .viewer .lvbar .timeline{width:100%;min-width:0}
 .viewer .lvbar #quietRun{grid-column:4}
 .viewer .lvbar #openReport{padding-inline:12px}''')
if __name__=='__main__':Path('candidate.html').write_text(apply(Path('before.html').read_text()))
