const el=id=>document.getElementById(id);
async function extract(file){
 if(file.size>5000000)throw Error("File exceeds 5 MB. Paste the relevant sections instead.");
 const ext=file.name.split(".").pop().toLowerCase();
 if(ext==="txt")return file.text();
 const bytes=new Uint8Array(await file.arrayBuffer());
 if(ext==="docx"){
   const docs=fflate.unzipSync(bytes,{filter:x=>x.name==="word/document.xml"&&x.originalSize<10000000});
   if(!docs["word/document.xml"])throw Error("Cannot read this DOCX. Paste the text instead.");
   const xml=new DOMParser().parseFromString(new TextDecoder().decode(docs["word/document.xml"]),"application/xml");
   return Array.from(xml.getElementsByTagNameNS("*","p"),p=>Array.from(p.getElementsByTagNameNS("*","t"),t=>t.textContent).join("")).join("\n");
 }
 if(ext!=="pdf")throw Error("Choose PDF, DOCX or TXT.");
 const pdf=await import("./pdf.min.mjs");
 pdf.GlobalWorkerOptions.workerSrc=new URL("pdf.worker.min.mjs",location.href).href;
 const task=pdf.getDocument({data:bytes,isEvalSupported:false}); const book=await task.promise;
 try{
   if(book.numPages>12)throw Error("Use a résumé with 12 pages or fewer.");
   let text="";
   for(let n=1;n<=book.numPages;n++){
     const content=await (await book.getPage(n)).getTextContent();
     for(const item of content.items)if(item.str!==undefined)text+=item.str+(item.hasEOL?"\n":" ");
     text+="\n";
   }
   return text;
 }finally{await task.destroy()}
}
el('file').onchange=async function(){
 const file=this.files[0]; if(!file)return;
 const control=el('controls');
 control.disabled=true;
 const sample=el('filename').textContent==="Fictional example";
 if(sample&&el('job').value===el('job').dataset.sample){el('job').value="";el('extra').value=""}
 el('report').hidden=true;
 el('status').textContent="Reading file";
 el('message').textContent="Extracting résumé text…";
 try{
   const text=(await extract(file)).trim();
   if(!text)throw Error("No text found. Scanned images need OCR first. Paste the text instead.");
   if(text.length>30000)throw Error("Use at most 30,000 characters. Paste the relevant text.");
   el('resume').value=text;
   el('resume').dispatchEvent(new Event('input',{bubbles:true}));
   el('editparts').open=true;
   el('filename').textContent=file.name;
   el('message').textContent="Text filled in. Check the order and headings, then analyze against your job description.";
 }catch(e){
   el("message").textContent=(/^(File exceeds|Cannot read|No text|Choose PDF|Use at most|Use a résumé)/.test(e.message)?e.message:"Cannot read this file. Try an unlocked text PDF, DOCX or TXT.")+" Previous résumé text unchanged.";
 }finally{
   control.disabled=false;this.value="";el("status").textContent="Check your inputs";
 }
};


