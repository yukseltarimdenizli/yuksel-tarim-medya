import sys,json; sys.path.insert(0,'/home/claude/film/b'); from plaka import *
q=len(sys.argv)>1; yeni(1600 if not q else 800,900 if not q else 450,16 if q else 90); P=Plaka('c11',196,7.8)
L=json.load(open('/home/claude/film/b/logo.json')); al=mal('altin',(.95,.52,.1),.2,1,bump=.02,bolcek=4)
# yalniz ok: basak yapragi haric
ok=[p for p in L[2][1]]; Z=[(-1,0)]
O=[(222,-311),(207,-295),(212,-272),(292,-198),(299,-200),(327,-231),(408,-149),(388,-129),(462,-111),(449,-186),(428,-167),(327,-270),(292,-237)]
O=[(222,-311),(203,-293),(292,-198),(299,-200),(327,-231),(408,-149),(388,-129),(462,-111),(449,-186),(428,-167),(327,-270),(292,-237)]
k=.052; tb=P.yer(470,800); rot=-.1
c=bpy.data.curves.new('o','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.6; c.bevel_depth=.07; c.bevel_resolution=4; s=c.splines.new('POLY'); s.points.add(len(O)-1); s.use_cyclic_u=True
for i,(x,y) in enumerate(O): s.points[i].co=((x-222)*k,(y+300)*k,0,1)
c.materials.append(al); o=bpy.data.objects.new('o',c); bpy.context.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,rot); tb=P.yer(640,668); o.location=(tb.x,tb.y,0)
cakil(P,700,1.7,.55,(tb.x,tb.y),rot,(.03,.3),5)
# cevre: cekimin kendisi yansisin
w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load('/home/claude/film/kare/c11.jpg'); tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(0,.1,0); mp.inputs['Scale'].default_value=(1,-1,1) if 0 else (1,1,1)
t.links.new(tc.outputs['Generated'],mp.inputs[0]); en=t.nodes.new('ShaderNodeTexEnvironment'); en.image=im.image; t.links.new(tc.outputs['Generated'],en.inputs[0]); t.links.new(en.outputs[0],t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value=1.0
isik('SUN',(0,0,0),(.35,.55,-1),2.6,(1,.95,.86),6); isik('AREA',(-20,-6,16),tuple(o.location),2600,(1,.9,.75),8)
cizp('sahaok')
