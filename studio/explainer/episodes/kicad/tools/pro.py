import json,sys
def pro(path,name,clear=.15,track=.2,wide=None):
    d={"meta":{"filename":name+".kicad_pro","version":3},"board":{"design_settings":{"rules":{"min_resolved_spokes":1,"min_clearance":.15,"min_track_width":.15,"min_via_diameter":.5,"min_through_hole_diameter":.3,"min_copper_edge_clearance":.3,"min_hole_clearance":.19,"min_hole_to_hole":.25,"min_via_annular_width":.1}}},
     "net_settings":{"classes":[{"name":"Default","clearance":clear,"track_width":track,"via_diameter":.6,"via_drill":.3,"microvia_diameter":.3,"microvia_drill":.1,"diff_pair_width":.2,"diff_pair_gap":.2,"wire_width":6,"bus_width":12,"line_style":0,"pcb_color":"rgba(0, 0, 0, 0.000)","schematic_color":"rgba(0, 0, 0, 0.000)","priority":2147483647}],"meta":{"version":4}}}
    open(path,"w").write(json.dumps(d,indent=1))
