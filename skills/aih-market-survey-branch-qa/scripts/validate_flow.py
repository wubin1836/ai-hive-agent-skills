"""Validate an explicit finite questionnaire graph; never contacts a survey service."""
import json
import sys
from pathlib import Path

def validate(data):
    errors=[]
    def err(code, **info): errors.append({'code':code, **info})
    if not isinstance(data,dict) or not isinstance(data.get('questions'),list):
        return {'status':'invalid','errors':[{'code':'schema'}]}
    questions=data['questions']
    if not 1<=len(questions)<=500:
        return {'status':'invalid','errors':[{'code':'question_count'}]}
    graph={}
    for q in questions:
        if not isinstance(q,dict) or not isinstance(q.get('id'),str) or not q['id'].strip() or q['id']=='END':
            err('invalid_id');continue
        key=q['id']
        if key in graph:
            err('duplicate_id',id=key);continue
        edges=q.get('next')
        if not isinstance(edges,list) or not edges or any(not isinstance(x,str) or not x for x in edges):
            err('invalid_next',id=key);continue
        if len(set(edges))!=len(edges):err('duplicate_edge',id=key)
        graph[key]=edges
    start=data.get('start')
    if not isinstance(start,str) or start not in graph:err('invalid_start')
    for key,edges in graph.items():
        for edge in edges:
            if edge!='END' and edge not in graph:err('missing_target',id=key,target=edge)
    if errors:return {'status':'invalid','errors':errors}
    reachable=set();todo=[start]
    while todo:
        node=todo.pop()
        if node=='END' or node in reachable:continue
        reachable.add(node);todo.extend(graph[node])
    for node in sorted(set(graph)-reachable):err('unreachable',id=node)
    # Iterative DFS: reject all cycles, even if another branch can reach END.
    color={}
    for root in graph:
        if color.get(root):continue
        stack=[(root,False)]
        while stack:
            node,done=stack.pop()
            if node=='END':continue
            if done:color[node]=2;continue
            if color.get(node)==2:continue
            if color.get(node)==1:
                err('cycle',id=node);continue
            color[node]=1;stack.append((node,True))
            for nxt in reversed(graph[node]):
                if nxt!='END' and color.get(nxt)==1:err('cycle',id=nxt)
                elif nxt!='END' and not color.get(nxt):stack.append((nxt,False))
    terminating={'END'}
    while True:
        prior=len(terminating)
        terminating.update(n for n,edges in graph.items() if any(e in terminating for e in edges))
        if len(terminating)==prior:break
    for node in sorted(set(graph)-terminating):err('no_end_path',id=node)
    return {'status':'invalid' if errors else 'structurally_valid','question_count':len(graph),
            'reachable_count':len(reachable),'errors':errors,
            'limitations':['Conditions, required-field semantics, wording and platform behavior are not validated.']}

def main():
    try:
        if len(sys.argv)!=2:raise ValueError('one input JSON required')
        data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
        result=validate(data)
    except (ValueError,OSError,UnicodeError):
        result={'status':'invalid','errors':[{'code':'input_read_or_json'}]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result['status']=='structurally_valid' else 2

if __name__=='__main__':sys.exit(main())
