import { test, expect } from '@playwright/test';

test('KHDL hub has 2 chapter-based areas (theory/calc & Python) + exam practice with image Q&A', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(e.message));

  await page.goto('/#/mon/khoa-hoc-du-lieu');
  await expect(page.locator('.khdl-areas .solution-area')).toHaveCount(3);

  // 1. Theory & Calc area -> Chapter 1 -> grouped by problem types & filter/practice single type
  await page.getByRole('link', { name: 'Vào Lý thuyết & Bài tính', exact: false }).click();
  await expect(page.locator('.solution-group')).toHaveCount(4);
  await expect(page.locator('.solution-group').first().locator('.khdl-topic-tag')).toHaveCount(5);
  await page.locator('.solution-group', { hasText: 'Chương 1' }).click();
  await expect(page.locator('.khdl-topic-section')).toHaveCount(5);
  await page.locator('[data-topic-chip=c1-ci]').click();
  await expect(page.locator('[data-active-topic=c1-ci]')).toBeVisible();
  await expect(page.locator('.solution-row')).toHaveCount(7);
  await page.locator('.solution-row').first().click();
  await expect(page.locator('.solution-breadcrumb')).toContainText('1/7');
  await expect(page.locator('.khdl-topic-badge')).toContainText('Dạng 1.4');
  await expect(page.locator('.khdl-question-pages img').first()).toBeVisible();
  await expect(page.locator('.answer-document-page')).toHaveCount(0);
  await page.locator('[data-khdl-action=reveal]').click();
  await expect(page.locator('.answer-document-page img').first()).toBeVisible();

  // Self-mark persists on reload
  await page.locator('[data-khdl-action=mark][data-state=known]').click();
  await page.reload();
  await expect(page.locator('[data-khdl-action=mark][data-state=known]')).toHaveAttribute('aria-pressed', 'true');

  // 2. Python code area -> Chapter 3 -> grouped into 3 chart types
  await page.goto('/#/mon/khoa-hoc-du-lieu/code-python');
  await expect(page.locator('.solution-group')).toHaveCount(4);
  await page.locator('.solution-group', { hasText: 'Chương 3' }).click();
  await expect(page.locator('.khdl-topic-section')).toHaveCount(3);
  await expect(page.locator('.solution-row')).toHaveCount(7);
  await page.locator('.solution-row').first().click();
  await expect(page.locator('.khdl-question-pages img').first()).toBeVisible();
  await page.locator('[data-khdl-action=reveal]').click();
  await expect(page.locator('.answer-document-page img').first()).toBeVisible();

  // 3. Exam practice area -> Sample exam (Đề 01) + new 2026-2027 exams (Đề 07 & 08)
  await page.goto('/#/mon/khoa-hoc-du-lieu/luyen-de');
  await expect(page.locator('.khdl-exam-card')).toHaveCount(8);
  await expect(page.locator('.khdl-exam-card.sample')).toContainText('ĐỀ THI MẪU');
  await page.locator('.khdl-exam-card[data-exam-id=de-01]').getByRole('link', { name: 'Vào làm đề này', exact: false }).click();
  await expect(page.locator('.khdl-exam-q')).toHaveCount(5);
  await expect(page.locator('#khdl-timer')).toBeVisible();
  await expect(page.locator('.khdl-exam-q').first().locator('.khdl-question-pages img').first()).toBeVisible();
  await page.locator('[data-khdl-action=exam-reveal]').first().click();
  await expect(page.locator('.khdl-exam-q').first().locator('.answer-document-page img').first()).toBeVisible();

  // Verify newly added 2026-2027 Đề 07 opens cleanly with all 5 questions
  await page.goto('/#/mon/khoa-hoc-du-lieu/luyen-de/de-07');
  await expect(page.locator('.khdl-exam-q')).toHaveCount(5);
  await page.locator('[data-khdl-action=exam-reveal]').last().click();
  await expect(page.locator('.khdl-exam-q').last().locator('.answer-document-page img').first()).toBeVisible();

  expect(errors).toEqual([]);
});
