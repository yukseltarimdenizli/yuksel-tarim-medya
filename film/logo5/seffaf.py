# logonun orijinal oranlariyla 3B, arkasi bos (seffaf) hali: seffaf.py -- <px> <ornek> <klasor> <kareler..>
import sys,json,os; KOK=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,KOK); from ortak import *
A=sys.argv[sys.argv.index('--')+1:]; PX,ORN,KLS=int(A[0]),int(A[1]),A[2]; SEC=[int(x) for x in A[3:] if x!='altin']; os.makedirs(os.path.join(KOK,KLS),exist_ok=True)
sc=yeni(PX,int(PX*.92),ORN); sc.cycles.device='CPU' if sys.platform!='darwin' else 'GPU'; sc.render.film_transparent=True; sc.render.use_persistent_data=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=0; sc.view_settings.gamma=1
try: sc.view_settings.look='None'
except Exception: pass
D=json.load(open(os.path.join(KOK,'sahne.json'))); k=.01; cx,cy=301.5,-292
def egri(ad,Ps,m,ex,bv,off=0,y=0):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ex; c.bevel_depth=bv; c.bevel_resolution=4; c.offset=off
    for P in Ps:
        s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for i,p in enumerate(P): s.points[i].co=((p[0]-cx)*k,(p[1]-cy)*k,0,1)
    c.materials.append(m); o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); o.parent=gr; return o
gr=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(gr)
ALT='altin' in A; A=[a for a in A if a!='altin']
al=mal('altin',(.72,.36,.045),.30,.55); ys=mal('yes',(.012,.078,.022),.34,.0,coat=.35); kn=mal('kenar',(.85,.50,.10),.28,.7)
for P in D['yesil']: egri('kk',[P],kn,.10,.018,.012,.02); egri('kalkan',[P],ys,.10,.012,-.006,-.03)
for P in D['yaprak']: egri('yaprak',[P],al,.13,.022,-.004)
egri('ok',D['ok'][-1],al,.13,.022,-.004)
for h in D['harf']:
    egri('hk',h['P'],ys if ALT else kn,.09,.016,.02 if ALT else .014,.03); egri('h',h['P'],kn if ALT else ys,.08,.008,-.004,-.03)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); cr.color_ramp.elements[0].color=(.50,.44,.36,1); cr.color_ramp.elements[1].color=(.42,.62,1,1); bg.inputs[1].default_value=.9
isik('AREA',(-4,-7,6),(0,0,0),620,(1,.95,.86),3); isik('AREA',(6,-6,1),(0,0,0),190,(.9,.95,1),3)
import mathutils
c=bpy.data.cameras.new('c'); c.lens=70; co=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(co); co.location=(0,-12.6,-.15); co.rotation_euler=(math.pi/2,0,0); sc.camera=co
for f in SEC:
    t=min(1,f/26); e=1-(1-t)**3; gr.rotation_euler=(0,0,-1.25*(1-e)+.16*math.sin((f-26)/150*6.28)*(f>26)); gr.scale=[.001+.999*min(1,(1-(1-min(1,f/20))**3)*1.0)]*3; sc.render.filepath=os.path.join(KOK,KLS,f'{f:04d}.png'); bpy.ops.render.render(write_still=True)
