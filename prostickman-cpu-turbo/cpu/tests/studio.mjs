// A private technical test fixture. All geometry and textures are loaded locally.
import {GLTFLoader} from '/kit/vendor/GLTFLoader.js';
import {makePbrSet, placePhotogrammetryGLB, applyWindSway, createSparkBurst} from '/kit/world_realism_kit.mjs';
export async function build(T,scene,film,ctx) {
  const loader = new GLTFLoader();
  const mgr=new T.LoadingManager();
  const ready = new Promise((resolve,reject)=>{mgr.onLoad=resolve; mgr.onError=u=>reject(Error(u));});
  const soil = makePbrSet(T,new T.TextureLoader(mgr),'/ep/tex/brown_mud_rocks_01/',22,22,{antiGlitter:true});
  const ground = new T.Mesh(new T.PlaneGeometry(86,86),soil);
  ground.rotation.x=-Math.PI/2;
  ground.receiveShadow=true;
  ground.name='soil';
  scene.add(ground);
  const [vehicle,tree,crate,rock,grass]=await Promise.all(['ww2_tank_hero','tree_broad','wood_crate','boulder','grass']
    .map(id=>loader.loadAsync('/ep/glb/'+id+'.glb')));
  await ready;
  const place=(asset,x,y,height,angle)=>{
    const obj=placePhotogrammetryGLB(T,asset,scene,x,y,0,angle);
    const bounds=new T.Box3().setFromObject(obj);
    obj.scale.multiplyScalar(height/(bounds.max.y-bounds.min.y));
    obj.position.y-=new T.Box3().setFromObject(obj).min.y;
    return obj;
  };
  const tank=place(vehicle,-2.25,5.8,2.95,68);
  const foliage=new T.Group();
  const wind=[];
  for(let i=0;i<9;i++){
    const o=place(tree,3.6*i-16,12+(i%4),5.4+1.2*Math.sin(i),i*81);
    foliage.add(o);
  }
  for(let i=0;i<18;i++){
    foliage.add(place(grass,(i%2?-1:1)*(1.6+i*.17),1.2+Math.sin(i)*1.1,.25+.06*Math.sin(i),i*63));
  }
  scene.add(foliage);
  wind.push(applyWindSway(foliage));
  place(rock,-3.2,2.4,1.2,21);
  place(crate,.53,2.75,1.06,32);
  const globe=new T.Mesh(new T.SphereGeometry(.22,48,32),ctx.pbr.glass({thick:.08,rough:.08}));
  globe.position.set(.53,1.28,-2.75);
  globe.castShadow=true;
  scene.add(globe);
  const burst=createSparkBurst(T,[-1.35,.9,-2.22]);
  scene.add(burst.group);
  return {anchors:{clock:[1.5,.6,2.62]},update(f,t) {
    tank.position.x=-2.25+Math.sin(t*.65)*1.65;
    burst.update(t+.12,true);
    wind.forEach(w=>w.update(t));
  }};
}
