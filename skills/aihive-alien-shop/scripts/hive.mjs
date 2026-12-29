#!/usr/bin/env node
// Node 20+. Local folders are private. No automatic paid retries.
import fs from 'node:fs'
import path from 'node:path'
import {fileURLToPath} from 'node:url'
import {createHash,randomUUID} from 'node:crypto'
import {Readable,Transform} from 'node:stream'
import {pipeline} from 'node:stream/promises'
process.umask(0o077)
const [, ,cmd,arg,...opts]=process.argv
const base='https://ai-hive.cn/api/openapi', job='/v1/generation', modelPath='/v2/models'
const key=(process.env.AI_HIVE_API_KEY||'').trim()
const out=x=>console.log(JSON.stringify(x,null,2))
class Issue extends Error {}
function check(ok,s){if(!ok)throw new Issue(s)}
const hash=x=>createHash('sha256').update(x).digest('hex')
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'))
const write=(p,x)=>fs.writeFileSync(p,JSON.stringify(x,null,2)+'\n',{flag:'wx',mode:0o600})
const unique=p=>{const file=path.resolve(arg,p);check(!fs.existsSync(file),'文件已存在，请用独立项目目录');return file}
const pick=(x,keys)=>Object.fromEntries(keys.map(k=>[k,x[k]]))
const enc=x=>{check(typeof x==='string'&&/^[\w.-]{2,240}$/.test(x)&&!x.includes('..'),'编号格式异常');return encodeURIComponent(x)}
async function api(route,data){
 check(key,'请在本地设置 AI_HIVE_API_KEY，勿把密钥发到聊天中。')
 const r=await fetch(base+route,{method:data?'POST':'GET',headers:{Authorization:'Bearer '+key,'Content-Type':'application/json'},...(data?{body:JSON.stringify(data)}:{}),redirect:'error',signal:AbortSignal.timeout(120000)})
 const retry=Number(r.headers.get('retry-after'))
 check(r.ok,'AI-Hive HTTP '+r.status+(r.status===429?'，请稍后再查'+(retry>0?'，至少等 '+retry+' 秒':''):'')+'。若已提交，请按原编号核对，勿重复下单。')
 const d=await r.json();check(d&&typeof d==='object','回执格式未知');return d
}
const types={'.mp4':'video/mp4','.png':'image/png','.jpeg':'image/jpeg','.jpg':'image/jpeg'}
const def='public_model_seedance_2_5_r2v_certified'
function init(){
 const demo=fileURLToPath(new URL('../assets/',import.meta.url))
 const item=opts[1]||'cup',plain=item==='cup',sec=Number(opts[0]||10)
 check(opts.length<=2&&['cup','serum','toner','nuts','tea','pot'].includes(item),'可用商品为 cup / serum / toner / nuts / tea / pot')
 check(sec===21||(sec===10&&plain),'白杯提供 10 或 21 秒，其它商品请选择 21 秒。')
 check(!fs.existsSync(arg),'请使用新的目录，保留已有文件。')
 const video=plain?'blocking.mp4':'motion.mp4',cast=plain?'cast.jpg':'pair.jpg',product=item+'.jpg'
 const template='prompt-'+(plain?sec:item)+'.txt'
 for(const f of [video,cast,product,template])check(fs.existsSync(path.join(demo,f)),'示例文件不完整，请重新解压。')
 fs.mkdirSync(arg,{recursive:true,mode:0o700})
 for(const k of [video,cast,product])fs.copyFileSync(path.join(demo,k),unique(k))
 fs.copyFileSync(path.join(demo,template),unique('prompt.txt'))
 write(unique('scene.json'),{publicModelId:def,routingMode:'COST_FIRST',params:{duration:String(sec),ratio:'9:16',resolution:'720p',generateAudio:true,webSearch:false,returnLastFrame:false},videos:[video],images:[cast,product]})
 out({local:true,project:arg,seconds:sec,item,note:'内置素材为动画走位练习。可替换为自有实拍视频、角色图和商品图，同时改 prompt.txt。'})
}
function inputs(){
 const dir=fs.realpathSync(arg)
 function file(s){check(typeof s==='string'&&path.basename(s)===s&&!s.startsWith('.')&&!s.includes('\\')&&s.length<190,'素材必须在项目目录内，名称不可含路径')
 const p=path.join(dir,s);check(fs.existsSync(p)&&fs.lstatSync(p).isFile()&&fs.realpathSync(p)===p,'找不到普通文件 '+s);return p}
 const c=read(file('scene.json')),prompt=fs.readFileSync(file('prompt.txt'),'utf8').trim()
 check(prompt&&prompt.length<=12000&&!prompt.includes('Bearer ')&&(!key||!prompt.includes(key)),'请检查提示词长度或是否误放密钥。')
 check(typeof c.publicModelId==='string'&&c.publicModelId.length>1&&typeof c.routingMode==='string'&&c.routingMode,'补全模型 ID 和线路。')
 check(c.params&&Number(c.params.duration)>0&&c.params.ratio,'请核对参数。')
 check(Array.isArray(c.videos)&&c.videos.length&&Array.isArray(c.images)&&c.images.length,'全能参考需要实际视频和图片。')
 const refs=(names,kind)=>names.map((name,i)=>{
  const p=file(name),mime=types[path.extname(p).toLowerCase()]
  check(mime?.startsWith(kind==='视频'?'video/':'image/'),'仅支持 MP4、PNG、JPG。')
  check(fs.statSync(p).size<=150*1024*1024,'单个素材超过本地工具的 150 MB 上限，请先截取。')
  const buf=fs.readFileSync(p)
  check(buf.length>128&&(mime==='video/mp4'?buf.subarray(4,8).toString()==='ftyp':mime==='image/png'?buf.subarray(1,4).toString()==='PNG':buf[0]===255&&buf[1]===216),'文件内容与后缀不符')
  return {tag:'@'+kind+(i+1),name,p,mime,size:buf.length,sha:hash(buf)}
 })
 const videos=refs(c.videos,'视频'),images=refs(c.images,'图片')
 const tags=new Set(Array.from(prompt.matchAll(/@(视频|图片)\d+/g),v=>v[0]))
 check(tags.size===videos.length+images.length&&[...videos,...images].every(x=>tags.has(x.tag)),'请在 prompt.txt 中按类型、从 1 开始逐一引用所有 @视频N 和 @图片N。')
 const request={...pick(c,['publicModelId','routingMode','params']),prompt}
 return {request,videos,images,fingerprint:hash(JSON.stringify([request,videos,images]))}
}
async function upload(x){
 const buf=fs.readFileSync(x.p)
 check(hash(buf)===x.sha,'文件已改，停止上传')
 const t=await api('/v1/media/upload-token',{filename:x.name,contentType:x.mime,sizeBytes:x.size})
 const u=new URL(t.upload.url);check(u.protocol==='https:'&&!u.username&&!u.password,'上传地址异常')
 const h=new Headers(t.upload.headers)
 check(!h.has('authorization')&&!h.has('cookie')&&['PUT','POST'].includes(t.upload.method),'上传凭证格式不符，停止。')
 const r=await fetch(u,{method:t.upload.method,headers:t.upload.headers,body:buf,redirect:'error',signal:AbortSignal.timeout(180000)})
 check(r.ok,'上传失败 '+r.status)
 const d=await api('/v1/media/'+enc(t.mediaId)+'/complete',{})
 check(d.mediaId===t.mediaId,'未确认上传成功');return d.mediaId
}
async function detail(id){
 const {model:m}=await api(modelPath+'/'+enc(id))
 check(m?.publicModelId===id,'当前账号查不到此模型，试用 models 命令核对。');return m
}
async function models(){
 const seen=new Set();let cursor=''
 for(let i=0;i<40;i++){
  const d=await api(modelPath+'?'+new URLSearchParams({modelType:'VIDEO',limit:'20',...(cursor?{cursor}:{})}))
  check(Array.isArray(d.models),'目录格式发生变化')
  for(const x of d.models)if(/seedance|即梦|豆包/i.test([x.publicModelId,x.displayName].join(' ')))out(pick(x,['publicModelId','displayName','materialMode','routingModes']))
  cursor=d.nextCursor;if(!cursor)return
  check(!seen.has(cursor),'目录重复，停止');seen.add(cursor)
 }
 throw new Issue('已查 40 页，目录未读尽，请查看官方控制台。')
}
function cost(q){
 const v=q.estimatedReservationMicros
 check(typeof v==='string'&&/^[0-9]+$/.test(v)&&Number.isSafeInteger(Number(v)),'未识别预估蜂蜜，停止。')
 return Number(v)/1e6
}
const qpath=()=>path.resolve(arg,'.hive-quote.json')
const lockpath=()=>path.resolve(arg,'.hive-sent.json')
const taskpath=()=>path.resolve(arg,'.hive-task.json')
async function quote(a){
 check(opts.length===1&&opts[0]==='--upload','预检会上传参考。确认可以上传后加 --upload。')
 check(!fs.existsSync(lockpath())&&!fs.existsSync(taskpath()),'本目录已有提交记录，请核对原任务。')
 const m=await detail(a.request.publicModelId)
 check(['videoMediaIds','imageMediaIds'].every(f=>m.mediaRequirements?.some(x=>x.field===f)),'此模型未同时声明视频和图片参考，停止。')
 if(Array.isArray(m.routingModes)&&m.routingModes.length&&m.routingModes.every(x=>typeof x==='string'))check(m.routingModes.includes(a.request.routingMode),'模型未开放指定线路')
 const b={...a.request,videoMediaIds:[],imageMediaIds:[]}
 for(const x of a.videos)b.videoMediaIds.push(await upload(x))
 for(const x of a.images)b.imageMediaIds.push(await upload(x))
 const q=await api(job+'/video',{...b,dryRun:true})
 check(q.mode==='DRY_RUN'&&q.readyToGenerate===true&&q.wouldCreateTask===false&&q.validationStatus==='READY'&&['FIXED_INPUT','UPPER_BOUND'].includes(q.estimateType)&&['CURRENT','MATCHED'].includes(q.snapshotStatus)&&q.pricingSnapshot?.publicModelId===b.publicModelId&&q.pricingSnapshot?.routingMode===b.routingMode,'预检未获可提交的单项价格快照。')
 check(q.mediaValidation?.status==='VERIFIED'&&!q.mediaValidation.missingInputs?.length&&!q.missingFactors?.length,'素材或报价要素未校验完整。')
 const estimatedHoney=cost(q)
 const body={...b,params:q.resolvedParams||b.params,pricingSnapshot:q.pricingSnapshot,clientRequestId:'alien-'+randomUUID()}
 const tmp=qpath()+'.'+randomUUID()
 const quoteId=hash(JSON.stringify([body,estimatedHoney])).slice(0,16)
 write(tmp,{at:Date.now(),estimatedHoney,fingerprint:a.fingerprint,quoteId,body})
 fs.renameSync(tmp,qpath())
 out({dryRun:true,estimatedHoney,estimateType:q.estimateType,mediaStatus:q.mediaValidation?.status,quoteId,model:body.publicModelId,route:body.routingMode,params:body.params,images:b.imageMediaIds.length,videos:b.videoMediaIds.length,taskCreated:false})
}
async function submit(a){
 check(key,'请先配置 API Key。')
 check(!fs.existsSync(lockpath())&&!fs.existsSync(taskpath()),'已有提交记录，禁止重复下单，请用 status 或按请求编号查账。')
 check(fs.existsSync(qpath()),'请先核价。')
 const q=read(qpath()),p=q.body,ceiling=Number(opts[3])
 check(opts.length===4&&opts[0]==='--accept'&&opts[1]===q.quoteId&&opts[2]==='--max-honey'&&opts[3].trim()&&Number.isFinite(ceiling)&&Number.isFinite(q.estimatedHoney)&&q.estimatedHoney>=0&&ceiling>=q.estimatedHoney,'请核对报价编号和获准的蜂蜜预算。')
 check(a.fingerprint===q.fingerprint&&hash(JSON.stringify([p,q.estimatedHoney])).slice(0,16)===q.quoteId&&p.pricingSnapshot&&p.clientRequestId,'输入或快照有变化，请重新预检。')
 check(Date.now()-q.at>=0&&Date.now()-q.at<=540000,'本地报价已超过 9 分钟，请重新预检。')
 write(lockpath(),{clientRequestId:p.clientRequestId,at:Date.now(),quoteId:q.quoteId})
 out({clientRequestId:p.clientRequestId})
 const r=await api(job+'/video',p),taskId=r.taskId||r.task?.id||r.data?.taskId
 check(taskId,'未收到任务号，先按 clientRequestId 查原任务，禁止重复提交。')
 write(taskpath(),{taskId});out({taskId})
}
async function status(download){
 const taskId=fs.existsSync(taskpath())?read(taskpath()).taskId:opts[0]
 check(taskId,'无本地任务号。按 .hive-sent.json 的请求号在控制台查原任务，将任务号作为第二参数。')
 const r=await api(job+'/tasks/'+enc(taskId)),t=r.task||r.data||r
 const state=String(t.items?.[0]?.status||t.status||'').toUpperCase()
 const settled=(t.settlementPending===true||t.items?.[0]?.settlementPending===true)?false:t.billing?.settlementComplete
 out({taskId,state,progress:t.items?.[0]?.progress??t.progress,retryAfterMs:r.retryAfterMs,settled,chargedHoney:settled&&t.billing.settledChargeMicros!=null?Number(t.billing.settledChargeMicros)/1e6:undefined})
 if(!download)return
 check(['COMPLETED','SUCCEEDED','SUCCESS'].includes(state),'任务尚未成功，未下载。')
 const v=t.items?.[0]?.resultUrl;check(typeof v==='string'&&v.startsWith('https://'),'未找到结果地址，请用控制台核对原任务。')
 const u=new URL(v)
 check(!u.username&&!u.password&&!u.port&&/(^|\.)(aliyuncs\.com|myqcloud\.com|volces\.com|byteimg\.com|ai-hive\.cn|amazonaws\.com|cloudfront\.net)$/.test(u.hostname),'未识别的存储域名，请从官方控制台下载。')
 const dest=unique('result.mp4'),tmp=dest+'.'+randomUUID()+'.part'
 const res=await fetch(u,{redirect:'error',signal:AbortSignal.timeout(240000)})
 check(res.ok,'下载失败，可重新执行 fetch，不用重新生成。')
 let n=0
 const lim=new Transform({transform(b,_,cb){n+=b.length;cb(n>512*1024*1024?new Issue('文件超过本地下载限制'):null,b)}})
 try{
  await pipeline(Readable.fromWeb(res.body),lim,fs.createWriteStream(tmp,{flags:'wx'}))
  const fd=fs.openSync(tmp,'r'),h=Buffer.alloc(12);fs.readSync(fd,h);fs.closeSync(fd)
  check(n>1024&&h.subarray(4,8).toString()==='ftyp','结果并非 MP4，请核对控制台。')
  fs.linkSync(tmp,dest);out({file:'result.mp4',bytes:n})
 }finally{if(fs.existsSync(tmp))fs.unlinkSync(tmp)}
}
async function main(){
 check(Number(process.versions.node.split('.')[0])>=20,'需要 Node.js 20 或更新版本')
 if(cmd==='local')return out({apiKeyConfigured:!!key,network:false})
 if(cmd==='models')return models()
 if(cmd==='model')return out(pick(await detail(arg||def),['publicModelId','displayName','materialMode','paramsSchema','mediaRequirements','routingModes']))
 check(arg,'命令参考 init、inspect、local、models、model、quote、submit、status、fetch。请指定项目目录。')
 if(cmd==='init')return init()
 if(['status','fetch'].includes(cmd))return status(cmd==='fetch')
 const a=inputs()
 if(cmd==='inspect')return out({local:true,model:a.request.publicModelId,params:a.request.params,files:[...a.videos,...a.images].map(x=>pick(x,['tag','name','size'])),prompt:a.request.prompt})
 if(cmd==='quote')return quote(a)
 if(cmd==='submit')return submit(a)
 throw new Issue('未知命令。')
}
main().catch(e=>{console.error(e instanceof Issue?e.message:'操作未完成，检查项目文件、网络或回执格式。若已发起提交，请先查原任务。');process.exitCode=1})

