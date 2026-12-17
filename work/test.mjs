import fs from 'node:fs'
const s=fs.readFileSync('outputs/Doppler.html','utf8').split('<script type=module>')[1].split('</script>')[0]
const el={},ctx={createRadialGradient:()=>({addColorStop(){}}),fillRect(){}}
Object.assign(globalThis,{onresize:null,innerWidth:1440,innerHeight:900,devicePixelRatio:1,document:{createElement:()=>({getContext:()=>ctx}),body:{append(){}},getElementById:id=>el[id]??={}},requestAnimationFrame:f=>globalThis.frame=f})
await new Function('return (async()=>{'+s.replace("URL.createObjectURL(new Blob([s],{type:'text/javascript'}))","'data:text/javascript;base64,'+Buffer.from(s).toString('base64')").replace('new T.WebGLRenderer({antialias:true})','{setSize(){},setPixelRatio(){},render(scene,c){scene.updateMatrixWorld();c.updateMatrixWorld();globalThis.pos=new T.Vector3(-4.52,0,5.16).project(c)}}')+'})()')()
console.log(pos,el);el.play.onclick();for(let i=0;i<40;i++)frame(i*100);el.play.onclick();console.log(el);el.reset.onclick();console.log(el)
