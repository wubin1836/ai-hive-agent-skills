#!/usr/bin/env node
// Local FFmpeg helpers. No shell or network. Intended for portrait H.264/AAC rushes.
import {execFileSync} from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'
process.umask(0o077)
const [cmd,...v]=process.argv.slice(2)
function check(ok,msg){if(!ok)throw new Error(msg)}
function file(p){check(p&&fs.statSync(p).isFile()&&/\.(mp4|mov)$/i.test(p),'请选择本地 MP4 或 MOV 文件');return path.resolve(p)}
function probe(p){return JSON.parse(execFileSync('ffprobe',['-v','error','-protocol_whitelist','file','-show_entries','stream=codec_type,width,height,codec_name:format=duration','-of','json',file(p)]))}
function ff(args,dest){check(dest&&/\.mp4$/i.test(dest)&&!fs.existsSync(dest),'请指定尚不存在的 MP4 输出文件');execFileSync('ffmpeg',['-nostdin','-n','-v','error',...args,'-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',path.resolve(dest)],{stdio:'inherit'});const x=probe(dest);console.log(dest,x.format.duration+'s',x.streams.map(s=>s.codec_name).join('+'))}
try{
 if(cmd==='cut'){
  const [src,start,seconds,dest,opt]=v,p=probe(src)
  check(v.length===4||(v.length===5&&opt==='--mute'),'cut 输入.mp4 起点秒数 时长秒数 输出.mp4 [--mute]')
  check(Number(start)>=0&&Number(seconds)>0&&Number(start)+Number(seconds)<=Number(p.format.duration)+.05,'截取区间越界')
  ff(['-ss',start,'-protocol_whitelist','file','-i',file(src),'-t',seconds,'-map','0:v:0','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2,setsar=1',...(opt?['-an']:['-map','0:a:0?','-c:a','aac','-b:a','160k'])],dest)
 }else if(cmd==='join'){
  const [dest,...src]=v
  check(src.length>=2,'join 合片.mp4 第1段.mp4 第2段.mp4 …')
  const input=[],chain=[],streams=[]
  for(const [i,s] of src.entries()){
   const q=probe(s),video=q.streams.find(x=>x.codec_type==='video')
   check(video&&Math.abs(video.width/video.height-9/16)<.01&&q.streams.some(x=>x.codec_type==='audio'),'合片要求各段都是带音频的 9:16 竖片。')
   input.push('-protocol_whitelist','file','-i',file(s))
   chain.push('['+i+':v]fps=24,scale=720:1280,setsar=1,setpts=PTS-STARTPTS[v'+i+']','['+i+':a]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a'+i+']')
   streams.push('[v'+i+'][a'+i+']')
  }
  ff([...input,'-filter_complex',chain.join(';')+';'+streams.join('')+'concat=n='+src.length+':v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:a','aac','-b:a','192k'],dest)
 }else throw Error('使用 cut 或 join。')
}catch(e){console.error(e.message);process.exitCode=1}
