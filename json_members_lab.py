"""Bounded local JSON member disagreement exercise. No external IO."""
import json

def execute(fixed, document, state):
    class Members(list): pass
    try: pairs = json.loads(document, object_pairs_hook=Members)
    except (ValueError, RecursionError):
        return dict(status=422, data={'accepted':False}, error_code='invalid_document', impact=False, protected=False, legitimate=False)
    valid = isinstance(pairs, Members) and pairs and len(pairs)<=8 and all(k=='mode' and isinstance(v,str) and v in {'preview','commit'} for k,v in pairs)
    if not valid:
        return dict(status=422, data={'accepted':False}, error_code='invalid_schema', impact=False, protected=False, legitimate=False)
    duplicate = len(pairs)>1
    if fixed and duplicate:
        return dict(status=422, data={'accepted':False,'revision':state.get('revision',0)}, error_code='duplicate_member', impact=False, protected=True, legitimate=False)
    first = pairs[0][1]; consumed = dict(pairs)['mode']
    accepted = first=='preview'
    applied = accepted and consumed=='commit'
    if applied: state['revision']=state.get('revision',0)+1
    return dict(status=200 if accepted else 403,
                data={'accepted':accepted,'validator_mode':first,'consumer_mode':consumed,'operation_applied':applied,'revision':state.get('revision',0),
                      'model':'real JSON member parsing; synthetic in-memory operation only'},
                **({} if accepted else {'error_code':'preview_only'}),
                impact=applied, protected=False, legitimate=fixed and accepted and not applied)
