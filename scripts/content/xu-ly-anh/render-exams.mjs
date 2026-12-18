/**
 * Render all 9 XLA exam solutions in XLA's crisp exam-paper style (Times New Roman 13pt),
 * compile a single A4 PDF book, rasterize per-exam PNG pages at 150 DPI with bottom trim,
 * and enrich src/subjects/xu-ly-anh/exams.json with page metadata.
 */
import { readFile, writeFile, mkdir, rm } from 'node:fs/promises';
import { resolve, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { execFileSync } from 'node:child_process';
import { chromium } from '@playwright/test';
import katex from 'katex';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '../../..');
const jsonPath = resolve(root, 'src/subjects/xu-ly-anh/exams.json');
const pubDir = resolve(root, 'public/subjects/xu-ly-anh/exams');
const pagesDir = resolve(pubDir, 'pages');
const pdfPath = resolve(pubDir, 'xu-ly-anh-de-thi-loi-giai.pdf');
const tmpDir = resolve(root, '.analysis/xla-exams-render');

await mkdir(pagesDir, { recursive: true });
await mkdir(tmpDir, { recursive: true });

const data = JSON.parse(await readFile(jsonPath, 'utf8'));

function escapeHtml(s) {
  return String(s ?? '')
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;');
}

function renderTex(tex, displayMode = false) {
  return katex.renderToString(String(tex).trim(), {
    displayMode,
    throwOnError: true,
    strict: 'ignore',
    trust: false,
    output: 'html',
  });
}

function formatInline(raw) {
  if (!raw) return '';
  const text = String(raw);
  const tokens = [];
  // Split out inline $...$, **...**, *italic*, and `...` (avoid matching I*, T*, h* math stars)
  const re = /\$([^$]+)\$|\*\*([^*]+)\*\*|(?<![A-Za-z0-9_])\*([A-Za-zÀ-ỹ][^*]*?[A-Za-zÀ-ỹ0-9)])\*(?![A-Za-z0-9_])|`([^`]+)`/g;
  let last = 0;
  let m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) tokens.push(escapeHtml(text.slice(last, m.index)));
    if (m[1] !== undefined) {
      tokens.push(`<span class="imath">${renderTex(m[1], false)}</span>`);
    } else if (m[2] !== undefined) {
      tokens.push(`<strong>${formatInline(m[2])}</strong>`);
    } else if (m[3] !== undefined) {
      tokens.push(`<em>${formatInline(m[3])}</em>`);
    } else if (m[4] !== undefined) {
      tokens.push(`<code class="icode">${escapeHtml(m[4])}</code>`);
    }
    last = re.lastIndex;
  }
  if (last < text.length) tokens.push(escapeHtml(text.slice(last)));
  return tokens.join('');
}

function renderParagraphs(text) {
  if (!text) return '';
  return String(text)
    .split(/\n+/)
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => {
      if (line.startsWith('• ')) {
        return `<p class="bullet"><span class="bmark">•</span><span>${formatInline(line.slice(2))}</span></p>`;
      }
      return `<p>${formatInline(line)}</p>`;
    })
    .join('\n');
}

function renderMatrixBlock(block) {
  const rows = block.rows || [];
  const cols = rows[0]?.length || 1;
  const compact = cols >= 8 ? ' compact' : '';
  const body = rows
    .map((row) => `<tr>${row.map((cell) => `<td>${escapeHtml(cell)}</td>`).join('')}</tr>`)
    .join('');
  return `<figure class="matrix-figure${compact}">
    <figcaption>${escapeHtml(block.caption || '')}</figcaption>
    <div class="matrix-brackets"><table class="matrix"><tbody>${body}</tbody></table></div>
  </figure>`;
}

function renderTableBlock(block) {
  const headers = block.headers || [];
  const rows = block.rows || [];
  const compact = headers.length >= 9 ? ' compact' : '';
  const thead = headers.length
    ? `<thead><tr>${headers.map((h) => `<th>${formatInline(h)}</th>`).join('')}</tr></thead>`
    : '';
  const tbody = `<tbody>${rows
    .map((r) => `<tr>${r.map((c) => `<td>${formatInline(c)}</td>`).join('')}</tr>`)
    .join('')}</tbody>`;
  return `<figure class="table-figure${compact}">
    ${block.caption ? `<figcaption>${escapeHtml(block.caption)}</figcaption>` : ''}
    <table class="data-table">${thead}${tbody}</table>
  </figure>`;
}

function renderBlocks(blocks) {
  if (!blocks || !blocks.length) return '';
  const out = [];
  let i = 0;
  while (i < blocks.length) {
    if (blocks[i].type === 'matrix') {
      const group = [];
      while (i < blocks.length && blocks[i].type === 'matrix') {
        group.push(blocks[i]);
        i += 1;
      }
      const maxCols = Math.max(...group.map((g) => g.rows?.[0]?.length || 0));
      const rowClass = group.length >= 2 && maxCols <= 7 ? 'matrix-row' : 'matrix-stack';
      out.push(`<div class="${rowClass}">${group.map(renderMatrixBlock).join('')}</div>`);
    } else if (blocks[i].type === 'table') {
      out.push(renderTableBlock(blocks[i]));
      i += 1;
    } else {
      i += 1;
    }
  }
  return out.join('\n');
}

function renderExamSection(exam, index) {
  const questionsHtml = exam.questions
    .map((q) => {
      const partsHtml = (q.parts || [])
        .map((part) => {
          const head = part.heading ? `<h4 class="part-head">${formatInline(part.heading)}</h4>` : '';
          const txt = renderParagraphs(part.text);
          const form = part.formula
            ? `<div class="equation" data-tex="${escapeHtml(part.formula)}">${renderTex(part.formula, true)}</div>`
            : '';
          const blks = renderBlocks(part.blocks);
          return `<div class="part">${head}${txt}${form}${blks}</div>`;
        })
        .join('\n');

      return `<article class="question">
        <h3 class="q-head"><span class="q-num">Câu ${q.num} (${q.points} điểm).</span> ${escapeHtml(q.title)}</h3>
        ${partsHtml}
      </article>`;
    })
    .join('\n');

  return `<section class="exam-sheet${index > 0 ? ' new-exam' : ''}" data-eid="${escapeHtml(exam.id)}">
    <span class="exam-marker">EID:${escapeHtml(exam.id)}</span>
    <header class="exam-header">
      <div class="exam-kicker">XỬ LÝ ẢNH · BÀI GIẢI ĐỀ THI</div>
      <h1>${escapeHtml(exam.title)}</h1>
      <p class="exam-meta">${escapeHtml(exam.term)} · Thời gian làm bài: ${escapeHtml(exam.duration)}</p>
    </header>
    ${questionsHtml}
  </section>`;
}

// Inline KaTeX CSS + fonts as data URIs
const fontDir = resolve(root, 'node_modules/katex/dist');
let katexCss = await readFile(resolve(fontDir, 'katex.min.css'), 'utf8');
const fontUrls = [...new Set([...katexCss.matchAll(/url\(([^)]+)\)/g)].map((m) => m[1]))];
for (const url of fontUrls) {
  const binary = await readFile(resolve(fontDir, url));
  const ext = url.split('.').pop();
  katexCss = katexCss.replaceAll(`url(${url})`, `url(data:font/${ext};base64,${binary.toString('base64')})`);
}

const css = `
@page { size: A4; margin: 16mm 15mm 16mm 15mm; }
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #ffffff;
  color: #111111;
  font-family: "Times New Roman", Times, Georgia, serif;
  font-size: 12.5pt;
  line-height: 1.42;
}
.exam-sheet { position: relative; }
.exam-sheet.new-exam { break-before: page; page-break-before: always; }
.exam-marker {
  position: absolute;
  top: 0;
  left: 0;
  font-size: 1pt;
  color: #ffffff;
  opacity: 0.01;
  user-select: none;
  pointer-events: none;
}
.exam-header {
  text-align: center;
  border-bottom: 1.2pt solid #111111;
  padding-bottom: 7pt;
  margin-bottom: 12pt;
}
.exam-kicker {
  font-size: 9.5pt;
  font-weight: 700;
  letter-spacing: 0.09em;
  color: #333333;
  margin-bottom: 2pt;
}
.exam-header h1 {
  margin: 0;
  font-size: 15.5pt;
  font-weight: 700;
  line-height: 1.25;
}
.exam-meta {
  margin: 3pt 0 0;
  font-size: 10.5pt;
  font-style: italic;
  color: #333333;
}
.question {
  margin: 0 0 11pt;
}
.q-head {
  margin: 0 0 5pt;
  font-size: 12.5pt;
  font-weight: 700;
  line-height: 1.35;
  break-after: avoid;
  page-break-after: avoid;
}
.q-num {
  text-decoration: underline;
  text-underline-offset: 2pt;
}
.part {
  margin: 0 0 7pt;
}
.part-head {
  margin: 5pt 0 3pt;
  font-size: 11.8pt;
  font-weight: 700;
  font-style: italic;
  break-after: avoid;
  page-break-after: avoid;
}
p {
  margin: 0 0 4pt;
  text-align: justify;
}
p.bullet {
  display: flex;
  gap: 6pt;
  margin: 0 0 3.5pt 4pt;
  text-align: justify;
}
.bmark {
  flex: 0 0 auto;
  font-weight: 700;
}
.icode {
  font-family: "Consolas", "Courier New", monospace;
  font-size: 10.2pt;
  background: #f4f4f4;
  padding: 0.5pt 3pt;
  border-radius: 2pt;
}
.equation {
  margin: 5pt 0 7pt;
  text-align: center;
  break-inside: avoid;
  page-break-inside: avoid;
}
.equation .katex-display {
  margin: 0;
}
.table-figure {
  margin: 6pt 0 8pt;
  break-inside: avoid;
  page-break-inside: avoid;
}
.table-figure figcaption,
.matrix-figure figcaption {
  font-size: 10.5pt;
  font-style: italic;
  text-align: center;
  margin-bottom: 3pt;
  color: #222222;
}
.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 10.5pt;
  line-height: 1.28;
}
.table-figure.compact .data-table {
  font-size: 9.5pt;
}
.data-table th,
.data-table td {
  border: 0.7pt solid #222222;
  padding: 2.5pt 4pt;
  text-align: center;
  vertical-align: middle;
}
.data-table th {
  background: #f2f2f2;
  font-weight: 700;
}
.matrix-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10pt 14pt;
  margin: 6pt 0 8pt;
  break-inside: avoid;
  page-break-inside: avoid;
}
.matrix-stack {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 7pt;
  margin: 6pt 0 8pt;
}
.matrix-figure {
  margin: 0;
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  break-inside: avoid;
  page-break-inside: avoid;
}
.matrix-brackets {
  display: inline-block;
  border-left: 1.3pt solid #111111;
  border-right: 1.3pt solid #111111;
  border-radius: 4pt / 10pt;
  padding: 2.5pt 5pt;
}
.matrix {
  border-collapse: collapse;
  font-family: "Times New Roman", Times, serif;
  font-size: 10.5pt;
  line-height: 1.22;
}
.matrix-figure.compact .matrix {
  font-size: 9.5pt;
}
.matrix td {
  padding: 1pt 3.8pt;
  text-align: right;
  font-variant-numeric: tabular-nums;
  min-width: 15pt;
}
.matrix-figure.compact .matrix td {
  padding: 1pt 2.8pt;
  min-width: 12pt;
}
`;

const htmlDoc = `<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <title>Xử lý ảnh — Bài giải ${data.exams.length} đề thi</title>
  <style>${katexCss}\n${css}</style>
</head>
<body>
  ${data.exams.map((ex, i) => renderExamSection(ex, i)).join('\n')}
</body>
</html>`;

const htmlPath = resolve(tmpDir, 'exams-book.html');
await writeFile(htmlPath, htmlDoc, 'utf8');

const browser = await chromium.launch({
  executablePath:
    process.env.PLAYWRIGHT_CHROME_PATH ||
    (process.platform === 'win32' ? 'C:/Program Files/Google/Chrome/Application/chrome.exe' : undefined),
});

try {
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'networkidle' });
  await page.evaluate(async () => {
    await document.fonts.ready;
  });

  // Scale down any slightly wide equations/tables instead of clipping
  const audit = await page.evaluate(() => {
    const badChars = (document.body.innerText.match(/\uFFFD/g) || []).length;
    const clipped = [];
    for (const el of document.querySelectorAll('.equation, .data-table, .matrix-figure')) {
      const avail = el.parentElement?.clientWidth || 680;
      const nat = el.scrollWidth;
      if (nat > avail + 2) {
        const ratio = avail / nat;
        if (ratio < 0.65) {
          clipped.push({ cls: el.className, nat, avail, ratio: Number(ratio.toFixed(2)) });
        } else {
          const cur = parseFloat(getComputedStyle(el).fontSize);
          el.style.fontSize = `${(cur * ratio * 0.98).toFixed(2)}px`;
        }
      }
    }
    return { badChars, clipped };
  });

  if (audit.badChars > 0) {
    throw new Error(`Found ${audit.badChars} replacement characters (U+FFFD)`);
  }
  if (audit.clipped.length > 0) {
    throw new Error(`Found oversized blocks: ${JSON.stringify(audit.clipped)}`);
  }

  await page.pdf({
    path: pdfPath,
    format: 'A4',
    printBackground: true,
    preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate:
      `<div style="width:100%;text-align:center;font:8.5pt Times New Roman,serif;color:#555555">Xử lý ảnh · Bài giải ${data.exams.length} đề thi · Trang <span class="pageNumber"></span>/<span class="totalPages"></span></div>`,
  });
} finally {
  await browser.close();
}

// Clean old PNG pages before rasterizing
await rm(pagesDir, { recursive: true, force: true });
await mkdir(pagesDir, { recursive: true });

// Rasterize PDF into per-exam 150 DPI PNGs using PyMuPDF (fitz) and trim trailing whitespace on each exam's last page
const pyScript = `
import json, os, re, fitz
from PIL import Image
import numpy as np

pdf_path = r"${pdfPath.replace(/\\/g, '\\\\')}"
pages_dir = r"${pagesDir.replace(/\\/g, '\\\\')}"
json_path = r"${jsonPath.replace(/\\/g, '\\\\')}"

doc = fitz.open(pdf_path)
total_pages = len(doc)

# Locate each exam's start page via hidden EID:de-XX marker
starts = []
for pno in range(total_pages):
    txt = doc[pno].get_text("text")
    m = re.search(r"EID:(de-\\d+)", txt)
    if m:
        starts.append((m.group(1), pno))

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

exam_map = {ex["id"]: ex for ex in data["exams"]}
mat = fitz.Matrix(150 / 72, 150 / 72)

for idx, (eid, start_pno) in enumerate(starts):
    end_pno = (starts[idx + 1][1] - 1) if idx + 1 < len(starts) else (total_pages - 1)
    ex = exam_map[eid]
    ex["pdfStartPage"] = start_pno + 1
    ex["pdfEndPage"] = end_pno + 1
    page_files = []
    for offset, pno in enumerate(range(start_pno, end_pno + 1), start=1):
        pix = doc[pno].get_pixmap(matrix=mat, alpha=False)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        # Trim excess bottom whitespace on the last page of each exam (ignoring the bottom footer line)
        if pno == end_pno:
            arr = np.array(img)
            # Exclude bottom 75px footer area when finding last content row
            content_zone = arr[:-75, :, :]
            non_white = np.where(np.any(content_zone < 245, axis=(1, 2)))[0]
            if len(non_white) > 0:
                last_y = int(non_white[-1])
                crop_h = min(img.height, max(last_y + 56, 360))
                if crop_h < img.height - 90:
                    img = img.crop((0, 0, img.width, crop_h))
        fname = f"{eid}-p{offset}.png"
        out_path = os.path.join(pages_dir, fname)
        img.save(out_path, "PNG", optimize=True)
        page_files.append(f"subjects/xu-ly-anh/exams/pages/{fname}")
    ex["pages"] = page_files

data["book"] = {
    "pdf": "subjects/xu-ly-anh/exams/xu-ly-anh-de-thi-loi-giai.pdf",
    "pages": total_pages,
    "title": f"Xử lý ảnh — Bài giải {len(data['exams'])} đề thi"
}

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(json.dumps({
    "totalPdfPages": total_pages,
    "examsRendered": len(starts),
    "perExamPages": {ex["id"]: len(ex.get("pages", [])) for ex in data["exams"]}
}, indent=2))
`;

const pyPath = resolve(tmpDir, 'rasterize_exams.py');
await writeFile(pyPath, pyScript, 'utf8');
const out = execFileSync('python', [pyPath], { encoding: 'utf8' });
process.stdout.write(out);
