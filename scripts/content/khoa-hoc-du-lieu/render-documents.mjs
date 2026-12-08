import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const katex = require('katex');

const ROOT = path.resolve(import.meta.dirname, '..', '..', '..');
const SOLUTIONS_PATH = path.join(ROOT, 'src', 'subjects', 'khoa-hoc-du-lieu', 'solutions.json');
const OUT_DOCS_JSON = path.join(ROOT, 'src', 'subjects', 'khoa-hoc-du-lieu', 'documents.json');
const PUB_BASE = path.join(ROOT, 'public', 'subjects', 'khoa-hoc-du-lieu');
const Q_DIR = path.join(PUB_BASE, 'question-pages');
const A_DIR = path.join(PUB_BASE, 'answer-pages');
const TMP_DIR = path.join(ROOT, '.analysis', 'khdl', 'render-tmp');
const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

fs.mkdirSync(Q_DIR, { recursive: true });
fs.mkdirSync(A_DIR, { recursive: true });
fs.mkdirSync(TMP_DIR, { recursive: true });

const data = JSON.parse(fs.readFileSync(SOLUTIONS_PATH, 'utf8'));
const chapterTitle = (n) => data.chapters.find((c) => c.number === n)?.title ?? `Chương ${n}`;

function escapeHtml(str) {
  return String(str)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;');
}

function renderInlineRich(text) {
  // Support $math$, **bold**, and `code`
  const parts = [];
  const regex = /\$([^$\n]+)\$/g;
  let last = 0;
  let m;
  const formatProse = (seg) => {
    let s = escapeHtml(seg);
    s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/`([^`]+)`/g, '<code class="inline-code">$1</code>');
    return s;
  };
  while ((m = regex.exec(text)) !== null) {
    if (m.index > last) parts.push(formatProse(text.slice(last, m.index)));
    parts.push(
      katex.renderToString(m[1], {
        displayMode: false,
        throwOnError: false,
        strict: 'ignore',
      })
    );
    last = m.index + m[0].length;
  }
  if (last < text.length) parts.push(formatProse(text.slice(last)));
  return parts.join('');
}

function renderFormula(tex) {
  const clean = String(tex).trim().replace(/^\$\$|\$\$$/g, '');
  return `<div class="formula-box">${katex.renderToString(clean, {
    displayMode: true,
    throwOnError: false,
    strict: 'ignore',
  })}</div>`;
}

function renderTextLines(text) {
  const lines = String(text || '')
    .split('\n')
    .map((l) => l.trim())
    .filter(Boolean);
  const out = [];
  let list = [];
  const flush = () => {
    if (list.length) {
      out.push(`<ul>${list.map((li) => `<li>${li}</li>`).join('')}</ul>`);
      list = [];
    }
  };
  for (const line of lines) {
    if (/^[•\-]\s+/.test(line)) {
      list.push(renderInlineRich(line.replace(/^[•\-]\s+/, '')));
    } else {
      flush();
      out.push(`<p>${renderInlineRich(line)}</p>`);
    }
  }
  flush();
  return out.join('');
}

function renderTable(tbl) {
  const label = tbl.label ? `<div class="block-label">${escapeHtml(tbl.label)}</div>` : '';
  const thead = tbl.headers?.length
    ? `<thead><tr>${tbl.headers.map((h) => `<th>${renderInlineRich(String(h))}</th>`).join('')}</tr></thead>`
    : '';
  const tbody = tbl.rows?.length
    ? `<tbody>${tbl.rows.map((r) => `<tr>${r.map((c) => `<td>${renderInlineRich(String(c))}</td>`).join('')}</tr>`).join('')}</tbody>`
    : '';
  return `<div class="table-wrap">${label}<table class="data-table">${thead}${tbody}</table></div>`;
}

function renderBlock(block) {
  if (!block) return '';
  if (block.type === 'code') {
    const label = block.label ? `<div class="block-label">${escapeHtml(block.label)}</div>` : '';
    return `<div class="code-wrap">${label}<pre class="code-block"><code>${escapeHtml(block.content || '')}</code></pre></div>`;
  }
  if (block.type === 'table') return renderTable(block);
  if (block.type === 'plot' && block.path && fs.existsSync(block.path)) {
    const b64 = fs.readFileSync(block.path).toString('base64');
    const cap = block.caption ? `<figcaption>${escapeHtml(block.caption)}</figcaption>` : '';
    return `<figure class="plot-figure"><img src="data:image/png;base64,${b64}" alt="Biểu đồ minh họa" />${cap}</figure>`;
  }
  return '';
}

function buildInlineKatexCss() {
  const katexDir = path.join(ROOT, 'node_modules', 'katex', 'dist');
  let css = fs.readFileSync(path.join(katexDir, 'katex.min.css'), 'utf8');
  css = css.replace(/,url\(fonts\/[^)]+\.woff\)\s*format\("woff"\),url\(fonts\/[^)]+\.ttf\)\s*format\("truetype"\)/g, '');
  css = css.replace(/url\((fonts\/[^)]+\.woff2)\)/g, (_, relPath) => {
    const b64 = fs.readFileSync(path.join(katexDir, relPath)).toString('base64');
    return `url("data:font/woff2;base64,${b64}")`;
  });
  return css;
}

const katexCss = buildInlineKatexCss();

const SHARED_CSS = `
  ${katexCss}
  @page { size: A4; margin: 11mm 11mm 12mm 11mm; }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 0;
    font-family: "Segoe UI", "Inter", system-ui, sans-serif;
    font-size: 11pt; line-height: 1.52; color: #1e293b; background: #ffffff;
  }
  .doc-item { break-after: page; page-break-after: always; }
  .doc-item:last-child { break-after: auto; page-break-after: auto; }
  .item-card {
    border: 1.5px solid #cbd5e1; border-radius: 9px; overflow: hidden; background: #ffffff;
  }
  .item-head {
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    padding: 9px 14px; background: #eef2ff; border-bottom: 1.5px solid #c7d2fe;
  }
  .item-head.python { background: #ecfdf5; border-bottom-color: #a7f3d0; }
  .item-head-left { display: flex; align-items: center; gap: 9px; }
  .item-badge {
    font-size: 9pt; font-weight: 800; color: #ffffff; background: #3730a3;
    border-radius: 5px; padding: 2px 8px; white-space: nowrap;
  }
  .item-head.python .item-badge { background: #047857; }
  .item-title { margin: 0; font-size: 11.6pt; font-weight: 700; color: #0f172a; }
  .item-id-tag { font-size: 8pt; font-family: Consolas, monospace; color: #64748b; white-space: nowrap; }
  .item-meta {
    padding: 5px 14px; font-size: 9pt; color: #475569; background: #f8fafc;
    border-bottom: 1px solid #e2e8f0;
  }
  .item-body { padding: 11px 14px 13px 14px; }
  .prompt-box p { margin: 4px 0; }
  .prompt-box ul { margin: 4px 0; padding-left: 20px; }
  .prompt-box li { margin: 2.5px 0; }
  .step-block { padding: 7px 0; border-bottom: 1px dashed #e2e8f0; break-inside: avoid; }
  .step-block:last-child { border-bottom: none; padding-bottom: 0; }
  .step-sec {
    font-size: 8.6pt; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em;
    color: #0369a1; margin-bottom: 2px;
  }
  .step-lead { font-size: 10.6pt; font-weight: 700; color: #1e3a8a; margin-bottom: 4px; }
  .step-body p { margin: 3px 0; }
  .step-body ul { margin: 3px 0 4px 0; padding-left: 20px; }
  .step-body li { margin: 2.5px 0; }
  .inline-code {
    font-family: Consolas, monospace; font-size: 9.4pt; background: #f1f5f9;
    padding: 0.5px 4px; border-radius: 3px; color: #0f172a;
  }
  .formula-box {
    margin: 6px 0; padding: 6px 10px; background: #f8fafc; border: 1px solid #e2e8f0;
    border-radius: 6px; text-align: center; break-inside: avoid;
  }
  .katex-display { margin: 0.2em 0 !important; }
  .katex { font-size: 1.02em; }
  .block-label { font-size: 8.8pt; font-weight: 700; color: #475569; margin-bottom: 3px; }
  .code-wrap { margin: 6px 0; break-inside: avoid; }
  .code-block {
    margin: 0; padding: 8px 10px; background: #0f172a; color: #e2e8f0;
    border-radius: 6px; font-family: Consolas, "Cascadia Mono", monospace;
    font-size: 8.8pt; line-height: 1.42; white-space: pre-wrap; word-break: break-word;
  }
  .table-wrap { margin: 6px 0; break-inside: avoid; }
  .data-table { width: 100%; border-collapse: collapse; font-size: 8.8pt; }
  .data-table th, .data-table td {
    border: 1px solid #cbd5e1; padding: 4px 6px; text-align: left; vertical-align: top;
  }
  .data-table th { background: #f1f5f9; font-weight: 700; color: #0f172a; }
  .plot-figure { margin: 7px 0; text-align: center; break-inside: avoid; }
  .plot-figure img { max-width: 92%; height: auto; border: 1px solid #cbd5e1; border-radius: 6px; }
  .plot-figure figcaption { font-size: 8.6pt; color: #475569; margin-top: 3px; }
  .note-box {
    margin-top: 8px; padding: 6px 10px; background: #fffbeb; border: 1px solid #fde68a;
    border-radius: 6px; font-size: 9.4pt; color: #78350f; break-inside: avoid;
  }
  .kw-row { margin-top: 8px; display: flex; flex-wrap: wrap; gap: 5px; }
  .kw-chip {
    font-size: 8.4pt; font-weight: 600; color: #1e40af; background: #eff6ff;
    border: 1px solid #bfdbfe; border-radius: 4px; padding: 1.5px 7px;
  }
`;

const AUTO_SHRINK_SCRIPT = `
  <script>
    for (const box of document.querySelectorAll('.formula-box')) {
      const el = box.querySelector('.katex-display, .katex');
      if (!el) continue;
      const avail = box.clientWidth - 16;
      const actual = el.scrollWidth;
      if (actual > avail && avail > 0) {
        const scale = Math.max(0.58, avail / actual);
        el.style.transformOrigin = 'center center';
        el.style.transform = 'scale(' + scale.toFixed(3) + ')';
      }
    }
  </script>
`;

// 1. Build combined Question HTML
const qSections = data.items.map((item) => {
  const isPy = item.area === 'python';
  const areaLabel = isPy ? 'CODE PYTHON' : 'LÝ THUYẾT & BÀI TÍNH';
  return `
    <article class="doc-item">
      <div class="item-card">
        <div class="item-head ${isPy ? 'python' : ''}">
          <div class="item-head-left">
            <span class="item-badge">Bài ${escapeHtml(item.code)}</span>
            <h1 class="item-title">${escapeHtml(item.title)}</h1>
          </div>
          <span class="item-id-tag">QID:${escapeHtml(item.id)}</span>
        </div>
        <div class="item-meta">${areaLabel} &bull; Chương ${item.chapter}: ${escapeHtml(chapterTitle(item.chapter))}</div>
        <div class="item-body prompt-box">
          ${renderTextLines(item.prompt)}
          ${item.promptLatex ? renderFormula(item.promptLatex) : ''}
          ${item.promptTable ? renderTable(item.promptTable) : ''}
        </div>
      </div>
    </article>
  `;
}).join('\n');

const qHtmlPath = path.join(TMP_DIR, 'questions.html');
const qPdfPath = path.join(TMP_DIR, 'questions.pdf');
fs.writeFileSync(qHtmlPath, `<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>${SHARED_CSS}</style></head><body>${qSections}${AUTO_SHRINK_SCRIPT}</body></html>`, 'utf8');

// 2. Build combined Answer Book HTML
const aSections = data.items.map((item) => {
  const isPy = item.area === 'python';
  const areaLabel = isPy ? 'LỜI GIẢI CODE PYTHON' : 'LỜI GIẢI CHI TIẾT';
  const stepsHtml = item.steps.map((s) => `
    <section class="step-block">
      ${s.section ? `<div class="step-sec">${escapeHtml(s.section)}</div>` : ''}
      <div class="step-lead">${renderInlineRich(s.lead)}</div>
      <div class="step-body">
        ${s.text ? renderTextLines(s.text) : ''}
        ${s.formula ? renderFormula(s.formula) : ''}
        ${(s.blocks || []).map(renderBlock).join('')}
      </div>
    </section>
  `).join('');
  return `
    <article class="doc-item">
      <div class="item-card">
        <div class="item-head ${isPy ? 'python' : ''}">
          <div class="item-head-left">
            <span class="item-badge">Bài ${escapeHtml(item.code)}</span>
            <h1 class="item-title">${escapeHtml(item.title)}</h1>
          </div>
          <span class="item-id-tag">AID:${escapeHtml(item.id)}</span>
        </div>
        <div class="item-meta">${areaLabel} &bull; Chương ${item.chapter}: ${escapeHtml(chapterTitle(item.chapter))}</div>
        <div class="item-body">
          ${stepsHtml}
          ${item.note ? `<div class="note-box"><strong>Lưu ý:</strong> ${renderInlineRich(item.note)}</div>` : ''}
          <div class="kw-row">${item.keywords.map((k) => `<span class="kw-chip">${escapeHtml(k)}</span>`).join('')}</div>
        </div>
      </div>
    </article>
  `;
}).join('\n');

const aHtmlPath = path.join(TMP_DIR, 'answers.html');
const aPdfPath = path.join(A_DIR, 'khoa-hoc-du-lieu-loi-giai.pdf');
fs.writeFileSync(aHtmlPath, `<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>${SHARED_CSS}</style></head><body>${aSections}${AUTO_SHRINK_SCRIPT}</body></html>`, 'utf8');

// Render both PDFs with Chrome headless
for (const [inHtml, outPdf] of [[qHtmlPath, qPdfPath], [aHtmlPath, aPdfPath]]) {
  execFileSync(
    CHROME_PATH,
    ['--headless=new', '--disable-gpu', '--no-pdf-header-footer', `--print-to-pdf=${outPdf}`, inHtml],
    { stdio: 'pipe' }
  );
}

// Rasterize both PDFs with PyMuPDF, crop bottom whitespace cleanly, verify zero clipping/errors, write txt & documents.json
const pyScript = `
import json, os, re, hashlib, pymupdf

sol_path = ${JSON.stringify(SOLUTIONS_PATH)}
q_pdf_path = ${JSON.stringify(qPdfPath)}
a_pdf_path = ${JSON.stringify(aPdfPath)}
q_dir = ${JSON.stringify(Q_DIR)}
a_dir = ${JSON.stringify(A_DIR)}
out_json = ${JSON.stringify(OUT_DOCS_JSON)}

with open(sol_path, encoding='utf-8') as f:
    sol = json.load(f)

item_order = [it['id'] for it in sol['items']]
item_by_id = {it['id']: it for it in sol['items']}

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()

def render_pdf_to_items(pdf_path, prefix_tag, out_dir, rel_prefix, suffix, crop_bottom=True):
    doc = pymupdf.open(pdf_path)
    by_item = {}
    cur_id = None
    bad_chars = 0
    clipped = 0
    for pno, page in enumerate(doc, 1):
        txt = page.get_text('text')
        if '\\ufffd' in txt:
            bad_chars += 1
        m = re.search(rf'{prefix_tag}:([a-z0-9-]+)', txt)
        if m:
            cur_id = m.group(1)
        assert cur_id is not None, f'Page {pno} has no {prefix_tag} tag'
        w, h = page.rect.width, page.rect.height
        max_y = 0
        for b in page.get_text('dict')['blocks']:
            for line in b.get('lines', []):
                for span in line.get('spans', []):
                    if not span.get('text', '').strip():
                        continue
                    x0, y0, x1, y1 = span['bbox']
                    if x0 < 5 or x1 > w - 5:
                        clipped += 1
                    if y1 > max_y:
                        max_y = y1
        for img_info in page.get_image_info(xrefs=False):
            bbox = img_info.get('bbox')
            if bbox and bbox[3] > max_y:
                max_y = bbox[3]
        clip_rect = page.rect
        if crop_bottom and max_y > 60:
            crop_h = min(h, max_y + 38)
            clip_rect = pymupdf.Rect(0, 0, w, crop_h)
        pix = page.get_pixmap(dpi=150, clip=clip_rect)
        idx = len(by_item.get(cur_id, [])) + 1
        fname = f'{cur_id}-{suffix}{idx}.png'
        fpath = os.path.join(out_dir, fname)
        pix.save(fpath)
        by_item.setdefault(cur_id, []).append({
            'src': f'{rel_prefix}/{fname}',
            'width': pix.width,
            'height': pix.height,
            'pdfPage': pno,
            'sha256': sha256_file(fpath),
        })
    return doc.page_count, by_item, bad_chars, clipped

q_total_pages, q_map, q_bad, q_clip = render_pdf_to_items(
    q_pdf_path, 'QID', q_dir, 'subjects/khoa-hoc-du-lieu/question-pages', 'q', crop_bottom=True
)
a_total_pages, a_map, a_bad, a_clip = render_pdf_to_items(
    a_pdf_path, 'AID', a_dir, 'subjects/khoa-hoc-du-lieu/answer-pages', 'p', crop_bottom=True
)

docs_items = {}
for iid in item_order:
    assert iid in q_map, f'Missing question pages for {iid}'
    assert iid in a_map, f'Missing answer pages for {iid}'
    it = item_by_id[iid]
    # Write plain text transcript
    txt_lines = [f"Bài {it['code']}: {it['title']}", "", "ĐỀ BÀI:", it['prompt'], "", "LỜI GIẢI:"]
    for st in it['steps']:
        if st.get('section'):
            txt_lines.append(f"## {st['section']}")
        txt_lines.append(st['lead'])
        if st.get('text'):
            txt_lines.append(st['text'])
        if st.get('formula'):
            txt_lines.append(f"Công thức: {st['formula']}")
        for blk in st.get('blocks', []):
            if blk.get('type') == 'code':
                txt_lines.append(blk.get('content', ''))
        txt_lines.append('')
    txt_fname = f'{iid}.txt'
    with open(os.path.join(a_dir, txt_fname), 'w', encoding='utf-8') as tf:
        tf.write('\\n'.join(txt_lines))
    apages = a_map[iid]
    docs_items[iid] = {
        'questionPages': q_map[iid],
        'answerPages': apages,
        'answerStartPage': apages[0]['pdfPage'],
        'answerEndPage': apages[-1]['pdfPage'],
        'textSrc': f'subjects/khoa-hoc-du-lieu/answer-pages/{txt_fname}',
    }

manifest = {
    'subjectId': 'khoa-hoc-du-lieu',
    'version': sol['version'],
    'book': {
        'src': 'subjects/khoa-hoc-du-lieu/answer-pages/khoa-hoc-du-lieu-loi-giai.pdf',
        'pages': a_total_pages,
        'sha256': sha256_file(a_pdf_path),
    },
    'items': docs_items,
}
with open(out_json, 'w', encoding='utf-8') as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

print(json.dumps({
    'status': 'ok',
    'items': len(docs_items),
    'questionPdfPages': q_total_pages,
    'answerPdfPages': a_total_pages,
    'qBadChars': q_bad, 'qClipped': q_clip,
    'aBadChars': a_bad, 'aClipped': a_clip,
}, indent=2))
`;

execFileSync('python', ['-c', pyScript], { stdio: 'inherit' });
