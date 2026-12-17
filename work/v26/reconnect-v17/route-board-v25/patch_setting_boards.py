#!/usr/bin/env python3
"""Wrap only the emergency and/or road environment settings in matching boards."""
import argparse
import hashlib
from pathlib import Path

START='<div class="field row"><p class="lab">'
STOP='</div>'
STYLE='</style><script>new MutationObserver'
MARK='/* compact-settings-boards */'
# The VT control is inserted after its existing siren sibling by unchanged
# app JS; keeping the original row and its parent makes it land inside the board.
BOUNDARIES={
 'emergency':('구급차 속도<span class="unit">km/h</span></p>',
              '<input type="checkbox" id="optTraffic" hidden checked>',
              '긴급차량 설정',('data-o="ev:','data-o="siren:')),
 'environment':('방음벽 여부</p>',None,'도로 환경 설정',('data-wall="','data-env="')),
}
ROAD_HELP='<p class="help">터널은 벽과 천장이 소리를 되돌려 울림이 길어져요. 트럭은 바로 옆 차선에서 사이렌을 가리고 엔진 소리를 내요.</p></div>'
CSS="""
/* compact-settings-boards */
.setupBoard{
 --sb-bg:#f5f7fb;--sb-text:#183047;--sb-hint:#486075;--sb-line:#dde6ef;
 --sb-active:#e4efff;--sb-active-text:#15488a;--sb-active-line:#6f98ce;
 container-type:inline-size;min-inline-size:0;width:100%;
 border:1px solid var(--sb-line);border-radius:16px;background:var(--sb-bg);
}
.setupBoard .sb-title{
 margin:0;padding:10px 11px 9px;border-block-end:1px solid var(--sb-line);
 color:var(--sb-text);font-size:.9375rem;font-weight:760;line-height:1.25;
}
.dashboardWrap>.sec .setupBoard>.field.row{
 display:grid;grid-template-columns:minmax(0,min(29%,91px)) minmax(0,1fr);
 align-items:center;gap:4px 7px;margin:0 9px;padding:7px 0;
}
.dashboardWrap>.sec .setupBoard>.field.row + .field.row{border-block-start:1px solid var(--sb-line);margin-top:0}
.dashboardWrap>.sec .setupBoard>.field.row>.lab{
 color:var(--sb-text);font-size:.875rem;font-weight:720;line-height:1.25;word-break:keep-all
}
.dashboardWrap section[aria-labelledby=setH] .setupBoard>.field.row>.lab .unit{
 display:block;margin:3px 0 0;color:var(--sb-hint);font-size:.75rem;line-height:1;font-weight:560
}
.dashboardWrap>.sec .setupBoard>.field.row>.seg{
 display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);grid-template-columns:none;
 min-inline-size:0;gap:5px;padding:0;border-radius:0;background:none;
}
.dashboardWrap>.sec .setupBoard>.field.row>.seg>button{
 min-inline-size:0;min-block-size:44px;padding:5px 2px;border:1px solid var(--sb-line);
 border-radius:9px;background:#fff;color:var(--sb-text);font-size:.875rem;font-weight:670;
 letter-spacing:-.025em;line-height:1.15;white-space:normal;word-break:keep-all;overflow-wrap:normal;
}
.dashboardWrap>.sec .setupBoard>.field.row>.seg>button:hover{background:#edf3fb;border-color:#abbed4}
.dashboardWrap>.sec .setupBoard>.field.row>.seg>button[aria-pressed=true]{
 color:var(--sb-active-text);background:var(--sb-active);border-color:var(--sb-active-line);font-weight:800;
 box-shadow:inset 0 0 0 1px var(--sb-active-line);
}
.dashboardWrap>.sec .setupBoard>.field.row>.seg>button:focus-visible{position:relative;z-index:1;outline:2px solid #174f9a;outline-offset:1px}
.dashboardWrap>.sec .setupBoard>.field.row>.help{
 grid-column:1/-1;color:var(--sb-hint);font-size:.75rem;line-height:1.35;margin:0;
 word-break:keep-all;overflow-wrap:anywhere;
}
@container (max-width:275px){
 .dashboardWrap>.sec .setupBoard>.field.row{grid-template-columns:minmax(0,1fr)}
 .dashboardWrap section[aria-labelledby=setH] .setupBoard>.field.row>.lab .unit{display:inline;margin:0 0 0 4px}
}
@media (max-width:1059px){
 .dashboardWrap section[aria-labelledby=setH] .cols>.card:first-child>.field+.setupBoard,
 .dashboardWrap section[aria-labelledby=setH] .cols>.card:first-child>.setupBoard+input[hidden]+.setupBoard{margin-block-start:10px}
}
@media (min-width:1060px){
 .dashboardWrap section[aria-labelledby=setH] .cols>.card:first-child>.setupBoard{grid-column:2;min-inline-size:0}
 .dashboardWrap section[aria-labelledby=setH] .cols>.card:first-child:has(>.setupBoard[data-setup-board=emergency]):has(>.setupBoard[data-setup-board=environment])>.field:not(.row){grid-row:2/span 2}
}
@media (forced-colors:active){
 .dashboardWrap>.sec .setupBoard>.field.row>.seg>button[aria-pressed=true]{
   color:HighlightText;background:Highlight;border-color:Highlight;forced-color-adjust:none;
 }
}
"""
def patch(src, selected):
    updated=src
    for name in selected:
        label,end,title,keys=BOUNDARIES[name]
        mark=START+label
        assert updated.count(mark)==1
        assert f'data-setup-board="{name}"' not in updated
        a=updated.index(mark)
        if end:
            b=updated.index(end,a)
            # whitespace before the following sibling doesn't belong to this board
            while updated[b-1].isspace(): b-=1
        else:
            assert updated.count(ROAD_HELP)==1
            b=updated.index(ROAD_HELP,a)+len(ROAD_HELP)
        old=updated[a:b]
        assert old.rstrip().endswith(STOP)
        assert old.count(START)==2
        assert all(k in old for k in keys)
        assert not any(k in old for k in ('data-s="horn"','data-s="noise"','data-o="my:','id="optTraffic"'))
        if name=='emergency':
            assert 'sir.closest(\'.field\')' in src and 'f.parentNode.insertBefore(row, f.nextSibling);' in src
        header=(f'<div class="setupBoard" data-setup-board="{name}" role="group" aria-labelledby="setup-{name}-label">\n'
                f'      <p class="sb-title" id="setup-{name}-label">{title}</p>\n      ')
        new=header+old+'\n    </div>'
        pre=updated
        updated=pre[:a]+new+pre[b:]
        assert updated.replace(new,old,1)==pre
    if MARK not in updated:
        assert updated.count(STYLE)==1
        updated=updated.replace(STYLE,CSS+STYLE,1)
    # Both patched slices were outside script, and the JS injection is unchanged.
    return updated
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('which',choices=['emergency','environment','both'])
    parser.add_argument('source',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args()
    assert args.source.resolve()!=args.output.resolve(),'Never overwrite source'
    original=args.source.read_bytes()
    selected=list(BOUNDARIES) if args.which=='both' else [args.which]
    out=patch(original.decode(),selected).encode()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_bytes(out)
    print('base',hashlib.sha256(original).hexdigest())
    print('patch',hashlib.sha256(out).hexdigest(),len(out)-len(original),'bytes')

