from oracle.council import deliberate
def test_council_result():
 s={'valid':True,'price':100,'ma20':98,'ma50':95,'volatility':.2,'momentum_5':.03,'momentum_20':.08,'volume_ratio':1.4,'dip':.02,'trend':1}; r=deliberate('TEST',s,{'score':.2,'headlines':[],'count':5}); assert 0<=r['score']<=100
