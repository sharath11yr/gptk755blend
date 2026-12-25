import pcbnew as p,sys
for f in sys.argv[1:]:
    b=p.LoadBoard(f); bb=b.GetBoardEdgesBoundingBox(); c=bb.GetCenter()
    b.Move(p.VECTOR2I(p.FromMM(round(148-p.ToMM(c.x))),p.FromMM(round(95-p.ToMM(c.y))))); b.Save(f)
    if len(b.Zones()): b=p.LoadBoard(f); b.BuildConnectivity(); p.ZONE_FILLER(b).Fill(b.Zones()); b.Save(f)
