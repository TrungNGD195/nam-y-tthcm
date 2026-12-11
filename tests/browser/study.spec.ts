import { test, expect, type Page } from '@playwright/test';
import { readFileSync } from 'node:fs';
const bank=JSON.parse(readFileSync(new URL('../../src/subjects/tthcm/bank.json',import.meta.url),'utf8'));
const qmap=new Map<string,any>(bank.questions.map((q:any)=>[q.id,q]));
const key='nam-y:progress:v2:tthcm';
const readProgress=(page:Page)=>page.evaluate(key=>JSON.parse(localStorage.getItem(key)!),key);

test('practice: hint, independent grading, reload, result and review',async({page})=>{
  const errors:string[]=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('/#/mon/tthcm/chuong/2');
  await page.locator('[data-action=start]').click();
  await expect(page).toHaveURL(/lam-bai/);
  let p=await readProgress(page);
  const first=p.activeSession.items[0];const q=qmap.get(first.questionId)!;
  const optionOrder=await page.locator('[data-action=choose]').evaluateAll(els=>els.map(el=>(el as HTMLElement).dataset.option));
  await page.locator('[data-action=hint]').click();
  await page.locator(`[data-option="${q.correctOptionId}"]`).click();
  await page.keyboard.press('Enter');
  await expect(page.locator('.feedback-title')).toContainText('Đúng với gợi ý');
  await page.keyboard.down('Enter'); // Held key must not skip a question.
  await page.keyboard.up('Enter');
  await page.reload();
  p=await readProgress(page);
  // The extra deliberate press above may advance one item, but the first stays graded exactly once.
  expect(p.records[first.questionId].seen).toBe(1);
  expect(p.records[first.questionId].lastOutcome).toBe('assisted');
  expect(p.activeSession.items[0].optionOrder).toEqual(optionOrder);
  const cursor=p.activeSession.cursor;const second=qmap.get(p.activeSession.items[cursor].questionId)!;
  if(cursor===0){await page.locator('[data-action=next]').click();}
  const current=(await readProgress(page)).activeSession;
  const next=qmap.get(current.items[current.cursor].questionId)!;
  const incorrect=next.options.find((o:any)=>o.id!==next.correctOptionId).id;
  await page.locator(`[data-option="${incorrect}"]`).click();
  await page.locator('[data-action=check]').click();
  await expect(page.locator('.feedback-title')).toContainText('Chưa đúng');
  await page.locator('[data-action=finish]').click();
  await expect(page.getByRole('dialog')).toBeVisible();
  await page.locator('[data-action=submit]').click();
  await expect(page).toHaveURL(/ket-qua/);
  expect((await readProgress(page)).history).toHaveLength(1);
  await page.locator('[data-action=result-filter][data-value=wrong]').click();
  await expect(page.locator('.result-item')).not.toHaveCount(0);
  await page.goto('/#/mon/tthcm/can-on');
  await expect(page.locator('.review-item')).toHaveCount(10);
  expect(second).toBeTruthy();
  expect(errors).toEqual([]);
});

test('quiz keyboard Enter is a separate action; key repeat cannot auto advance',async({page})=>{
  await page.goto('/#/mon/tthcm/chuong/1');await page.locator('[data-action=start]').click();
  await page.keyboard.press('1');
  await page.keyboard.down('Enter');
  await expect(page.locator('.feedback')).toBeVisible();
  await page.keyboard.down('Enter');
  expect((await readProgress(page)).activeSession.cursor).toBe(0);
  await page.keyboard.up('Enter');
  await page.keyboard.press('Enter');
  expect((await readProgress(page)).activeSession.cursor).toBe(1);
});

test('TTHCM exam shows feedback after check or Enter, saves it and auto-submits on original deadline',async({page})=>{
  await page.clock.install();
  await page.goto('/#/mon/tthcm/thi-thu');await page.selectOption('#exam-minutes','15');
  await page.locator('[data-kind=sample]').click();
  await expect(page.locator('[data-action=hint]')).toHaveCount(0);
  await expect(page.locator('.feedback')).toHaveCount(0);
  await expect(page.locator('[data-action=check]')).toBeDisabled();
  let p=await readProgress(page);expect(p.activeSession.items).toHaveLength(20);
  const q=qmap.get(p.activeSession.items[0].questionId)!;
  await page.locator(`[data-option="${q.correctOptionId}"]`).click();
  await expect(page.locator('.feedback')).toHaveCount(0);
  await expect(page.locator('[data-action=check]')).toBeEnabled();
  await page.reload();
  await expect(page.locator(`[data-option="${q.correctOptionId}"]`)).toHaveAttribute('aria-checked','true');
  await expect(page.locator('.feedback')).toHaveCount(0);
  await page.keyboard.press('Enter');
  await expect(page.locator('.feedback')).toBeVisible();
  p=await readProgress(page);expect(p.records[q.id].seen).toBe(1);const deadline=p.activeSession.deadline;
  await page.reload();
  p=await readProgress(page);expect(p.activeSession.deadline).toBe(deadline);
  await expect(page.locator(`[data-option="${q.correctOptionId}"]`)).toHaveAttribute('aria-checked','true');
  await expect(page.locator('.feedback')).toBeVisible();
  await page.clock.fastForward(16*60_000);
  await expect(page).toHaveURL(/ket-qua/);
  p=await readProgress(page);expect(p.history).toHaveLength(1);expect(p.history[0].correct).toBe(1);expect(p.activeSession).toBeNull();
  await page.reload();expect((await readProgress(page)).history).toHaveLength(1);
});

test('keyword search ignores diacritics and focus survives typing',async({page})=>{
  await page.goto('/#/mon/tthcm/keyword');
  await page.locator('#keyword-search').pressSequentially('khong tu');
  const card=page.locator('.keyword-card[data-concept=confucius]');
  await expect(card).toBeVisible();
  await expect(card.locator('h3')).toContainText('Khổng Tử');
  await expect(page.locator('#keyword-search')).toBeFocused();
  await expect(card.locator('.reveal')).toHaveCount(0);
  await card.locator('[data-action=reveal]').click();
  await expect(card.locator('.reveal')).toContainText('tu dưỡng đạo đức cá nhân');
  await page.locator('#keyword-search').fill('KHÔNG CÓ CỤM NÀY 1234');
  await expect(page.locator('.empty-state')).toBeVisible();
  await page.locator('[data-action=clear-search]').click();
  expect(await page.locator('.keyword-card').count()).toBeGreaterThan(30);
});

test('progress export/import round trip and invalid JSON are handled',async({page})=>{
  await page.goto('/#/mon/tthcm/chuong/1');await page.locator('[data-action=start]').click();
  await expect(page.locator('[data-action=skip]')).toHaveCount(0);
  await page.locator('[data-action=choose]').first().click();
  await page.locator('[data-action=check]').click();
  const original=await readProgress(page);
  await page.goto('/#/mon/tthcm/nguon');
  const downloaded=page.waitForEvent('download');await page.locator('[data-action=export]').click();
  expect((await downloaded).suggestedFilename()).toMatch(/nam-y-tien-do/);
  await page.locator('[data-action=reset]').click();await page.locator('[data-action=confirm-reset]').click();
  expect(Object.keys((await readProgress(page)).records)).toHaveLength(0);
  await page.locator('#import-file').setInputFiles({name:'progress.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(original))});
  await page.locator('[data-action=confirm-import]').click();
  expect((await readProgress(page)).records).toEqual(original.records);
  await page.locator('#import-file').setInputFiles({name:'bad.json',mimeType:'application/json',buffer:Buffer.from('{oops')});
  await expect(page.locator('#toasts')).toContainText('không đúng định dạng');
});

test('blocked localStorage still permits a full practice interaction',async({page})=>{
  await page.addInitScript(()=>{Storage.prototype.setItem=function(){throw new Error('Storage blocked');};});
  await page.goto('/#/mon/tthcm/chuong/1');await page.locator('[data-action=start]').click();
  await expect(page.locator('.warning-banner')).toContainText('chưa cho lưu');
  await page.locator('[data-action=choose]').first().click();
  await page.locator('[data-action=check]').click();
  await expect(page.locator('.feedback')).toBeVisible();
  await page.locator('[data-action=save-exit]').click();
  await expect(page.locator('.continue-banner')).toBeVisible();
});

test('wrong-answer report flags question, persists on reload, appears in review/sources, and can be removed',async({page})=>{
  await page.goto('/#/mon/tthcm/chuong/1');
  await page.locator('[data-action=start]').click();
  await expect(page).toHaveURL(/lam-bai/);
  const qid=(await readProgress(page)).activeSession.items[0].questionId;
  const q=qmap.get(qid)!;
  const alt=q.options.find((o:any)=>o.id!==q.correctOptionId)!;
  await page.locator('[data-action=open-report]').first().click();
  await expect(page.getByRole('dialog')).toBeVisible();
  await page.locator(`input[name=report-suggested][value="${alt.id}"]`).check();
  await page.locator('#report-note').fill('Kiểm tra lại theo giáo trình 2019');
  await page.locator('[data-action=save-report]').click();
  await expect(page.locator('.report-notice')).toBeVisible();
  await expect(page.locator('.report-notice')).toContainText('Kiểm tra lại theo giáo trình 2019');
  await expect(page.locator('.question-head')).toContainText('ĐÃ BÁO ĐÁP ÁN SAI');
  await page.reload();
  await expect(page.locator('.report-notice')).toBeVisible();
  await page.goto('/#/mon/tthcm/can-on');
  await expect(page.locator('.reported-panel')).toBeVisible();
  await expect(page.locator('.reported-item')).toHaveCount(1);
  await page.goto('/#/mon/tthcm/nguon');
  await expect(page.locator('.reported-item')).toHaveCount(1);
  await page.locator('[data-action=remove-report]').click();
  await expect(page.locator('.reported-panel')).toHaveCount(0);
  expect((await readProgress(page)).reports?.[qid]).toBeUndefined();
});

test('answer sound effects play for correct/incorrect answers and mute toggle persists',async({page})=>{
  const errors:string[]=[];page.on('pageerror',e=>errors.push(e.message));
  await page.addInitScript(()=>{
    (window as any).__oscCalls=0;
    const orig=AudioContext.prototype.createOscillator;
    AudioContext.prototype.createOscillator=function(){
      (window as any).__oscCalls++;
      return orig.apply(this,arguments as any);
    };
  });
  await page.goto('/#/mon/tthcm/chuong/1');
  await page.locator('[data-action=start]').click();
  await expect(page.locator('[data-action=toggle-sound]')).toHaveAttribute('aria-pressed','true');
  let p=await readProgress(page);
  const q1=qmap.get(p.activeSession.items[0].questionId)!;
  await page.locator(`[data-option="${q1.correctOptionId}"]`).click();
  await page.locator('[data-action=check]').click();
  const afterCorrect=await page.evaluate(()=>(window as any).__oscCalls);
  expect(afterCorrect).toBeGreaterThan(0);

  await page.locator('[data-action=next]').click();
  p=await readProgress(page);
  const q2=qmap.get(p.activeSession.items[1].questionId)!;
  const wrong=q2.options.find((o:any)=>o.id!==q2.correctOptionId).id;
  await page.locator(`[data-option="${wrong}"]`).click();
  await page.locator('[data-action=check]').click();
  const afterWrong=await page.evaluate(()=>(window as any).__oscCalls);
  expect(afterWrong).toBeGreaterThan(afterCorrect);

  await page.locator('[data-action=toggle-sound]').click();
  await expect(page.locator('[data-action=toggle-sound]')).toHaveAttribute('aria-pressed','false');
  await page.reload();
  await expect(page.locator('[data-action=toggle-sound]')).toHaveAttribute('aria-pressed','false');
  await page.locator('[data-action=next]').click();
  p=await readProgress(page);
  const q3=qmap.get(p.activeSession.items[2].questionId)!;
  await page.locator(`[data-option="${q3.correctOptionId}"]`).click();
  await page.locator('[data-action=check]').click();
  await expect(page.locator('.feedback')).toBeVisible();
  expect(await page.evaluate(()=>(window as any).__oscCalls)).toBe(0);
  expect(errors).toEqual([]);
});

test('dedicated LMS study mode lists 95 LMS-only questions and runs a practice session',async({page})=>{
  const errors:string[]=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('/#/mon/tthcm/');
  await expect(page.locator('.sidebar a[href="#/mon/tthcm/lms"]')).toContainText('95');
  await page.locator('.sidebar a[href="#/mon/tthcm/lms"]').click();
  await expect(page).toHaveURL(/#\/mon\/tthcm\/lms$/);
  await expect(page.locator('h1')).toHaveText('Ôn riêng bộ câu LMS');
  await expect(page.locator('[data-lms-chapter]')).toHaveCount(6);
  await page.locator('[data-action=count][data-value="9999"]').click();
  await page.locator('[data-action=start-lms]').click();
  await expect(page).toHaveURL(/#\/mon\/tthcm\/lam-bai$/);
  const p=await readProgress(page);
  expect(p.activeSession.items).toHaveLength(95);
  for(const item of p.activeSession.items){
    const q=qmap.get(item.questionId)!;
    expect(q.sources.some((s:any)=>s.sourceId==='lms'||s.sourceId==='azota-n6fnzo')).toBe(true);
  }
  expect(errors).toEqual([]);
});

for(const viewport of [{width:1366,height:768},{width:1920,height:1080},{width:390,height:844},{width:683,height:384}]){
  test(`layout and navigation at ${viewport.width}×${viewport.height}`,async({page})=>{
    await page.setViewportSize(viewport);await page.goto('/#/mon/tthcm/');
    await expect(page.locator('.chapter-card')).toHaveCount(6);
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBe(true);
    await page.screenshot({path:`test-results/home-${viewport.width}.png`,fullPage:true});
    if(viewport.width<900){await page.getByRole('button',{name:'Mở menu',exact:true}).click();await expect(page.locator('.sidebar')).toHaveClass(/open/);}
    await page.locator('.sidebar a[href="#/mon/tthcm/con-so"]').click();
    await expect(page.locator('h1')).toHaveText('Con số cần nhớ');
    await page.selectOption('#number-tag','count');
    await page.locator('[data-action=start]').click();
    await expect(page.locator('.question-card')).toBeVisible();
    expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBe(true);
    await page.screenshot({path:`test-results/question-${viewport.width}.png`,fullPage:true});
    await page.reload();await expect(page.locator('.question-card')).toBeVisible();
  });
}
