#!/usr/bin/env python3
"""Apply only the scenario board to an authorized Doppler HTML copy."""
import argparse
import hashlib
import re
from pathlib import Path

LABEL='<p class="lab">구급차 출발 차선</p>'
AFTER='\n    </div>\n    <div class="field row"><p class="lab">구급차 속도'
STYLE='</style><script>new MutationObserver'
M='/* compact-scenario-board */'
OLD_IDS=['crossL','crossR','opp3','opp2','oncoming','pass','approach','passR','over']
NEW_IDS=['opp3','opp2','oncoming','crossL','crossR','over','pass','approach','passR']
ICONS={
 'down':'M8 2.8v10.1m-4.1-4.1L8 12.9l4.1-4.1',
 'up':'M8 13.2V3.1m-4.1 4.1L8 3.1l4.1 4.1',
 'junction':'M8 13.5v-6m-5.7-.2h11.4M4.5 5.1l-2.2 2.2 2.2 2.2m7-4.4 2.2 2.2-2.2 2.2',
 'bridge':'M2 5.2h12M2 8.4h12M4.8 8.4V13m6.4-4.6V13'
}
def icon(k):
    return ('<svg aria-hidden="true" viewBox="0 0 16 16" width="16" height="16" fill="none" '
            'stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round"><path d="'+ICONS[k]+'"/></svg>')
def btn(key, text, name, own=False):
    return ('<button type="button" class="rb-choice" data-s="'+key+'" aria-pressed="'+('true' if key=='pass' else 'false')+
            '" aria-label="'+name+'"><span>'+text+'</span>'+('<small aria-hidden="true">내 차</small>' if own else '')+'</button>')
def row(key, heading, details, controls, n):
    return ('  <div class="rb-row" role="group" aria-labelledby="rb-'+key+'">\n'
            '    <div class="rb-label">'+icon(key)+'<div><strong id="rb-'+key+'">'+heading+
            '</strong><small>'+details+'</small></div></div>\n'
            '    <div class="rb-choices rb-choices--'+str(n)+'">'+''.join(controls)+'</div>\n'
            '  </div>\n')
def build_html(caption):
    return ('<p class="lab" id="scenarioBoardLabel">구급차 출발 위치</p>\n'
            '<div class="routeBoard" role="group" aria-labelledby="scenarioBoardLabel">\n'
            +row('down','반대 방향','앞에서 와요',[
              btn('opp3','3차선','반대 방향 3차선'),btn('opp2','2차선','반대 방향 2차선'),btn('oncoming','1차선','반대 방향 1차선')],3)
            +row('junction','교차로','옆길에서 와요',[
              btn('crossL','왼쪽 길','교차로 왼쪽 옆길'),btn('crossR','오른쪽 길','교차로 오른쪽 옆길')],2)
            +row('bridge','고가도로','머리 위 통과',[
              btn('over','7m 위 도로','고가도로, 내 차 머리 위로 지나가요')],1)
            +row('up','내 방향','뒤에서 와요',[
              btn('pass','1차선','내 방향 1차선'),btn('approach','2차선','내 방향 2차선, 내 차와 같은 차선',True),btn('passR','3차선','내 방향 3차선')],3)
            +'  <div class="rb-feedback"><p class="note" id="laneTxt" aria-live="polite">'+caption+'</p></div>\n</div>')
CSS=r"""
/* compact-scenario-board */
.routeBoard{
 --rb-bg:#f5f7fb;--rb-text:#183047;--rb-secondary:#486075;--rb-line:#dde6ef;
 --rb-active:#e4efff;--rb-active-text:#15488a;--rb-active-line:#6f98ce;
 container-type:inline-size;min-inline-size:0;width:100%;
 border:1px solid var(--rb-line);border-radius:16px;background:var(--rb-bg);
}
.routeBoard .rb-row{
 display:grid;grid-template-columns:minmax(0,min(35%,118px)) minmax(0,1fr);
 align-items:center;gap:8px;margin-inline:9px;padding:6px 0;
}
.routeBoard .rb-row+.rb-row{border-block-start:1px solid var(--rb-line)}
.routeBoard .rb-label{display:flex;min-inline-size:0;align-items:center;gap:5px}
.routeBoard .rb-label>svg{flex:none;color:#49688a}
.routeBoard .rb-label>div{min-inline-size:0}
.routeBoard .rb-label strong{display:block;color:var(--rb-text);font-size:.875rem;font-weight:760;line-height:1.18;word-break:keep-all}
.routeBoard .rb-label small{display:block;color:var(--rb-secondary);font-size:.75rem;font-weight:560;line-height:1.3;margin-block-start:3px;word-break:keep-all}
.routeBoard .rb-choices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;min-inline-size:0}
.routeBoard .rb-choices--2{grid-template-columns:repeat(2,minmax(0,1fr))}
.routeBoard .rb-choices--1{grid-template-columns:minmax(0,1fr)}
.routeBoard button.rb-choice{
 display:flex;min-inline-size:0;min-block-size:44px;padding:5px 2px;
 flex-direction:column;justify-content:center;align-items:center;gap:2px;
 border:1px solid var(--rb-line);border-radius:9px;background:#fff;color:var(--rb-text);
 font-size:.875rem;font-weight:680;line-height:1.15;letter-spacing:-.02em;
 text-align:center;white-space:normal;word-break:keep-all;overflow-wrap:normal;
}
.routeBoard button.rb-choice small{color:#375b7a;font-size:.75rem;font-weight:590;line-height:1}
.routeBoard button.rb-choice:hover{background:#edf3fb;border-color:#abbed4}
.routeBoard button.rb-choice[aria-pressed=true]{
 background:var(--rb-active);border-color:var(--rb-active-line);color:var(--rb-active-text);
 box-shadow:inset 0 0 0 1px var(--rb-active-line);font-weight:800;
}
.routeBoard button.rb-choice[aria-pressed=true] small{color:var(--rb-active-text)}
.routeBoard button.rb-choice:focus-visible{outline:2px solid #174f9a;outline-offset:1px;position:relative;z-index:1}
.routeBoard .rb-feedback{padding:7px 10px 9px;border-block-start:1px solid var(--rb-line);min-block-size:40px}
.routeBoard #laneTxt{margin:0;color:var(--rb-secondary);font-size:.8125rem;line-height:1.4;word-break:keep-all;overflow-wrap:anywhere}
@container (max-width:300px){
 .routeBoard .rb-label>svg{display:none}
 .routeBoard .rb-feedback{min-block-size:49px}
 .routeBoard .rb-row{grid-template-columns:minmax(0,min(32%,84px)) minmax(0,1fr);gap:7px}
}
@container (max-width:232px){
 .routeBoard .rb-row{grid-template-columns:minmax(0,min(33%,70px)) minmax(0,1fr);margin-inline:6px;gap:5px}
 .routeBoard .rb-choices{gap:4px}
 .routeBoard button.rb-choice{font-size:.8125rem;overflow-wrap:anywhere}
}
@media (forced-colors:active){
 .routeBoard button.rb-choice[aria-pressed=true]{color:HighlightText;background:Highlight;border-color:Highlight;forced-color-adjust:none}
 .routeBoard button.rb-choice[aria-pressed=true] small{color:HighlightText}
}
"""
def patch(src):
    assert src.count(LABEL)==1 and src.count(STYLE)==1
    assert M not in src
    a=src.index(LABEL);b=src.index(AFTER,a)
    old=src[a:b]
    assert re.findall(r'data-s="([^"]+)"',old)==OLD_IDS
    captions=re.findall(r'<p class="note" id="laneTxt" aria-live="polite">([^<]+)</p>',old)
    assert len(captions)==1 and old.rstrip().endswith('</p></div>')
    new=build_html(captions[0])
    assert re.findall(r'data-s="([^"]+)"',new)==NEW_IDS
    assert new.count('aria-pressed="true"')==1
    out=(src[:a]+new+src[b:]).replace(STYLE,CSS+STYLE,1)
    assert out.replace(CSS+STYLE,STYLE,1).replace(new,old,1)==src
    return out
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args()
    assert args.source.resolve()!=args.output.resolve(),'Never overwrite source'
    original=args.source.read_bytes()
    out=patch(original.decode()).encode()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_bytes(out)
    print('base',hashlib.sha256(original).hexdigest())
    print('patch',hashlib.sha256(out).hexdigest(),len(out)-len(original),'bytes')

