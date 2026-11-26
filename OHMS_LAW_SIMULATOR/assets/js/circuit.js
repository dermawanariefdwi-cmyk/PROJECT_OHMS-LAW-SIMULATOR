(function(){
 const host=document.getElementById('scene'); if(!host || !window.THREE){host.innerHTML='<div style="color:#9db3cb;padding:40px">Three.js membutuhkan koneksi internet untuk memuat visualisasi.</div>';return;}
 const scene=new THREE.Scene(); scene.background=new THREE.Color(0x081426);
 scene.fog=new THREE.Fog(0x081426,12,28);
 const camera=new THREE.PerspectiveCamera(42,host.clientWidth/host.clientHeight,.1,100);
 camera.position.set(0,5.4,11); camera.lookAt(0,0,0);
 const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true});
 renderer.setPixelRatio(Math.min(window.devicePixelRatio,2)); renderer.setSize(host.clientWidth,host.clientHeight);
 renderer.outputEncoding=THREE.sRGBEncoding; host.appendChild(renderer.domElement);
 scene.add(new THREE.AmbientLight(0x9bbcff,.75));
 const cyanLight=new THREE.PointLight(0x16c9f4,2.2,18);cyanLight.position.set(-3,4,3);scene.add(cyanLight);
 const violetLight=new THREE.PointLight(0x8a5cff,1.5,16);violetLight.position.set(4,2,-3);scene.add(violetLight);
 const grid=new THREE.GridHelper(18,36,0x16456b,0x102b4c);grid.position.y=-1.15;scene.add(grid);
 const mat=(color,emissive=0x000000)=>new THREE.MeshStandardMaterial({color,metalness:.55,roughness:.3,emissive,emissiveIntensity:.8});
 const wireMat=new THREE.MeshStandardMaterial({color:0x16c9f4,emissive:0x087fa5,emissiveIntensity:1.3,metalness:.5,roughness:.25});
 function wire(points){const curve=new THREE.CatmullRomCurve3(points.map(p=>new THREE.Vector3(...p)));const mesh=new THREE.Mesh(new THREE.TubeGeometry(curve,64,.045,8,false),wireMat);scene.add(mesh);}
 // board
 const board=new THREE.Mesh(new THREE.BoxGeometry(9,.18,3.7),mat(0x102b4c));board.position.y=-.72;scene.add(board);
 // battery
 const battery=new THREE.Group();const body=new THREE.Mesh(new THREE.BoxGeometry(1.15,1.25,.85),mat(0x173b61));battery.add(body);
 const cap=new THREE.Mesh(new THREE.BoxGeometry(.35,.16,.35),mat(0x16c9f4,0x16c9f4));cap.position.y=.7;battery.add(cap);
 const plus=new THREE.Mesh(new THREE.BoxGeometry(.08,.32,.08),mat(0xffffff));plus.position.set(-.2,.73,0);battery.add(plus);
 const minus=new THREE.Mesh(new THREE.BoxGeometry(.28,.07,.08),mat(0xffffff));minus.position.set(.2,.73,0);battery.add(minus);
 battery.position.set(-3.2,0,0);scene.add(battery);
 // resistor
 const resistor=new THREE.Group();const core=new THREE.Mesh(new THREE.CylinderGeometry(.28,.28,1.5,32),mat(0xd5e1ed));core.rotation.z=Math.PI/2;resistor.add(core);
 const bands=[0x16c9f4,0x8a5cff,0xf0b84c];bands.forEach((c,i)=>{const band=new THREE.Mesh(new THREE.CylinderGeometry(.292,.292,.13,32),mat(c,c));band.rotation.z=Math.PI/2;band.position.x=-.38+i*.38;resistor.add(band)});
 resistor.position.set(0,0,0);scene.add(resistor);
 // lamp
 const lamp=new THREE.Group();const base=new THREE.Mesh(new THREE.CylinderGeometry(.34,.4,.5,24),mat(0x8296ad));base.position.y=-.35;lamp.add(base);
 const bulbMat=new THREE.MeshStandardMaterial({color:0xffe6a3,emissive:0xffa629,emissiveIntensity:1.5,transparent:true,opacity:.95});
 const bulb=new THREE.Mesh(new THREE.SphereGeometry(.48,32,24),bulbMat);bulb.position.y=.25;lamp.add(bulb);
 const glow=new THREE.PointLight(0xffc45c,2.4,5);glow.position.y=.25;lamp.add(glow);lamp.position.set(3.1,0,0);scene.add(lamp);
 wire([[-3.2,.1,.45],[-3.2,.85,.45],[-1.5,.85,.45],[0,.85,.45],[1.5,.85,.45],[3.1,.85,.45],[3.1,.25,.45]]);
 wire([[3.1,-.45,.45],[3.1,-.8,.45],[0,-.8,.45],[-3.2,-.8,.45],[-3.2,-.5,.45]]);
 // electron particles
 const particles=[];for(let i=0;i<26;i++){const p=new THREE.Mesh(new THREE.SphereGeometry(.075,10,10),new THREE.MeshBasicMaterial({color:0x9af2ff}));scene.add(p);particles.push(p);}
 const route=[[-3.2,.85,.45],[-1.5,.85,.45],[0,.85,.45],[1.5,.85,.45],[3.1,.85,.45],[3.1,-.8,.45],[0,-.8,.45],[-3.2,-.8,.45],[-3.2,.1,.45]];
 const curve=new THREE.CatmullRomCurve3(route.map(p=>new THREE.Vector3(...p)),true);
 let t=0;
 function animate(){requestAnimationFrame(animate);t+=.0018;particles.forEach((p,i)=>{const pos=curve.getPoint((t+i/particles.length)%1);p.position.copy(pos);});
   resistor.rotation.x=Math.sin(t*2)*.035;bulb.scale.setScalar(1+Math.sin(t*7)*.025);glow.intensity=2.1+Math.sin(t*7)*.35;
   camera.position.x=Math.sin(t*.8)*.25;camera.lookAt(0,0,0);renderer.render(scene,camera);}
 animate();
 window.addEventListener('resize',()=>{const w=host.clientWidth,h=host.clientHeight;camera.aspect=w/h;camera.updateProjectionMatrix();renderer.setSize(w,h);});
})();