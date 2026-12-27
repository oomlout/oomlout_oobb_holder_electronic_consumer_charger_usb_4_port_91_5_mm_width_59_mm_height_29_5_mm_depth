"""Measure the finished meshes independently of the generation functions."""
import unittest
import numpy as np
import trimesh
from catalogue import records


def centres(mesh, height, diameter):
    section = mesh.section([0,0,1],[0,0,height])
    return sorted(tuple(np.round((p.min(axis=0)+p.max(axis=0))[:2]/2,2))
                  for p in section.discrete if np.isclose(np.ptp(p[:,0]),diameter,atol=.001))


class ChargerHolderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manual,cls.project = records()

    def test_seat(self):
        for (folder,item),case in [(self.manual,[90,59,25]),(self.project,[91.5,59,29.5])]:
            d = item["oobb_details"]
            self.assertEqual(d["device_mm"],case)
            self.assertEqual(d["port_count"],4)
            base = trimesh.load_mesh(folder/"part_1/3dpr.stl")
            seat, = [p for p in base.section([0,0,1],[0,0,4]).discrete if 80 < np.ptp(p[:,0]) < 100]
            self.assertTrue(np.allclose(np.ptp(seat[:,:2],axis=0),np.array(case[:2])+.5))
            floor = base.ray.intersects_location([[0,0,8]],[[0,0,-1]])[0]
            self.assertAlmostEqual(floor[:,2].max(),3,places=4)
            self.assertEqual(base.bounds[1,2],5)

    def test_strap(self):
        for (folder,item),thickness,bolt in [(self.manual,25,25),(self.project,29.5,30)]:
            d=item["oobb_details"]
            self.assertEqual(d["screw_length"],bolt)
            self.assertIn(f"_{bolt}_mm_length",d["hardware"]["screw"]["id"])
            rail=trimesh.load_mesh(folder/"part_2/3dpr.stl")
            roof=rail.ray.intersects_location([[0,0,40]],[[0,0,-1]])[0]
            self.assertAlmostEqual(roof[:,2].max(),3.5,places=3)
            h=rail.bounds[1,2]
            self.assertAlmostEqual(h-3.5+5-3,thickness+.5,places=3)
            side=rail.ray.intersects_location([[0,0,12]],[[0,1,0]])[0]
            self.assertAlmostEqual(2*side[:,1].min(),59.5,places=3)
            recess=rail.ray.intersects_location([[2.5,33.25,-1]],[[0,0,1]])[0]
            self.assertAlmostEqual(h+5-recess[:,2].min(),bolt,places=3)

    def test_holes(self):
        for folder,_ in (self.manual,self.project):
            base=trimesh.load_mesh(folder/"part_1/3dpr.stl")
            rail=trimesh.load_mesh(folder/"part_2/3dpr.stl")
            def pattern(half,rows):
                return [(x,y) for x in (-half,half) for y in rows]
            self.assertEqual(centres(base,1,4.25),pattern(52.5,[-22.5,22.5]))
            self.assertEqual(centres(base,1,6.924),pattern(22.5,[-33.25,33.25]))
            self.assertEqual(centres(base,1,6.5),pattern(52.5,range(-30,31,15)))
            self.assertEqual(centres(base,1,3.6),pattern(52.5,[-7.5,7.5]))
            self.assertEqual(centres(rail,1,6),[(0,-33.25),(0,33.25)])

    def test_render_sources(self):
        from working_fit import fitted
        first=fitted(self.manual[0],self.manual[1]["oobb_details"])
        second=fitted(self.project[0],self.project[1]["oobb_details"])
        for scene,length in [(first,25),(second,30)]:
            for i in range(1,5):
                bolt=trimesh.load_mesh(scene["screw_"+str(i)][0])
                self.assertAlmostEqual(bolt.extents[2],length+3,places=4)
        self.assertNotEqual(first["charger"][0],second["charger"][0])

    def test_bed_layout(self):
        for folder,_ in (self.manual,self.project):
            pieces = trimesh.load_mesh(folder/"3dpr.stl").split()
            self.assertEqual(len(pieces),3)
            ranges = []
            for mesh in pieces:
                self.assertTrue(mesh.is_volume)
                self.assertAlmostEqual(mesh.bounds[0,2],0,places=5)
                ranges.append(mesh.bounds[:,0])
            ranges.sort(key=lambda pair:pair[0])
            for before,after in zip(ranges,ranges[1:]):
                self.assertGreaterEqual(after[0]-before[1],9.99)
            self.assertEqual((folder/"part_2/3dpr.scad").read_bytes(),(folder/"part_3/3dpr.scad").read_bytes())


if __name__=="__main__":
    unittest.main()
