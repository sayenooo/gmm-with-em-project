import unittest
import numpy as np
from gmm import e_step, m_step, gmm

class EMTests(unittest.TestCase):
    def test_responsibilities(self):
        X=np.array([[0.,0.],[8.,8.]])
        r,ll=e_step(X,np.array([.5,.5]),X.copy(),np.array([np.eye(2),np.eye(2)]))
        np.testing.assert_allclose(r.sum(axis=1),1)
        self.assertTrue(np.isfinite(ll))
        self.assertTrue(np.all(r.argmax(axis=1)==[0,1]))
    def test_m_step(self):
        X=np.array([[0.,0.],[2.,2.],[8.,8.],[10.,10.]])
        r=np.array([[1.,0.],[1.,0.],[0.,1.],[0.,1.]])
        w,m,c=m_step(X,r)
        np.testing.assert_allclose(w,[.5,.5])
        np.testing.assert_allclose(m,[[1.,1.],[9.,9.]])
        self.assertTrue(np.all(np.linalg.eigvalsh(c)>0))
    def test_empty_component(self):
        with self.assertRaises(FloatingPointError):
            m_step(np.array([[0.,0.],[1.,1.]]),np.array([[1.,0.],[1.,0.]]))
    def test_fit(self):
        rng=np.random.default_rng(19)
        X=np.vstack([rng.normal(-5,.4,(60,2)),rng.normal(5,.4,(60,2))])
        r,h,ok=gmm(X,2,42)
        self.assertTrue(ok)
        self.assertTrue(np.isfinite(h).all())
        self.assertGreater(h[-1],h[0])
        np.testing.assert_allclose(r.sum(axis=1),1)
        self.assertEqual(len(set(r.argmax(axis=1))),2)

if __name__=="__main__":unittest.main()
