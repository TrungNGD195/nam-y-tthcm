import assert from 'node:assert/strict';

export function validateKhdl(data, subject, assetExists = () => true) {
  assert.equal(data.subjectId, subject.id);
  assert.equal(data.items.length, subject.questionCount);
  assert.equal(data.chapters.length, subject.chapterCount);

  const chapters = new Set(data.chapters.map((c) => c.number));
  const ids = new Set();
  const seqCounters = new Map();

  assert(Array.isArray(data.topics) && data.topics.length >= 10, 'Missing KHDL problem-type topics');
  const topicMap = new Map();
  const topicCounts = new Map();
  for (const t of data.topics) {
    assert(t.id && !topicMap.has(t.id), `Duplicate or missing topic id ${t.id}`);
    assert(['theory-calc', 'python'].includes(t.area), `Invalid topic area ${t.area}`);
    assert(chapters.has(t.chapter), `Invalid topic chapter ${t.chapter}`);
    assert(['high', 'medium', 'low'].includes(t.priority), `Invalid topic priority ${t.priority}`);
    assert(t.title?.length > 4 && t.summary?.length > 8, `Incomplete topic metadata for ${t.id}`);
    topicMap.set(t.id, t);
    topicCounts.set(t.id, 0);
  }

  for (const item of data.items) {
    assert(!ids.has(item.id), `Duplicate id ${item.id}`);
    ids.add(item.id);
    assert(chapters.has(item.chapter), `Invalid chapter ${item.chapter}`);
    assert(['theory-calc', 'python'].includes(item.area), `Invalid area ${item.area}`);
    const topic = topicMap.get(item.topicId);
    assert(topic, `Unknown topicId ${item.topicId} on ${item.id}`);
    assert.equal(topic.area, item.area, `Topic area mismatch on ${item.id}`);
    assert.equal(topic.chapter, item.chapter, `Topic chapter mismatch on ${item.id}`);
    topicCounts.set(topic.id, (topicCounts.get(topic.id) ?? 0) + 1);
    const key = `${item.area}:${item.chapter}`;
    const expectedSeq = (seqCounters.get(key) ?? 0) + 1;
    seqCounters.set(key, expectedSeq);
    assert.equal(item.code, `${item.chapter}.${expectedSeq}`, `Non-sequential code for ${item.id}`);
    assert(item.title.length > 5 && item.prompt.length > 10 && item.keywords.length > 0 && item.steps.length > 0);
  }

  for (const [tid, cnt] of topicCounts) {
    assert(cnt > 0, `Empty topic with 0 items: ${tid}`);
  }

  assert.equal(data.coverage.total, data.items.length);
  assert.equal(data.coverage.theoryCalc, data.items.filter((i) => i.area === 'theory-calc').length);
  assert.equal(data.coverage.python, data.items.filter((i) => i.area === 'python').length);
  assert.equal(data.coverage.exams, data.exams.length);
  assert(data.exams.length >= 3, 'Need at least sample + real exams');
  assert(data.exams.some((e) => e.isSample), 'Must mark sample exam');

  for (const exam of data.exams) {
    assert.equal(exam.questions.length, 5, `${exam.id}: exam must have 5 questions`);
    for (const q of exam.questions) {
      assert(ids.has(q.itemId), `${exam.id}: unknown itemId ${q.itemId}`);
    }
  }

  const docs = data.documents;
  assert(docs && docs.subjectId === data.subjectId, 'Missing KHDL documents manifest');
  assert(assetExists(docs.book.src), `Missing PDF book ${docs.book.src}`);
  assert(Number.isInteger(docs.book.pages) && docs.book.pages > 0);
  for (const item of data.items) {
    const doc = docs.items[item.id];
    assert(doc, `Missing rendered document for ${item.id}`);
    assert(doc.questionPages.length > 0, `Missing question image for ${item.id}`);
    assert(doc.answerPages.length > 0, `Missing answer image for ${item.id}`);
    assert(assetExists(doc.textSrc), `Missing text transcript ${doc.textSrc}`);
    for (const p of [...doc.questionPages, ...doc.answerPages]) {
      assert(p.src.startsWith(`subjects/${subject.id}/`), `Unsafe asset path ${p.src}`);
      assert(assetExists(p.src), `Missing image asset ${p.src}`);
      assert(Number.isInteger(p.width) && p.width >= 900 && Number.isInteger(p.height) && p.height > 100);
    }
  }
}
