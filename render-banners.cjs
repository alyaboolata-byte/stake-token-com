const fs=require('node:fs');
const path=require('node:path');
let sharp;
try{sharp=require('sharp')}catch{sharp=require(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES+'/sharp')}
(async()=>{const dir=path.join(__dirname,'public/assets/banners');for(const name of fs.readdirSync(dir).filter(x=>x.endsWith('.svg'))){await sharp(path.join(dir,name)).webp({quality:88}).toFile(path.join(dir,name.replace('.svg','.webp')));}console.log('Rendered localized desktop/mobile/social banners')})().catch(error=>{console.error(error);process.exit(1)});
