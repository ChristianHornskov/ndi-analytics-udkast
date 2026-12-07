// Local test only: proxy public Azure bytes without changing their checksum.
const http=require('http'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'../../docs/energi-konkurrence/v19-review');
const azure='https://ndigrafdatab5174313.blob.core.windows.net/graph/';
http.createServer(async(q,s)=>{
  try {
    const url=new URL(q.url,'http://127.0.0.1:8766');
    if(url.pathname.startsWith('/azure-graph/')){
      const target=new URL(url.pathname.slice('/azure-graph/'.length)+url.search,azure);
      if(!target.href.startsWith(azure)){s.writeHead(403);return s.end();}
      const fixture=path.resolve(__dirname,'azure-data',target.pathname.slice('/graph/'.length));
      if(!fixture.startsWith(path.resolve(__dirname,'azure-data')+path.sep)){s.writeHead(403);return s.end();}
      s.writeHead(200,{'Content-Type':'application/json'});
      return s.end(fs.readFileSync(fixture));
    }
    let p=path.resolve(root,'.'+decodeURIComponent(url.pathname));
    if(!p.startsWith(root+path.sep)&&p!==root){s.writeHead(403);return s.end();}
    if(fs.statSync(p).isDirectory())p=path.join(p,'index.html');
    let b=fs.readFileSync(p);
    if(p.endsWith('live-session.js'))b=Buffer.from(b.toString().replaceAll(azure,'http://127.0.0.1:8766/azure-graph/'));
    const types={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg'};
    s.writeHead(200,{'Content-Type':types[path.extname(p)]||'application/octet-stream'});s.end(b);
  }catch(e){s.writeHead(500);s.end(String(e));}
}).listen(8766,'127.0.0.1',()=>console.log('Local preview with public Azure proxy ready'));
