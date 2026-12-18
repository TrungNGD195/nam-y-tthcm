import { test,expect } from '@playwright/test';
import {readFileSync} from 'node:fs';
const documents=JSON.parse(readFileSync(new URL('../../src/subjects/xu-ly-anh/documents.json',import.meta.url),'utf8'));
const solutions=JSON.parse(readFileSync(new URL('../../src/subjects/xu-ly-anh/solutions.json',import.meta.url),'utf8'));

test('theory renders complete responses, corrected formulas, true-false reasons and MATLAB code',async({page})=>{
  const errors:string[]=[];page.on('pageerror',e=>errors.push(e.message));
  for(const id of ['bank-2-2','bank-2-6','uyen-6-L9','uyen-7-L5']){
    const item=solutions.items.find((i:any)=>i.id===id);
    await page.goto('/#/mon/xu-ly-anh/bai/'+id);
    await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
    await expect(page.locator('.theory-answer h2')).toHaveText('Câu trả lời');
    await expect(page.locator('.theory-answer-part')).toHaveCount(item.steps.length);
    for(let n=0;n<item.steps.length;n++){
      const expected=item.steps[n].text.split('\n').map((line:string)=>line.replace(/^[•\-]\s*/,'').trim()).filter(Boolean);
      await expect(page.locator('.theory-answer-part').nth(n).locator('.theory-points li')).toHaveText(expected);
    }
    await expect(page.locator('.theory-answer .solution-step,.katex-error')).toHaveCount(0);
    await expect(page.locator('.recall-keywords mark').first()).toBeVisible();
    if(id==='bank-2-2'){
      await expect(page.locator('.source-correction')).toContainText('225');
      await expect(page.locator('.theory-answer .katex').first()).toBeVisible();
      await page.screenshot({path:'test-results/theory-complete-answer.png',fullPage:true});
    }
    if(id==='uyen-7-L5')await expect(page.locator('.theory-answer pre')).toContainText('padarray');
  }
  expect(errors).toEqual([]);
});

test('desktop gives two obvious study entrances and all four point groups',async({page})=>{
  await page.goto('/#/mon/xu-ly-anh');
  await page.locator('.skip-link').focus();await page.locator('.skip-link').press('Enter');
  await expect(page.locator('#main')).toBeFocused();await expect(page).toHaveURL(/#\/mon\/xu-ly-anh$/);
  await expect(page.locator('.solution-area')).toHaveCount(3);
  for(const start of await page.locator('.solution-area .btn').all()){
    const box=await start.boundingBox();expect(box!.y+box!.height).toBeLessThan(768);
  }
  await expect(page.locator('.exam-map')).toContainText('Đạo đức');
  await expect(page.locator('.course-scope')).toContainText('Chưa thấy bộ câu hỏi/đáp án đạo đức');
  await page.screenshot({path:'test-results/image-processing-home.png',fullPage:true});
  await page.getByRole('link',{name:'Vào giải ngân hàng',exact:false}).click();
  await expect(page.locator('.solution-group')).toHaveCount(4);
  await expect(page.locator('.solution-group').first()).toContainText('14 câu/bài');
  await page.locator('.solution-group').first().click();await expect(page.locator('.solution-row')).toHaveCount(14);
  await page.locator('.solution-row').first().click();await expect(page.locator('.worked-answer')).toHaveCount(0);
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
  await expect(page.locator('.worked-answer mark').first()).toBeVisible();
  await page.getByRole('button',{name:'Cần ôn',exact:false}).click();
  await page.reload();await expect(page.getByRole('button',{name:'Cần ôn',exact:false})).toHaveAttribute('aria-pressed','true');
  await page.locator('.sidebar').getByRole('link',{name:'Cần ôn lại',exact:false}).click();
  await expect(page.locator('.solution-row')).toHaveCount(1);
});

test('real exams section lists all 13 exams with original scans and rendered exam-paper solutions',async({page})=>{
  const errors:string[]=[];page.on('pageerror',error=>errors.push(error.message));
  await page.goto('/#/mon/xu-ly-anh/giai-de');
  await expect(page.locator('.solution-group')).toHaveCount(13);
  await page.locator('.solution-group').first().click();
  await expect(page).toHaveURL(/#\/mon\/xu-ly-anh\/giai-de\/de-01$/);
  const origImg=page.locator('.original-problem img').first();
  await expect(origImg).toBeVisible();
  await expect.poll(()=>origImg.evaluate((img:HTMLImageElement)=>img.complete&&img.naturalWidth>0)).toBe(true);
  await expect(page.locator('#exam-worked-answer')).toBeHidden();
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
  const solPages=page.locator('.answer-document-page img');
  await expect(solPages).toHaveCount(3);
  await expect.poll(()=>solPages.first().evaluate((img:HTMLImageElement)=>img.complete&&img.naturalWidth>=1000)).toBe(true);
  await page.goto('/#/mon/xu-ly-anh/giai-de/de-10');
  await expect(page.locator('.solved-heading h1')).toContainText('2025–2026');
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
  await expect(page.locator('.answer-document-page img')).toHaveCount(3);
  expect(errors).toEqual([]);
});

test('chapter lists combine theory and calculations with accent-insensitive keyword search',async({page})=>{
  await page.goto('/#/mon/xu-ly-anh/co-uyen');await expect(page.locator('.solution-group')).toHaveCount(7);
  await page.locator('.solution-group').filter({hasText:'Chương 7'}).click();await expect(page.locator('.solution-row')).toHaveCount(19);
  await page.locator('#solution-kind').selectOption('exercise');await expect(page.locator('.solution-row')).toHaveCount(11);
  await page.locator('#solution-search').fill('phan xa');await expect(page.locator('.solution-row')).toHaveCount(1);
  await page.locator('.solution-row').click();await expect(page.locator('.solved-heading h1')).toContainText('bất đối xứng');
  const images=page.locator('.original-problem img');await expect(images).toHaveCount(1);
  await expect.poll(()=>images.first().evaluate((img:HTMLImageElement)=>img.complete&&img.naturalWidth>0)).toBe(true);
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
  const pages=page.locator('.answer-document-page img');
  await expect(pages).toHaveCount(documents.items['uyen-7-T2'].pages.length);
  await expect.poll(()=>pages.first().evaluate((img:HTMLImageElement)=>img.complete&&img.naturalWidth>=1200)).toBe(true);
  await expect(page.locator('.worked-answer .solution-step')).toHaveCount(0);
  await expect(page.getByRole('link',{name:'Xem PDF tại bài này'})).toHaveAttribute('href',new RegExp('#page='+documents.items['uyen-7-T2'].answerStartPage+'$'));
  await page.screenshot({path:'test-results/image-processing-worked.png',fullPage:true});
});

test('numerical worked answers display real PDF screenshots and expose source corrections',async({page})=>{
  const errors:string[]=[];page.on('pageerror',error=>errors.push(error.message));
  for(const id of ['bank-3-3','bank-3-10','uyen-4-T3','uyen-6-T9','uyen-6-T11','uyen-7-T9']){
    await page.goto('/#/mon/xu-ly-anh/bai/'+id);
    await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
    const images=page.locator('.answer-document-page img');
    await expect(images).toHaveCount(documents.items[id].pages.length);
    await expect.poll(()=>images.first().evaluate((img:HTMLImageElement)=>img.complete&&img.naturalWidth>=1200)).toBe(true);
    const sources=await images.evaluateAll(els=>els.map(el=>(el as HTMLImageElement).getAttribute('src')));
    expect(sources.map(src=>src!.split('subjects/')[1])).toEqual(documents.items[id].pages.map((p:any)=>p.src.split('subjects/')[1]));
    await expect(page.locator('.worked-answer .solution-step,.worked-answer .katex')).toHaveCount(0);
    await page.locator('.solution-references summary').click();await expect(page.locator('.solution-references')).toContainText('trang PDF');
  }
  await page.goto('/#/mon/xu-ly-anh/bai/bank-3-10');
  await expect(page.locator('.source-correction')).toContainText('tập con');
  expect(errors).toEqual([]);
});

test('solution state stays separate from quiz progress when navigating between subjects',async({page})=>{
  await page.goto('/#/mon/xu-ly-anh/bai/uyen-3-T1');
  await page.getByRole('button',{name:'Đã nắm',exact:false}).click();
  const state=await page.evaluate(()=>localStorage.getItem('nam-y:solutions:v1:xu-ly-anh'));
  await page.locator('.sidebar').getByRole('link',{name:'Tư tưởng Hồ Chí Minh',exact:true}).click();
  await expect(page.locator('.chapter-card')).toHaveCount(6);
  await page.locator('.brand').click();await page.locator('[data-subject=xu-ly-anh] .subject-primary').click();
  await expect(page.locator('.solution-shortcuts')).toContainText('1/168');
  expect(await page.evaluate(()=>localStorage.getItem('nam-y:solutions:v1:xu-ly-anh'))).toBe(state);
});

test('unavailable browser storage keeps study usable and reports unsaved marks',async({page})=>{
  await page.addInitScript(()=>{Storage.prototype.setItem=()=>{throw new DOMException('Quota exceeded','QuotaExceededError');};});
  await page.goto('/#/mon/xu-ly-anh/bai/uyen-3-T1');
  await page.getByRole('button',{name:'Cần ôn',exact:false}).click();
  await expect(page.locator('.storage-notice')).toContainText('chưa lưu được');
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();await expect(page.locator('.worked-answer')).toBeVisible();
});

test('mobile can open menus and read wide matrices without page overflow',async({page})=>{
  await page.setViewportSize({width:390,height:844});
  await page.goto('/#/mon/xu-ly-anh/bai/uyen-6-T11');
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();await expect(page.locator('.answer-document-page img').first()).toBeVisible();
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  await page.getByRole('button',{name:'Mở menu',exact:true}).click();await expect(page.locator('.sidebar')).toHaveClass(/open/);
  await page.locator('.sidebar').getByRole('link',{name:'giải bài cô Uyên',exact:false}).click();await expect(page.locator('.solution-group')).toHaveCount(7);
});

test('PDF download and large-page links work while reveal and reading marks stay independent',async({page})=>{
  await page.goto('/#/mon/xu-ly-anh/bai/bank-3-1');
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
  const image=page.locator('.answer-document-page img').first();
  await expect.poll(()=>image.evaluate((img:HTMLImageElement)=>img.complete&&img.naturalWidth>0)).toBe(true);
  const large=page.locator('.answer-document-page>a').first();
  await expect(large).toHaveAttribute('href',(await image.getAttribute('src'))!);
  await expect(large).toHaveAttribute('target','_blank');
  const downloadPromise=page.waitForEvent('download');await page.getByRole('link',{name:'Tải PDF 67 bài'}).click();
  const download=await downloadPromise;expect(download.suggestedFilename()).toMatch(/\.pdf$/);expect(await download.failure()).toBeNull();
  await page.getByRole('button',{name:'Ẩn lời giải',exact:false}).click();await expect(page.locator('.answer-document-page')).toHaveCount(0);
  await page.getByRole('button',{name:'Đã nắm',exact:false}).click();await page.reload();
  await expect(page.getByRole('button',{name:'Đã nắm',exact:false})).toHaveAttribute('aria-pressed','true');
  await expect(page.locator('.answer-document-page')).toHaveCount(0);
});

test('exercise subpart buttons jump to their PDF heading and text exports explain each step',async({page})=>{
  await page.goto('/#/mon/xu-ly-anh/bai/uyen-6-T11');
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
  const buttons=page.locator('.answer-part-nav button');await expect(buttons).toHaveCount(7);
  const target=documents.items['uyen-6-T11'].parts.at(-1);
  await buttons.last().click();
  const img=page.locator(`.answer-document-page[data-document-page="${target.pdfPage}"] img`);
  await expect.poll(()=>img.evaluate((el:HTMLImageElement)=>el.complete&&el.naturalWidth>0)).toBe(true);
  await expect.poll(async()=>Math.abs(await img.evaluate((el:HTMLImageElement,offset:number)=>el.getBoundingClientRect().top+el.getBoundingClientRect().height*offset-16,target.top))).toBeLessThan(5);
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  const href=await page.getByRole('link',{name:'Bản văn bản',exact:true}).getAttribute('href');
  const res=await page.request.get(href!);expect(res.ok()).toBe(true);
  const text=await res.text();
  for(const label of ['Câu (a)','Câu (g)','Công thức:','Thực hiện:','Kết luận:'])expect(text).toContain(label);
  await page.screenshot({path:'test-results/worked-subpart.png'});
  await page.goto('/#/mon/xu-ly-anh/bai/uyen-7-L8');
  await expect(page.locator('.prompt-subpart')).toHaveCount(4);
  await page.getByRole('button',{name:'Mở lời giải',exact:false}).click();
  await expect(page.locator('.theory-statement')).toHaveCount(4);
});

test('theory questions keep new clauses and reference cards retain their original question',async({page})=>{
  await page.goto('/#/mon/xu-ly-anh/bai/uyen-4-L3');
  await expect(page.locator('.theory-focus')).toContainText('Chỉ hỏi phần mới');
  await expect(page.locator('.theory-prompt')).toContainText('mực đen K');
  await page.locator('.theory-source-original summary').click();
  await expect(page.locator('.theory-source-original')).toContainText('CMY khác mô hình RGB');
  await page.getByRole('button',{name:'Mở lời giải'}).click();
  await expect(page.locator('.theory-answer-part')).toHaveCount(1);
  await page.goto('/#/mon/xu-ly-anh/bai/uyen-4-L4');
  await expect(page.locator('.theory-focus')).toContainText('Nội dung đã hỏi');
  await expect(page.locator('.theory-focus a')).toHaveAttribute('href',/#\/mon\/xu-ly-anh\/bai\/uyen-lt-1-3$/);
  await page.getByRole('button',{name:'Xem câu trả lời đối chiếu'}).click();
  await expect(page.locator('.theory-response')).toContainText('HSV');
  await page.locator('.theory-focus a').click();
  await expect(page.locator('.solved-item')).toHaveAttribute('data-item-id','uyen-lt-1-3');
});
