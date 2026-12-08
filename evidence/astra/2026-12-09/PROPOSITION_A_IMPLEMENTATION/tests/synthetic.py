"""No physical quadrature is invoked. Inject a manufactured H into the DFS."""
import json
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import run
from geometry import geometry, daughters, rectangle_cover, jobs
from check import winner, constants, common, require
from bench import REFERENCE,command

class Synthetic(unittest.TestCase):
    def test_bench(self):
        self.assertEqual(command(Path(REFERENCE["command"][0]),Path(REFERENCE["cwd"])),REFERENCE["command"])
    def test_geometry(self):
        b=geometry((1,3,7,15))
        self.assertEqual((b[1],b[3],b[5]),(F(16,5),6,1))
        col,mid,left,right=daughters(b,b)
        self.assertEqual(col,0);self.assertEqual(left[1],right[0])
        self.assertTrue(rectangle_cover((0,1,0,1),[(0,F(1,2),0,1),(F(1,2),1,0,1)]))
        self.assertFalse(rectangle_cover((0,1,0,1),[(0,F(1,3),0,1),(F(1,2),1,0,1)]))
    def test_replay(self):
        self.assertEqual(winner({"H":(-2,1),"e2":(-2,-1),"Hu":(-3,-1)})[0],"e2")
        with self.assertRaises(ValueError):common((0,1),(2,3))
        for a in (1,2):
            # Artificial box metadata is not an integral evaluation.
            b=(F(1),F(7,4),F(1),F(3),F(0),F(1,4))
            m=run.geometry_constants(a,b[1],b[3]);constants(m,a,b)
            bad=dict(m,C3=["0","0"])
            with self.assertRaises(ValueError):constants(bad,a,b)
    def test_dfs(self):
        root=(2,1,1,5);b=geometry(root)
        def artificial(i,z,n,box,budget):
            h=["-1","1"] if box==b else ["1","2"]
            return {"H":h},[0,0]
        with tempfile.TemporaryDirectory() as td,patch.object(run,"stage",artificial):
            report=run.run_job(root,"synthetic",b,"pilot",Path(td),run.clocks(),"synthetic")
            self.assertEqual(report["opened"],3); self.assertEqual(report["stages"],6)
            self.assertEqual(report["statuses"],["COVERED"])
        with tempfile.TemporaryDirectory() as td,patch.object(run,"stage",side_effect=run.Stop("BUDGET","synthetic")):
            report=run.run_job(root,"synthetic",b,"pilot",Path(td),run.clocks(),"synthetic")
            self.assertEqual(report["statuses"],["BUDGET"])
    def test_selection(self):
        sched=jobs("pilot")
        self.assertLessEqual(len(sched),57);self.assertEqual(len(jobs("production")),1024)
        self.assertEqual(len({(r,k) for r,k,b in sched}),len(sched))
        self.assertIn((1,3,7,15),[r for r,k,b in sched])
if __name__=="__main__":unittest.main()
