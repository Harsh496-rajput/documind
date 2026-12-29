const $=id=>document.getElementById(id);const root=document.documentElement;try{root.dataset.theme=localStorage.getItem('documind-theme')||'dark'}catch{}$('theme').onclick=()=>{root.dataset.theme=root.dataset.theme==='light'?'dark':'light';try{localStorage.setItem('documind-theme',root.dataset.theme)}catch{}};
let inputs = [];
function resetResult() {
  $('fields').replaceChildren();
  $('text').value = '';
  $('export').disabled = true;
  inputs = [];
}
$('file').onchange = () => {
  resetResult();
  $('status').textContent = $('file').files.length ? 'Ready to extract fields.' : 'Choose a PDF.';
};
$('form').onsubmit = async e => {
  e.preventDefault();
  const f = $('file').files[0];
  if (!f) return;
  resetResult();
  if(f.size>3000000){$('status').textContent='Maximum 3 MB';return}const button=e.target.querySelector('button');button.disabled=$('file').disabled=true;$('status').textContent='Extracting…';try{const body=new FormData();body.append('file',f);const r=await fetch('/api/extract',{method:'POST',body});const data=await r.json();if(!r.ok)throw Error(data.error||'Extraction failed');for(const [key,value] of Object.entries(data.fields)){const label=document.createElement('label');label.textContent=key.replaceAll('_',' ');const input=document.createElement('input');input.value=value;label.append(input);$('fields').append(label);inputs.push([key,input])}$('text').value=data.text;$('status').textContent=data.pages+' pages processed. Review and correct extracted fields.';$('export').disabled=false}catch(err){$('status').textContent=err.message}finally{button.disabled=$('file').disabled=false}};const quote=v=>'"'+( /^[\s]*[=+@-]/.test(v)?"'"+v:v).replaceAll('"','""')+'"';$('export').onclick=()=>{const csv=inputs.map(([k])=>quote(k)).join(',')+'\n'+inputs.map(([,v])=>quote(v.value)).join(',');const u=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));const a=document.createElement('a');a.href=u;a.download='invoice.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};