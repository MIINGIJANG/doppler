// 압축 풀기: 브라우저에 든 기능을 쓰고, 없는 옛 브라우저에서는 아래 inflate104으로 푼다
const bytes104=s=>{if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);const t=atob(s),b=new Uint8Array(t.length);for(let i=0;i<b.length;i++)b[i]=t.charCodeAt(i);return b}
const unzip104=async(s,size)=>{const b=bytes104(s);try{const raw=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());if(raw.length===size)return raw}catch{}return inflate104(b,new Uint8Array(size))}
