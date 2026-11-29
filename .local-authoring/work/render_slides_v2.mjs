import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,PresentationFile} from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=path.resolve('.');
const out=path.join(root,'work','slide-renders');await fs.mkdir(out,{recursive:true});
const presentation=await PresentationFile.importPptx(await FileBlob.load(path.join(root,'work','Webinar-slides-draft.pptx')));
for(let i=0;i<presentation.slides.items.length;i++){
 const bytes=await presentation.export({slide:presentation.slides.getItem(i),format:'png',scale:1.4});
 await fs.writeFile(path.join(out,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await bytes.arrayBuffer()));
 console.log('Rendered '+(i+1));
}
