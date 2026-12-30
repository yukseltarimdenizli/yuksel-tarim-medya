import pycolmap,pathlib,shutil,numpy as np,json,cv2,os
P=pathlib.Path('.'); db=P/'d.db'; db.unlink(missing_ok=True); shutil.rmtree('sfm',ignore_errors=True); os.makedirs('sfm'); os.makedirs('mas',exist_ok=True)
os.makedirs('az',exist_ok=True); TUM=sorted(os.listdir('ham')); [shutil.copy('ham/'+f,'az/'+f) for i,f in enumerate(TUM) if i%6==0]; N=TUM; n=len(N)
for i,f in enumerate(N):  # hareketli tir + gokyuzu maskesi
    m=np.full((720,1280),255,np.uint8); u=i/(n-1); cx=640+(655-640)*u; m[:135]=0; cv2.rectangle(m,(565,250),(735,int(500+190*u)),0,-1); cv2.imwrite(f'mas/{f}.png',m)
ro=pycolmap.ImageReaderOptions(); ro.camera_params='853,640,360,0'; ro.mask_path='mas'
ro.camera_model='SIMPLE_RADIAL'
eo=pycolmap.FeatureExtractionOptions(); eo.sift.max_num_features=1800
pycolmap.extract_features(db,'az',camera_mode=pycolmap.CameraMode.SINGLE,reader_options=ro,extraction_options=eo)
try: po=pycolmap.SequentialPairingOptions(); po.overlap=6; po.quadratic_overlap=False; pycolmap.match_sequential(db,pairing_options=po)
except Exception as e: print('ESKI',e); pycolmap.match_sequential(db)
r=pycolmap.incremental_mapping(db,'az','sfm'); print({k:(v.num_reg_images(),v.num_points3D(),v.compute_mean_reprojection_error()) for k,v in r.items()})
R=max(r.values(),key=lambda v:v.num_reg_images()); c=list(R.cameras.values())[0]; print(c.model,c.params)
pose={}
for im in R.images.values():
    T=im.cam_from_world; T=T() if callable(T) else T; pose[im.name]=np.array(T.matrix()).tolist()
X=np.array([p.xyz for p in R.points3D.values()]); np.savez('sfm.npz',X=X,ad=np.array(sorted(pose)),T=np.array([pose[k] for k in sorted(pose)]),cam=np.array(c.params),err=np.array([p.error for p in R.points3D.values()]),L=np.array([p.track.length() for p in R.points3D.values()]))
