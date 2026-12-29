"""Offline, read-only extraction of user-supplied Xingxu chart facts; no prediction."""
import argparse
from collections import Counter
import json
from pathlib import Path

BRANCHES=set('子丑寅卯辰巳午未申酉戌亥')
MAJORS={'紫微','天机','太阳','武曲','天同','廉贞','天府','太阴','贪狼','巨门','天相','天梁','七杀','破军'}
LAYERS={'natal','annual','decadal'}

def facts_of(doc, system):
    if not isinstance(doc, dict): raise ValueError('Input must be a JSON object')
    obj=doc.get('facts',doc)
    if not isinstance(obj,dict): raise ValueError('facts must be an object')
    if obj.get('method')=='synthesis' or 'systems' in obj:
        obj=obj.get('systems',{}).get(system,{})
    if not isinstance(obj,dict): raise ValueError('Selected system must be an object')
    return obj

def analyse(doc, view):
    system='ziwei' if view in ('ziwei','flights') else 'bazi' if view=='elements' else 'astrology'
    f=facts_of(doc,system)
    out={'view':view,'purpose':'field extraction only; not prediction','complete':False,'warnings':[]}
    if view=='ziwei':
        ps=f.get('palaces')
        if f.get('available') is False or not isinstance(ps,list):
            out['warnings'].append('No complete palace data available');return out
        branches=[p.get('branch') for p in ps if isinstance(p,dict)]
        stars=[s for p in ps if isinstance(p,dict) for s in (p.get('majorStars') or []) if isinstance(s,str)]
        valid_rows=all(isinstance(p,dict) and isinstance(p.get('majorStars'),list) and isinstance(p.get('stars'),list) for p in ps)
        out['complete']=len(ps)==12 and len(branches)==12 and set(branches)==BRANCHES and Counter(stars)==Counter({s:1 for s in MAJORS}) and valid_rows
        if not out['complete']: out['warnings'].append('Incomplete or inconsistent palace/major-star data; do not repair automatically')
        out['palaces']=[{k:p[k] for k in ('branch','name','majorStars','minorStars','stars','body') if k in p} for p in ps if isinstance(p,dict)]
        out['empty_major_branches']=[p['branch'] for p in ps if isinstance(p,dict) and p.get('majorStars')==[] and p.get('branch') in BRANCHES]
        out['missing_main_stars']=sorted(MAJORS-set(stars))
        out['layers']=[{k:x[k] for k in ('id','lifeBranch','palaceNamesByBranch') if k in x} for x in f.get('layers',[]) if isinstance(x,dict)]
    elif view=='flights':
        sets=f.get('flights')
        if not isinstance(sets,list) or not sets:
            out['warnings'].append('No routes supplied; no flights are calculated');return out
        out['layers']=[];valid=True;seen=set()
        for layer in sets:
            if not isinstance(layer,dict) or layer.get('layer') not in LAYERS:
                valid=False;out['warnings'].append('Unknown flight layer');continue
            lid=layer['layer']
            if lid in seen: valid=False;out['warnings'].append('Duplicate flight layer')
            seen.add(lid);routes=layer.get('routes');clean=[]
            if not isinstance(routes,list) or not routes: valid=False;routes=[]
            for r in routes:
                if not isinstance(r,dict): valid=False;continue
                complete=all(isinstance(r.get(k),str) and r[k] for k in ('origin','type','star','target'))
                if not complete: valid=False;out['warnings'].append('Missing route fields')
                clean.append({k:r[k] for k in ('origin','type','star','target','self','targetBranch') if k in r})
            out['layers'].append({'layer':lid,'routes':clean})
        out['provided_layers_valid']=valid and bool(out['layers'])
        out['complete']=valid and seen==LAYERS
        out['missing_layers']=sorted(LAYERS-seen)
        if out['missing_layers']: out['warnings'].append('Missing layers are left absent; no cross-layer fabrication')
    elif view=='elements':
        counts=f.get('visibleElementCounts');pillars=f.get('pillars',{})
        time_known=isinstance(pillars,dict) and isinstance(pillars.get('time'),str) and len(pillars['time'])==2
        if not isinstance(counts,dict): out['warnings'].append('No complete surface-element counts');return out
        safe={k:v for k,v in counts.items() if k in set('金木水火土')}
        numeric=len(safe)==5 and all(type(v) is int and 0<=v<=8 for v in safe.values())
        out['complete']=time_known and numeric and sum(safe.values())==8
        out['counts']=safe
        if not out['complete']: out['warnings'].append('Counts require five integer entries totalling eight and a known hour pillar')
        out['not_inferred']=['strength','favourable element','health','wealth','compatibility']
    elif view=='astrology':
        planets=f.get('planets')
        if not isinstance(planets,list) or not planets: out['warnings'].append('No planet data supplied');return out
        out['partial']=f.get('partial') is True
        keys=('name','possibleSigns') if out['partial'] else ('name','sign','signDegree','longitude')
        out['planets']=[{k:p[k] for k in keys if k in p} for p in planets if isinstance(p,dict)]
        if out['partial']:
            out['warnings'].append('Unknown time: candidates only; precise degrees and aspects are withheld')
            out['aspects']=[]
        else:
            out['aspects']=[{k:a[k] for k in ('first','second','name','angle','orb') if k in a} for a in f.get('aspects',[]) if isinstance(a,dict)]
            out['complete']=len(out['planets'])==len(planets) and all(all(k in p for k in ('name','sign','signDegree','longitude')) for p in out['planets'])
        out['not_supported']=['ascendant','houses','annual transits']
    else:
        raise ValueError('Unsupported view')
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('--view',choices=['ziwei','flights','elements','astrology'],required=True)
    args=parser.parse_args()
    if args.input.stat().st_size>2_000_000: parser.error('Input exceeds 2 MB')
    try:
        result=analyse(json.loads(args.input.read_text(encoding='utf-8')),args.view)
    except (ValueError,TypeError,KeyError) as exc: parser.error(str(exc))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
