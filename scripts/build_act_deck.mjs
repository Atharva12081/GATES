import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const root = "/Users/atharva/Desktop/AI4S";
const skill = "/Users/atharva/.codex/plugins/cache/openai-primary-runtime/presentations/26.1022.11436/skills/presentations";
const py = "/Users/atharva/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3";
const build = path.join(root, ".codex-build", "act-final-deck");
const finalPath = path.join(root, "output", "presentation", "GATES_ACT_Five_Minute_Defense.pptx");
const validatedPath = path.join(root, ".codex-finalizer", "GATES_ACT_Five_Minute_Defense.pptx");
const { finalizePresentation, applyPresentationChartFont } = await import(pathToFileURL(path.join(skill, "container_tools", "artifact_tool_utils.mjs")).href);
const W=1280,H=720,bg="#071017",fg="#F1F5F9",muted="#9FB3C2",teal="#65D6C4",lime="#C5F36B",red="#FF6B6B",orange="#FF9F43",line="#24404E",font="Arial";
function shape(s,l,t,w,h,fill="none",stroke="none"){return s.shapes.add({geometry:"rect",position:{left:l,top:t,width:w,height:h},fill,line:{style:"solid",fill:stroke,width:stroke==="none"?0:1}})}
function txt(s,x,l,t,w,h,size=22,color=fg,bold=false,align="left"){const q=shape(s,l,t,w,h);q.text=x;q.text.style={typeface:font,fontSize:size,color,bold,alignment:align};return q}
function head(s,n,title,sub=""){txt(s,String(n).padStart(2,"0"),66,38,50,25,12,teal,true);txt(s,title,66,70,1148,58,34,fg,true);if(sub)txt(s,sub,68,133,1110,38,17,muted);shape(s,66,183,1148,2,teal)}
function foot(s,x){txt(s,x,66,684,980,18,10,muted);txt(s,"GATES-ACT",1080,684,134,18,10,teal,true,"right")}
function metric(s,v,label,l,t,w,c=teal){txt(s,v,l,t,w,62,38,c,true);txt(s,label,l,t+64,w,52,15,muted)}
function bullets(s,items,l,t,w){items.forEach((x,i)=>{txt(s,"•",l,t+i*65,25,30,21,teal,true);txt(s,x,l+30,t+i*65,w-30,55,20,fg)})}
const deck=Presentation.create({slideSize:{width:W,height:H}});
{
 const s=deck.slides.add();s.background.fill=bg;txt(s,"GATES-ACT",70,65,300,35,18,teal,true);txt(s,"The simpler policy won.\nThe unsafe stop was removed.",70,140,760,150,48,fg,true);txt(s,"Adaptive neural-assay measurement under explicit risk limits",72,320,710,55,23,muted);shape(s,830,110,2,470,line);metric(s,"97.87%","pooled protected recall",875,135,300,lime);metric(s,"0.334","pooled hidden NRMSE",875,285,300,teal);metric(s,"LOCKED","early stopping",875,435,300,red);foot(s,"76 external compound groups · three public neural-MEA datasets");s.speakerNotes.text="Open with the engineering decision: adopt conditional maximum variance and disable stopping until evidence supports the risk limit.";
}
{
 const s=deck.slides.add();s.background.fill=bg;head(s,2,"Independent evidence boundary","Compound identity, not wells, is the MEA split unit");metric(s,"17","Phase-1 groups",85,225,220,teal);metric(s,"6","Brown groups",365,225,220,teal);metric(s,"53","Tipping Point groups",645,225,250,lime);metric(s,"76","external groups",965,225,240,lime);txt(s,"All doses, timepoints, technical wells, and known biological repeats stay in one split.",90,425,1090,52,24,fg,true);txt(s,"Separate image studies use acquisition-date and organoid holdouts. They are never pooled with MEA or treated as paired modalities.",90,510,1090,76,20,muted);foot(s,"Public EPA/NIEHS and Zenodo data · source archives pinned by cryptographic hashes");s.speakerNotes.text="Sources: NTP-DATA-500-018-001-000-5; doi:10.23719/1412682; doi:10.23719/1407690; Zenodo 10203721 and 10301912.";
}
{
 const s=deck.slides.add();s.background.fill=bg;head(s,3,"Cost-aware conditional maximum variance","The strongest baseline became the product");txt(s,"score(c) = posterior variance(c) / measurement cost(c)",90,230,1100,58,25,lime,true,"center");bullets(s,["Condition covariance after every batch choice to avoid redundancy","Require the vehicle anchor and restrict selection to the current recording day","Use the same shrinkage response model for every comparator","Remove effect weighting: it reduced recall under the largest group shift"],110,340,1050);foot(s,"Equal costs reduce exactly to conditional maximum variance");
}
{
 const s=deck.slides.add();s.background.fill=bg;head(s,4,"Sequential decision rule","Prediction, selection, and release use separate evidence");bullets(s,["Predict unmeasured dose-time responses from the shared probabilistic model","Select the feasible current-day batch by conditional variance per unit cost","Protect possible effects with calibrated uncertainty and refuse shifted groups","Release STOP only after the exact external risk bound reaches 5%"],100,225,760);shape(s,925,225,4,335,teal);metric(s,"SELECT","current-day measurements",955,235,260,lime);metric(s,"COMPLETE","when STOP lacks evidence",955,365,260,orange);metric(s,"ABSTAIN","under group shift",955,495,260,red);foot(s,"Model fitting, calibration, and protected testing remain disjoint");
}
{
 const s=deck.slides.add();s.background.fill=bg;head(s,5,"Effect recall across external datasets","Canonical policy; group means across decision rounds 2 and 3");const ch=s.charts.add("bar",{position:{left:90,top:225,width:760,height:380},categories:["Phase-1","Brown","Tipping"],series:[{name:"Maximum variance",values:[99.02,93.36,98.01],fill:teal}],hasLegend:false,dataLabels:{showValue:true,position:"outEnd",numberFormatCode:'0.00"%"'},yAxis:{min:90,max:101,majorGridlines:{style:"solid",fill:line,width:1}}});applyPresentationChartFont(ch,{fontFamily:font});metric(s,"97.87%","group-weighted pooled recall",910,290,280,lime);metric(s,"32.04%","pooled effect precision",910,445,280,orange);foot(s,"Conformal protection prioritizes false-negative control, so precision is intentionally lower");s.speakerNotes.text="Computed from frozen protected traces in artifacts/act_v3 and independently recomputed by scripts/audit_gates_act_core.py.";
}
{
 const s=deck.slides.add();s.background.fill=bg;head(s,6,"Pooled paired acquisition comparison","Maximum-variance recall advantage; percentage points");const ch=s.charts.add("bar",{position:{left:85,top:225,width:770,height:370},categories:["Effect-weighted","Maximin","Fixed sentinel","Random"],series:[{name:"Recall advantage",values:[0.399,0.508,2.459,1.666],fill:teal}],hasLegend:false,dataLabels:{showValue:true,position:"outEnd",numberFormatCode:'0.000'},xAxis:{min:0,max:3.0,majorGridlines:{style:"solid",fill:line,width:1}}});applyPresentationChartFont(ch,{fontFamily:font});txt(s,"SIGNIFICANT",930,250,250,42,24,lime,true);txt(s,"Fixed: p = 0.00187\nRandom: p = 0.00318",930,305,260,80,21,fg,true);txt(s,"UNRESOLVED",930,445,250,38,22,orange,true);txt(s,"Effect-weighted\nMaximin",930,490,250,70,20,fg);foot(s,"NRMSE was lower than every comparator; no universal recall-superiority claim");s.speakerNotes.text="Paired by compound group across 76 protected groups. Exact sign-flip tests and group bootstrap intervals are in artifacts/act/canonical/paired_comparisons.csv.";
}
{
 const s=deck.slides.add();s.background.fill=bg;head(s,7,"Imaging stress tests failed closed","Independent real-image studies; no invented MEA pairing");const ch=s.charts.add("bar",{position:{left:80,top:225,width:760,height:370},categories:["Lab A","Lab B"],series:[{name:"Lab-A-only LR-ASPP",values:[0.968,0.942],fill:teal},{name:"Published multi-lab SegFormer",values:[0.960,0.960],fill:lime}],hasLegend:true,legend:{position:"bottom"},dataLabels:{showValue:true,position:"outEnd",numberFormatCode:"0.000"},yAxis:{min:0.90,max:0.99,majorGridlines:{style:"solid",fill:line,width:1}}});applyPresentationChartFont(ch,{fontFamily:font});metric(s,"0.673","OOC protected AP",900,245,280,teal);metric(s,"0%","authorized image PASS",900,405,280,red);foot(s,"OOC: 3,072 images and 59 dates · brain organoids: 1,407 images and 64 specimens");s.speakerNotes.text="OOC: Zenodo 10203721. Brain organoids and published SegFormer predictions: Zenodo 10301912 and doi:10.1038/s41597-024-03330-z. Lab-B release coverage is zero.";
}
{
 const s=deck.slides.add();s.background.fill=bg;head(s,8,"The defensible contribution","High-recall adaptive measurement with an executable safety boundary");bullets(s,["Adopt the strongest measured acquisition rule, even when it is the baseline","Protect biological-effect recall under strict compound-group separation","Separate information efficiency from actual laboratory savings","Expose imaging failures without claiming a multimodal system"],90,220,1080);txt(s,"Next: preregistered prospective shadow deployment on complete plates",90,535,1090,66,25,lime,true,"center");foot(s,"Released now: adaptive selection, uncertainty, COMPLETE, and ABSTAIN");
}
await fs.mkdir(build,{recursive:true});await fs.mkdir(path.dirname(finalPath),{recursive:true});await fs.mkdir(path.dirname(validatedPath),{recursive:true});
for(const [i,s] of deck.slides.items.entries()){const b=await deck.export({slide:s,format:"png",scale:1});await fs.writeFile(path.join(build,`slide-${String(i+1).padStart(2,"0")}.png`),new Uint8Array(await b.arrayBuffer()))}
const m=await deck.export({format:"webp",montage:true});await fs.writeFile(path.join(build,"montage.webp"),new Uint8Array(await m.arrayBuffer()));
const candidate=path.join(build,"candidate.pptx");await(await PresentationFile.exportPptx(deck)).save(candidate);
await finalizePresentation({explicitTotalSlideCount:8,requiredNativeTableOwnerSlides:[],requiredNativeChartOwnerSlides:[5,6,7],materializeLiteralChartWorkbooks:true,workspaceDir:root,candidatePath:candidate,finalPath:validatedPath,pythonExecutable:py,integrityValidatorPath:path.join(skill,"container_tools","inspect_presentation_package_integrity.py"),layoutValidatorPath:path.join(skill,"container_tools","inspect_presentation_layout_geometry.py"),layoutArgs:["--expected-slide-size-emu","12192000,6858000","--validate-bullet-geometry","--validate-heading-fit"],fontPolicy:{basis:"design",families:[font]},verifyArtifactToolImport:true,receiptPath:path.join(build,"validation.json")});
await fs.copyFile(validatedPath,finalPath);
await fs.rm(validatedPath);
console.log(finalPath);
