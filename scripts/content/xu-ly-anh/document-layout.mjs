import katex from 'katex';

export const escapeHtml=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
export const canonical=value=>Array.isArray(value)?value.map(canonical):value!==null&&typeof value==='object'?Object.fromEntries(Object.keys(value).sort().map(k=>[k,canonical(value[k])])):value;
const e=escapeHtml;
const math=tex=>katex.renderToString(tex,{displayMode:true,throwOnError:true,trust:false,output:'html'});
const text=value=>e(value)
  .replace(/([A-Za-zÀ-ỹ0-9∑∏′'\u0304]+)_\{([^}]+)\}/g,'$1<sub>$2</sub>')
  .replace(/([A-Za-z])_\(([0-9]+)\)/g,'$1<sub>($2)</sub>')
  .replace(/([A-Za-zÎ′'\u0304]+)_([A-Za-zÀ-ỹ0-9]+)\b/g,'$1<sub>$2</sub>')
  .replace(/\n/g,'<br>');

function richText(value){
  const rawLines=String(value??'').split('\n');
  if(!rawLines.some(l=>/^\s*•\s+/.test(l)))return text(value);
  const out=[];let list=null;
  for(const raw of rawLines){
    if(!raw.trim())continue;
    if(/^\s*•\s+/.test(raw)){
      if(!list){list=[];out.push(list);}
      list.push(text(raw.replace(/^\s*•\s+/,'')));
    }else if(list&&/^\s+/.test(raw)){
      list[list.length-1]+='<br>'+text(raw.trim());
    }else{
      list=null;
      out.push(`<p class="rich-line">${text(raw.trim())}</p>`);
    }
  }
  return out.map(chunk=>Array.isArray(chunk)?`<ul class="bullet-points">${chunk.map(li=>`<li>${li}</li>`).join('')}</ul>`:chunk).join('');
}

function isFillerResult(res=''){
  return /^(Thu được (ma trận|biểu đồ|hai ma trận|khối ảnh)|Biểu đồ tần suất h\(g\) gồm|Tổng hợp giá trị đầu ra của cả 7 bộ lọc)/i.test(res.trim());
}

function table(block){
  let headers=block.headers,rows=block.rows;
  let legend='';
  if(headers[0]==='cây con trái'&&headers[2]==='cây con phải'){
    const names=new Map();
    const key=value=>String(value).startsWith('(')?String(value).replace(/\s/g,''):`'${value}'`;
    rows=rows.map((r,i)=>{
      const left=key(r[0]),right=key(r[2]),node='N'+(i+1);
      const converted=[names.get(left)??r[0],r[1],names.get(right)??r[2],r[3],node,r[4]];
      names.set(`(${left},${right})`,node);return converted;
    });
    headers=['con trái','n trái','con phải','n phải','nút mới','n mới'];
    legend='<p class="table-note">N₁, N₂, … là các nút ghép lần lượt (nhánh trái = 0, nhánh phải = 1).</p>';
  }
  // Histogram and block-frequency tables use the horizontal layout of the supplied answer key.
  const transpose=rows.length<=10&&headers.length<=4&&/^(g|s|khối)/i.test(headers[0]);
  if(transpose){rows=headers.map((h,i)=>[h,...block.rows.map(row=>row[i])]);headers=null;}
  return `<figure class="data-table">${block.caption?`<figcaption>${text(block.caption)}</figcaption>`:''}${legend}<table>${headers?`<thead><tr>${headers.map(h=>`<th>${text(h)}</th>`).join('')}</tr></thead>`:''}<tbody>${rows.map(row=>`<tr>${row.map((v,i)=>`<${transpose&&i===0?'th':'td'}>${text(v)}</${transpose&&i===0?'th':'td'}>`).join('')}</tr>`).join('')}</tbody></table></figure>`;
}
function matrix(block){return `<figure class="matrix-figure"><div class="matrix-brackets"><table>${block.rows.map(row=>`<tr>${row.map(v=>`<td>${text(v)}</td>`).join('')}</tr>`).join('')}</table></div>${block.caption?`<figcaption>${text(block.caption)}</figcaption>`:''}</figure>`;}
function blockHtml(block){
  if(block.type==='table')return table(block);
  if(block.type==='matrix')return matrix(block);
  if(block.type==='formula')return `<div class="equation" data-tex="${e(block.tex)}">${math(block.tex)}</div>`;
  if(block.type==='code')return `<pre>${e(block.code)}</pre>`;
  throw new Error('Unexpected exercise block: '+block.type);
}
function blocksHtml(blocks=[]){
  let html='';
  for(let i=0;i<blocks.length;i++){
    if(blocks[i].type==='matrix'&&blocks[i+1]?.type==='matrix'){
      html+=`<div class="matrix-pair">${matrix(blocks[i])}${matrix(blocks[++i])}</div>`;
    }else html+=blockHtml(blocks[i]);
  }
  return html;
}

export function exerciseHtml(item,sources,images){
  const area=item.area==='bank'?`giải ngân hàng · ${item.points} điểm`:`giải bài cô Uyên · Chương ${item.chapter}`;
  const refs=item.references.map(r=>`${sources.find(s=>s.id===r.sourceId)?.title??r.sourceId}, trang PDF ${r.pdfPage}`).filter((r,i,a)=>a.indexOf(r)===i);
  const sections=[];
  for(const s of item.steps){
    if(sections.at(-1)?.title!==s.section)sections.push({title:s.section,steps:[]});
    sections.at(-1).steps.push(s);
  }
  let stepIndex=0;
  return `<header class="item-header"><p class="area">XỬ LÝ ẢNH · ${e(area)}</p><h1>Bài ${e(item.code)}. ${e(item.title)}</h1></header>
    <section class="problem"><h2>Đề bài</h2>${images.map((src,i)=>`<figure class="prompt-figure"><img src="${src}" alt="Đề gốc bài ${e(item.code)}, phần ${i+1}"></figure>`).join('')}</section>
    <section class="answer-start"><h2>BÀI GIẢI · Bài ${e(item.code)}</h2>
    ${item.note?`<aside class="correction"><strong>Lưu ý dữ kiện / quy ước:</strong> ${text(item.note)}</aside>`:''}
    ${sections.map(group=>`<section class="answer-part"><h3 class="part-heading">${e(group.title)}</h3>${group.steps.map((s,i)=>{
      const idx=stepIndex++;
      const heading=group.steps.length>1?`<h4>Bước ${i+1}. ${text(s.lead)}</h4>`:`<p class="step-lead"><strong>${text(s.lead)}</strong></p>`;
      const showResult=s.result&&s.result!==s.text&&(!s.blocks?.length||!isFillerResult(s.result));
      return `<section class="answer-step" data-step="${idx}">${heading}
      ${s.formula?`<div class="equation" data-tex="${e(s.formula)}">${math(s.formula)}</div>`:''}
      ${s.substitution?`<div class="substitution">${richText(s.substitution)}</div>`:''}
      ${s.text?`<div class="explanation-text">${richText(s.text)}</div>`:''}
      ${blocksHtml(s.blocks)}
      ${showResult?(/^\s*•\s+/m.test(s.result)?`<div class="result"><strong>⇒ Kết luận:</strong>${richText(s.result)}</div>`:`<p class="result"><strong>⇒ Kết luận:</strong> ${text(s.result)}</p>`):''}</section>`;
    }).join('')}</section>`).join('')}
    <section class="references"><h3>Nguồn đối chiếu</h3><ul>${refs.map(r=>`<li>${e(r)}</li>`).join('')}</ul></section></section>`;
}

export const printCss=`
@page{size:A4;margin:15mm 15mm 16mm}
*{box-sizing:border-box}html{background:white;color:#111}body{margin:0;font-family:'Times New Roman','Liberation Serif',serif;font-size:13pt;line-height:1.45}
h1{font-size:18pt;line-height:1.3;margin:4pt 0 10pt}h2{font-size:16pt;margin:8pt 0 8pt}h3{font-size:14pt;line-height:1.35;margin:12pt 0 6pt;break-after:avoid-page}p{margin:5pt 0;orphans:3;widows:3}.area{font-family:Arial,sans-serif;font-size:9.5pt;letter-spacing:.25pt;color:#3c5147}.item-header{border-bottom:1pt solid #555;padding-bottom:6pt}.prompt-figure{margin:8pt 0;break-inside:avoid}.prompt-figure img{display:block;max-width:100%;max-height:225mm;object-fit:contain;margin:0 auto}.answer-start{break-before:page}.answer-start>h2{text-align:center;margin-top:0;margin-bottom:10pt}.correction{padding:6pt 10pt;border-left:2pt solid #555;background:#f4f4f4;font-size:11.5pt;margin:8pt 0;break-inside:avoid}.equation{text-align:center;font-size:12.5pt;margin:4pt 0 7pt;padding:2pt 0;break-inside:avoid}.katex-display{margin:.25em 0}.katex{font-size:1.03em}.step-lead{margin:5pt 0 4pt;break-after:avoid-page}.substitution{margin:5pt 0 7pt;line-height:1.5}.explanation-text{margin:6pt 0;line-height:1.48}.bullet-points{margin:3pt 0 5pt;padding-left:15pt;list-style:disc}.bullet-points li{margin:2.5pt 0;line-height:1.46;orphans:3;widows:3}.rich-line{margin:3pt 0}.result{font-weight:normal;margin:7pt 0;line-height:1.46}.figure{margin:7pt 0 10pt;max-width:100%}figure{margin:7pt 0 10pt;max-width:100%}figcaption{font-style:italic;text-align:center;font-size:11.5pt;margin:3pt 0}.matrix-figure{display:flex;align-items:center;flex-direction:column;break-inside:avoid}.matrix-brackets{display:inline-block;position:relative;padding:3pt 8pt;border-left:1.3pt solid #111;border-right:1.3pt solid #111}.matrix-brackets:before,.matrix-brackets:after{content:'';position:absolute;inset:0;border-top:1.3pt solid #111;border-bottom:1.3pt solid #111;width:6pt}.matrix-brackets:before{left:0}.matrix-brackets:after{left:auto;right:0}.matrix-brackets table{border-collapse:collapse;font-size:11.5pt;font-variant-numeric:tabular-nums}.matrix-brackets td{padding:2pt 5pt;text-align:center;white-space:nowrap}.matrix-pair{display:flex;justify-content:space-evenly;align-items:flex-start;gap:12pt;break-inside:avoid}.matrix-pair>.matrix-figure{max-width:49%;flex:0 1 auto}.data-table{break-inside:avoid}.data-table table{border-collapse:collapse;margin:0 auto;max-width:100%;width:auto;font-size:11pt;text-align:center}.data-table th,.data-table td{border:.55pt solid #555;padding:2.5pt 5pt;overflow-wrap:anywhere}.data-table th{background:#f2f2f2;font-weight:bold}.data-table tr{break-inside:avoid}.data-table thead{display:table-header-group}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:10.5pt/1.4 Consolas,monospace;break-inside:avoid}.references{font-size:10pt;border-top:.5pt solid #aaa;margin-top:12pt;padding-top:5pt}.references h3{font-size:10.5pt;margin:4pt 0}.references ul{padding-left:15pt;margin:4pt 0}.cover{padding:40mm 8mm 0}.cover h1{font-size:28pt}.cover h2{font-size:20pt}.cover p{font-size:15pt;line-height:1.7}.cover .byline{margin-top:35pt;font-size:12pt;color:#444}
`;
export const sizingCss=`body{width:180mm}p{overflow-wrap:anywhere}.matrix-figure{font-size:11.5pt}.matrix-brackets table{font-size:inherit}.data-table{font-size:11pt}.data-table table{font-size:inherit}.table-note{font-size:10.5pt;font-style:italic}`;
export const teachingCss=`.part-heading{font-size:14.5pt;border-bottom:1pt solid #444;padding:4pt 0;margin:12pt 0 7pt;break-after:avoid-page}.answer-step h4{font-size:13pt;line-height:1.35;margin:8pt 0 4pt;break-after:avoid-page}.answer-step{margin-bottom:10pt}.answer-part>.answer-step:first-of-type h4,.answer-part>.answer-step:first-of-type .step-lead{margin-top:4pt}`;
