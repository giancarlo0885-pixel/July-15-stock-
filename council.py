from dataclasses import asdict
from .specialists import all_votes
def deliberate(symbol,snapshot,news):
 v=all_votes(symbol,snapshot,news); score=sum(x.score*x.confidence*x.relevance for x in v)/(sum(x.confidence*x.relevance for x in v) or 1); risk=next(x for x in v if x.specialist=='Risk Specialist'); devil=next(x for x in v if x.specialist=="Devil's Advocate")
 if risk.score<42: score=min(score,55)
 if devil.score<40: score=min(score,58)
 d='STRONG_BUY' if score>=76 else 'BUY' if score>=67 else 'WATCH' if score>=55 else 'HOLD' if score>=43 else 'REDUCE'; sup=sorted(v,key=lambda x:x.score,reverse=True)[:3]; opp=sorted(v,key=lambda x:x.score)[:2]
 return {'symbol':symbol,'decision':d,'score':round(score,2),'confidence':round(min(.97,max(.35,sum(x.confidence for x in v)/len(v)))*100,1),'explanation':'Support: '+'; '.join(f'{x.specialist} ({x.score:.0f})' for x in sup)+'. Opposition: '+'; '.join(f'{x.specialist} ({x.score:.0f})' for x in opp)+'.','risks':' | '.join(x.risk for x in opp),'votes':[asdict(x) for x in v]}
