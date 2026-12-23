import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { validateKhdl } from '../../scripts/content/khoa-hoc-du-lieu/validate.mjs';

const root = new URL('../../', import.meta.url);
const catalog = JSON.parse(readFileSync(new URL('src/subjects/catalog.json', root), 'utf8'));
const subject = catalog.find((s: any) => s.id === 'khoa-hoc-du-lieu');
const data = JSON.parse(readFileSync(new URL('src/subjects/khoa-hoc-du-lieu/solutions.json', root), 'utf8'));
data.documents = JSON.parse(readFileSync(new URL('src/subjects/khoa-hoc-du-lieu/documents.json', root), 'utf8'));

test('KHDL dataset passes full schema, sequential numbering, image asset, and exam checks', () => {
  assert.equal(subject.status, 'ready');
  assert.equal(subject.solutionPresentation, 'khdl-documents');
  validateKhdl(data, subject, (src: string) => existsSync(new URL('public/' + src, root)));
  assert.equal(data.coverage.theoryCalc, 75);
  assert.equal(data.coverage.python, 19);
  assert.equal(data.topics.length, 26);
  assert.equal(data.exams.length, 8);
  assert.equal(data.exams[0].isSample, true);
  assert.equal(data.exams[0].id, 'de-01');
});
