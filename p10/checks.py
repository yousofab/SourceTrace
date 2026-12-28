from holdout import *
import re
def check():
    for path in ROOT.parent.rglob('*'):
        if path.is_file() and (path.suffix in ('.md','.py','.tsv','.html','.js','.cjs','.csv','.json') or path.name=='README'):
            text=path.read_text(encoding='utf8')
            for n in (1577,1728,1730,1620,65171,65172):
                assert chr(n) not in text and (chr(92)+'u'+format(n,'04x')) not in text.lower(),path
    for v in range(64):
        assert len(set(slots[v].ravel()))==32
        for d in range(8):
            pattern=CELLS[np.where(slots[v]//8==d)[1]]
            assert (pattern.sum(0)==0).all()
    for t in range(4):
        for c in range(8):
            assert len(set(slots[:64,t,c]))==64
    for tau in [0,1,6,24,72,144]:
        np.testing.assert_allclose(retention([0,168],.45,tau),[1,.45])
        cells=CELLS.copy();cells[:,2]=cells[:,1]
        np.testing.assert_allclose(law([0,24,72,168],tau,'C',.55,.45,.28,0,cells),law([0,24,72,168],tau,'R',.55,.45,.28,0,cells))
    post=posterior(np.arange(32)[None,:],np.full((1,32),64),templates([0,0,168,168],CELLS))
    np.testing.assert_allclose(post[:,:3].sum(),.5)
    assert np.linalg.matrix_rank(CELLS)==3
    with (ROOT/'confusion.csv').open() as f:
        for x in list(csv.reader(f))[1:]:assert abs(sum(map(float,x[6:]))-1)<1e-10
    print('Typography, rotation, rank, endpoint and equivalence checks passed.')
if __name__=='__main__':check()
