import trimesh, numpy as np, sys
src,dst=sys.argv[1],sys.argv[2]; BORDER=3.0
m=trimesh.load(src); v=m.vertices
top=v[v[:,0]>1e-3]
ys=np.unique(top[:,1].round(3)); zs=np.unique(top[:,2].round(3))
iy=np.searchsorted(ys,top[:,1].round(3)); iz=np.searchsorted(zs,top[:,2].round(3))
H=np.zeros((len(zs),len(ys))); H[iz,iy]=np.maximum(H[iz,iy],top[:,0])
X=ys-ys[0]; Y=zs-zs[0]   # 0..86
tmax=H.max()
b=(X[None,:]<BORDER)|(X[None,:]>X[-1]-BORDER)|(Y[:,None]<BORDER)|(Y[:,None]>Y[-1]-BORDER)
H[b]=tmax
if "--mirror" in sys.argv: H=H[:, ::-1]
ny,nx=H.shape; idx=lambda r,c:r*nx+c
XX,YY=np.meshgrid(X,Y)
topv=np.c_[XX.ravel(),YY.ravel(),H.ravel()]; botv=topv.copy(); botv[:,2]=0
V=np.vstack([topv,botv]); off=nx*ny
r,c=np.meshgrid(np.arange(ny-1),np.arange(nx-1),indexing='ij'); r=r.ravel(); c=c.ravel()
a,b1,c1,d=idx(r,c),idx(r,c+1),idx(r+1,c+1),idx(r+1,c)
F=[np.c_[a,b1,c1],np.c_[a,c1,d],np.c_[a+off,c1+off,b1+off],np.c_[a+off,d+off,c1+off]]
ring=[idx(0,k) for k in range(nx)]+[idx(k,nx-1) for k in range(1,ny)]+[idx(ny-1,k) for k in range(nx-2,-1,-1)]+[idx(k,0) for k in range(ny-2,0,-1)]
ring=np.array(ring); n=np.roll(ring,-1)
F+= [np.c_[ring,ring+off,n],np.c_[n,ring+off,n+off]]
out=trimesh.Trimesh(V,np.vstack(F),process=False); out.fix_normals()
print('watertight',out.is_watertight,'extents',out.extents.round(2),'thick',H.min().round(2),tmax.round(2))
out.export(dst)
