import unittest
from functools import total_ordering

@total_ordering
class Preprocessing:
    def __init__(self,s,a=911382323,b=972663749):
        self.s,self.a,self.b=s,a,b
        h,p=0,b-1
        self.h,self.p=[h],[p]
        for c in s:
            h,p=(h*a+ord(c))%b,p*a%b
            self.h.append(h)
            self.p.append(p)
    def __eq__(self,o):
        return isinstance(o,Preprocessing) and self.a == o.a and self.b == o.b and self.h[-1] == o.h[-1] and self.s==o.s
    def __len__(self):
        return len(self.s)
    def subhash(self,l,r):
        return (self.h[l]*self.p[r-l]%self.b+self.h[r])%self.b
    def __lt__(self,o):
        if not isinstance(o,Preprocessing) or self.a != o.a or self.b != o.b:
            return NotImplemented
        ok,ng=0,min(len(self),len(o))+1
        while ng-ok>1:
            mid=(ok+ng)//2
            if self.subhash(0,mid)==o.subhash(0,mid):
                ok=mid
            else:
                ng=mid
        return not ok>=len(o) and (ok>=len(self) or self.s[ok]<o.s[ok])
    def find(self,t):
        n,ht=len(t),hash(type(self)(t,self.a,self.b))
        for i in range(len(self.s)-n+1):
            if self.subhash(i,i+n)==ht and self.s[i:i+n]==t:
                return i
        return None
    def __hash__(self):
        return self.h[-1]

class Test(unittest.TestCase):
    def test(self):
        p=Preprocessing('ALLEY',3,97)
        self.assertEqual(p.h,[0,65,77,16,20,52])
        self.assertEqual(p.p,[96,94,88,70,16,48])
        self.assertEqual(p.subhash(0,1),65)
        self.assertEqual(p.subhash(0,2),77)
        self.assertEqual(Preprocessing('',3,97).find(''),0)
        self.assertEqual(Preprocessing('ABABCBABC',3,97).find('ABC'),2)
        self.assertIsNone(Preprocessing('ABABCBABC',3,97).find('XXX'))
        abc=Preprocessing('ABC',3,97)
        abcd=Preprocessing('ABCD',3,97)
        abd=Preprocessing('ABD',3,97)
        self.assertGreaterEqual(abc,abc)
        self.assertGreaterEqual(abcd,abc)
        self.assertLess(abc,abcd)
        self.assertLess(abc,abd)
        self.assertGreaterEqual(abd,abc)

if __name__=='__main__':
    unittest.main()
