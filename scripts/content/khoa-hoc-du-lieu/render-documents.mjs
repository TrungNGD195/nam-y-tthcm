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

function normalizeMathDecimals(tex) {
  // Standardize Vietnamese decimal commas inside KaTeX math only (never touches Python code blocks)
  return String(tex).replace(/(\d)\.(\d)/g, '$1{,}$2');
}

function renderInlineRich(text) {
  const mathTokens = [];
  const withPlaceholders = String(text).replace(/\$([^$\n]+)\$/g, (_, tex) => {
    const idx = mathTokens.length;
    mathTokens.push(
      katex.renderToString(normalizeMathDecimals(tex), {
        displayMode: false,
        throwOnError: false,
        strict: 'ignore',
      })
    );
    return `\uE000MATH${idx}\uE001`;
  });
  let s = escapeHtml(withPlaceholders);
  s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  s = s.replace(/`([^`]+)`/g, '<code class="inline-code">$1</code>');
  s = s.replace(/\*\(([^*\n]+)\)\*/g, '<em>($1)</em>');
  return s.replace(/\uE000MATH(\d+)\uE001/g, (_, idx) => mathTokens[Number(idx)]);
}

function renderEquation(tex) {
  const clean = normalizeMathDecimals(String(tex).trim().replace(/^\$\$|\$\$$/g, ''));
  return `<div class="equation">${katex.renderToString(clean, {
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
      out.push(`<ul class="bullet-points">${list.map((li) => `<li>${li}</li>`).join('')}</ul>`);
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
  const cap = tbl.label ? `<figcaption>${renderInlineRich(tbl.label)}</figcaption>` : '';
  const thead = tbl.headers?.length
    ? `<thead><tr>${tbl.headers.map((h) => `<th>${renderInlineRich(String(h))}</th>`).join('')}</tr></thead>`
    : '';
  const tbody = tbl.rows?.length
    ? `<tbody>${tbl.rows.map((r) => `<tr>${r.map((c) => `<td>${renderInlineRich(String(c))}</td>`).join('')}</tr>`).join('')}</tbody>`
    : '';
  return `<figure class="data-table">${cap}<table>${thead}${tbody}</table></figure>`;
}

const PY_KEYWORDS = new Set([
  'import', 'from', 'as', 'def', 'return', 'for', 'in', 'if', 'else', 'elif',
  'while', 'lambda', 'not', 'and', 'or', 'True', 'False', 'None', 'with', 'pass',
]);
const PY_BUILTINS = new Set([
  'print', 'len', 'sum', 'abs', 'round', 'sorted', 'range', 'tuple', 'list',
  'dict', 'set', 'float', 'int', 'str', 'zip', 'enumerate', 'min', 'max',
]);

function highlightPython(code) {
  // Tokenize comments, strings, numbers, identifiers cleanly
  const tokenRe = /(#[^\n]*|f?'(?:\\.|[^'\\])*'|f?"(?:\\.|[^"\\])*"|\b\d+(?:\.\d+)?\b|\b[A-Za-z_][A-Za-z0-9_]*\b)/g;
  let out = '';
  let last = 0;
  let m;
  while ((m = tokenRe.exec(code)) !== null) {
    if (m.index > last) out += escapeHtml(code.slice(last, m.index));
    const tok = m[0];
    if (tok.startsWith('#')) {
      out += `<span class="py-cm">${escapeHtml(tok)}</span>`;
    } else if (tok.startsWith("'") || tok.startsWith('"') || tok.startsWith("f'") || tok.startsWith('f"')) {
      out += `<span class="py-str">${escapeHtml(tok)}</span>`;
    } else if (/^\d/.test(tok)) {
      out += `<span class="py-num">${escapeHtml(tok)}</span>`;
    } else if (PY_KEYWORDS.has(tok)) {
      out += `<span class="py-kw">${escapeHtml(tok)}</span>`;
    } else if (PY_BUILTINS.has(tok)) {
      out += `<span class="py-bi">${escapeHtml(tok)}</span>`;
    } else {
      out += escapeHtml(tok);
    }
    last = m.index + tok.length;
  }
  if (last < code.length) out += escapeHtml(code.slice(last));
  return out;
}

function renderColabBlocks(blocks = []) {
  let html = '';
  let cellNum = 0;
  for (const block of blocks) {
    if (!block) continue;
    if (block.type === 'code') {
      const isOutput = /output|kết quả chạy/i.test(block.label || '');
      if (isOutput) {
        html += `<div class="colab-output"><div class="colab-out-label">Output</div><pre class="colab-out-pre">${escapeHtml(block.content || '')}</pre></div>`;
      } else {
        cellNum += 1;
        html += `<div class="colab-cell"><div class="colab-gutter"><span class="colab-play">&#9654;</span><span class="colab-idx">[${cellNum}]</span></div><pre class="colab-code"><code>${highlightPython(block.content || '')}</code></pre></div>`;
      }
    } else if (block.type === 'table') {
      html += renderTable(block);
    } else if (block.type === 'plot' && block.path && fs.existsSync(block.path)) {
      const b64 = fs.readFileSync(block.path).toString('base64');
      const cap = block.caption ? `<figcaption>${renderInlineRich(block.caption)}</figcaption>` : '';
      html += `<figure class="colab-plot"><img src="data:image/png;base64,${b64}" alt="Biểu đồ minh họa" />${cap}</figure>`;
    }
  }
  return html;
}

function extractSubpartHeading(section = '') {
  // Keep only real exam subpart headings like "Câu (a) — ...", "Ý 1 — ...", "Tính tích AB..."
  // Strip procedural headings like "Bước 1 — ...", "Bước 2 — ..." so it reads like an exam paper!
  const s = String(section || '').trim();
  if (!s) return null;
  if (/^(Câu\s*\([a-z]\)|Ý\s*\d+)/i.test(s)) {
    // Strip " — Bước X:" inside a subpart
    return s.replace(/\s*—\s*Bước\s*\d+\s*:\s*/i, ' — ').replace(/\s*—\s*Kết luận.*$/i, '');
  }
  if (/^Tính tích\s+(AB|BA)/i.test(s)) return s;
  return null;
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

// Exact XLA exam-paper aesthetic (Times New Roman 13pt, clean white paper, centered equations, crisp tables) + Google Colab light code cells
const EXAM_CSS = `
  ${katexCss}
  @page { size: A4; margin: 11.5mm 14mm 12mm 14mm; }
  * { box-sizing: border-box; }
  html { background: #ffffff; color: #111111; }
  body {
    margin: 0; padding: 0;
    font-family: "Times New Roman", "Liberation Serif", Georgia, serif;
    font-size: 12.6pt; line-height: 1.42; color: #111111; background: #ffffff;
  }
  .doc-item { position: relative; break-after: page; page-break-after: always; }
  .doc-item:last-child { break-after: auto; page-break-after: auto; }
  .hidden-marker {
    position: absolute; top: 0; left: 0;
    font-size: 1pt; line-height: 1pt; color: #ffffff; user-select: none;
  }
  .item-header { border-bottom: 1pt solid #555555; padding-bottom: 4.5pt; margin-bottom: 8.5pt; }
  .item-area {
    font-family: Arial, "Segoe UI", sans-serif; font-size: 9pt;
    letter-spacing: 0.3pt; color: #3c5147; text-transform: uppercase; margin: 0 0 2.5pt 0;
  }
  .item-header h1 { font-size: 15pt; line-height: 1.28; margin: 0; font-weight: bold; color: #111111; }
  .answer-title {
    text-align: center; font-size: 15pt; font-weight: bold;
    margin: 0 0 8pt 0; letter-spacing: 0.2pt; color: #111111;
  }
  .part-heading {
    font-size: 13.4pt; font-weight: bold; line-height: 1.32;
    border-bottom: 0.8pt solid #555555; padding-bottom: 2.5pt;
    margin: 9pt 0 5.5pt 0; break-after: avoid; color: #111111;
  }
  .part-heading:first-of-type { margin-top: 3pt; }
  .answer-block { margin-bottom: 5.5pt; }
  .lead-line { margin: 4pt 0 3pt 0; font-weight: bold; break-after: avoid; }
  p { margin: 3.8pt 0; orphans: 3; widows: 3; }
  .bullet-points { margin: 2.5pt 0 4pt 0; padding-left: 16pt; list-style: disc; }
  .bullet-points li { margin: 2pt 0; line-height: 1.42; }
  .inline-code {
    font-family: Consolas, "Courier New", monospace; font-size: 10.6pt;
    background: #f3f4f6; padding: 0.5pt 3pt; border-radius: 2pt;
  }
  .equation {
    text-align: center; font-size: 12pt; margin: 4pt 0 5.5pt 0; padding: 0.5pt 0;
    break-inside: avoid;
  }
  .katex-display { margin: 0.16em 0 !important; }
  .katex { font-size: 1.01em; }
  .data-table { margin: 5.5pt 0 7pt 0; break-inside: avoid; }
  .data-table figcaption {
    font-style: italic; text-align: center; font-size: 11pt; margin-bottom: 3pt; color: #222222;
  }
  .data-table table {
    border-collapse: collapse; margin: 0 auto; max-width: 100%; width: auto;
    font-size: 10.6pt; text-align: center;
  }
  .data-table th, .data-table td {
    border: 0.6pt solid #555555; padding: 2.2pt 5pt; overflow-wrap: anywhere;
  }
  .data-table th { background: #f2f2f2; font-weight: bold; }
  .correction {
    padding: 5pt 9pt; border-left: 2pt solid #555555; background: #f6f6f6;
    font-size: 11pt; margin: 6pt 0; break-inside: avoid;
  }
  .references {
    font-size: 9.8pt; border-top: 0.5pt solid #aaaaaa; margin-top: 8.5pt; padding-top: 4pt; color: #333333;
  }

  /* Google Colab Light-Theme Code & Output Cells */
  .colab-cell {
    display: flex; align-items: stretch;
    background: #f7f7f7; border: 1px solid #dadce0; border-radius: 6px;
    margin: 7pt 0 6pt 0; overflow: hidden; break-inside: avoid;
  }
  .colab-gutter {
    width: 40px; flex-shrink: 0; background: #efefef; border-right: 1px solid #e0e0e0;
    display: flex; flex-direction: column; align-items: center; padding-top: 8px; gap: 3px;
    font-family: "Segoe UI", Arial, sans-serif; color: #5f6368;
  }
  .colab-play {
    display: inline-flex; align-items: center; justify-content: center;
    width: 20px; height: 20px; border-radius: 50%; background: #3c4043; color: #ffffff;
    font-size: 8.5px; padding-left: 1.5px;
  }
  .colab-idx { font-size: 8pt; font-family: Consolas, monospace; color: #5f6368; }
  .colab-code {
    margin: 0; padding: 9px 12px; flex: 1;
    font-family: Consolas, "Cascadia Mono", "Courier New", monospace;
    font-size: 9.8pt; line-height: 1.48; color: #202124;
    white-space: pre-wrap; word-break: break-word; background: #f7f7f7;
  }
  .py-kw { color: #af00db; font-weight: 600; }
  .py-bi { color: #795e26; }
  .py-str { color: #a31515; }
  .py-num { color: #098658; }
  .py-cm { color: #008000; font-style: italic; }

  .colab-output {
    margin: 4pt 0 8pt 10px; padding: 6px 12px;
    border-left: 3px solid #dadce0; background: #ffffff; break-inside: avoid;
  }
  .colab-out-label {
    font-family: "Segoe UI", Arial, sans-serif; font-size: 8pt; font-weight: 600;
    text-transform: uppercase; letter-spacing: 0.04em; color: #5f6368; margin-bottom: 3px;
  }
  .colab-out-pre {
    margin: 0; font-family: Consolas, "Courier New", monospace;
    font-size: 9.6pt; line-height: 1.45; color: #202124; white-space: pre-wrap;
  }
  .colab-plot {
    margin: 5pt 0 7pt 0; text-align: center; break-inside: avoid;
  }
  .colab-plot img { max-width: 88%; max-height: 220px; width: auto; height: auto; border: 1px solid #d1d5db; border-radius: 4px; }
  .colab-plot figcaption { font-style: italic; font-size: 10.6pt; color: #333333; margin-top: 2.5pt; }
`;

const AUTO_SHRINK_SCRIPT = `
  <script>
    for (const box of document.querySelectorAll('.equation')) {
      const el = box.querySelector('.katex-display, .katex');
      if (!el) continue;
      const avail = box.clientWidth - 8;
      const actual = el.scrollWidth;
      if (actual > avail && avail > 0) {
        const scale = Math.max(0.60, avail / actual);
        el.style.transformOrigin = 'center center';
        el.style.transform = 'scale(' + scale.toFixed(3) + ')';
      }
    }
  </script>
`;

// 1. Clean Exam-Sheet Question HTML
const qSections = data.items.map((item) => {
  const areaLabel = item.area === 'python' ? 'BÀI CODE PYTHON' : 'LÝ THUYẾT & BÀI TÍNH';
  return `
    <article class="doc-item">
      <div class="hidden-marker">QID:${escapeHtml(item.id)}</div>
      <header class="item-header">
        <p class="item-area">NHẬP MÔN KHOA HỌC DỮ LIỆU &middot; ${areaLabel} &middot; CHƯƠNG ${item.chapter}</p>
        <h1>Bài ${escapeHtml(item.code)}. ${escapeHtml(item.title)}</h1>
      </header>
      <div class="problem-body">
        ${renderTextLines(item.prompt)}
        ${item.promptLatex ? renderEquation(item.promptLatex) : ''}
        ${item.promptTable ? renderTable(item.promptTable) : ''}
      </div>
    </article>
  `;
}).join('\n');

const qHtmlPath = path.join(TMP_DIR, 'questions.html');
const qPdfPath = path.join(TMP_DIR, 'questions.pdf');
fs.writeFileSync(qHtmlPath, `<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>${EXAM_CSS}</style></head><body>${qSections}${AUTO_SHRINK_SCRIPT}</body></html>`, 'utf8');

// 2. Clean Exam-Sheet Answer HTML (matching XLA paper style + Google Colab light cells for Python)
const aSections = data.items.map((item) => {
  // Group consecutive steps sharing the same exam subpart heading
  const groups = [];
  for (const s of item.steps) {
    const sub = extractSubpartHeading(s.section);
    if (groups.length === 0 || groups[groups.length - 1].heading !== sub) {
      groups.push({ heading: sub, steps: [s] });
    } else {
      groups[groups.length - 1].steps.push(s);
    }
  }

  const bodyHtml = groups.map((g) => {
    const headingHtml = g.heading ? `<h3 class="part-heading">${renderInlineRich(g.heading)}</h3>` : '';
    const stepsHtml = g.steps.map((s) => {
      // Skip redundant generic leads like "Kết luận", "Nhận xét", "Chương trình Python đầy đủ" when prose/code speaks for itself
      const leadClean = String(s.lead || '').trim();
      const skipLead = /^(Kết luận|Nhận xét|Giá trị định thức|Chương trình Python.*|Mã nguồn Python.*|Cài đặt bằng.*)$/i.test(leadClean);
      const leadHtml = !skipLead && leadClean ? `<p class="lead-line">${renderInlineRich(leadClean)}</p>` : '';
      return `<div class="answer-block">
        ${leadHtml}
        ${s.text ? renderTextLines(s.text) : ''}
        ${s.formula ? renderEquation(s.formula) : ''}
        ${renderColabBlocks(s.blocks)}
      </div>`;
    }).join('');
    return `<section>${headingHtml}${stepsHtml}</section>`;
  }).join('');

  return `
    <article class="doc-item">
      <div class="hidden-marker">AID:${escapeHtml(item.id)}</div>
      <h2 class="answer-title">BÀI GIẢI &middot; Bài ${escapeHtml(item.code)}</h2>
      ${item.note ? `<aside class="correction"><strong>Lưu ý:</strong> ${renderInlineRich(item.note)}</aside>` : ''}
      ${bodyHtml}
      <div class="references"><strong>Căn cứ:</strong> Bài giảng Nhập môn Khoa học dữ liệu (PTIT) &amp; Slide Chương ${item.chapter} (${escapeHtml(chapterTitle(item.chapter))}).</div>
    </article>
  `;
}).join('\n');

const aHtmlPath = path.join(TMP_DIR, 'answers.html');
const aPdfPath = path.join(A_DIR, 'khoa-hoc-du-lieu-loi-giai.pdf');
fs.writeFileSync(aHtmlPath, `<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>${EXAM_CSS}</style></head><body>${aSections}${AUTO_SHRINK_SCRIPT}</body></html>`, 'utf8');

for (const [inHtml, outPdf] of [[qHtmlPath, qPdfPath], [aHtmlPath, aPdfPath]]) {
  execFileSync(
    CHROME_PATH,
    ['--headless=new', '--disable-gpu', '--no-pdf-header-footer', `--print-to-pdf=${outPdf}`, inHtml],
    { stdio: 'pipe' }
  );
}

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
    # Clean old pngs in out_dir first
    for f in os.listdir(out_dir):
        if f.endswith('.png'):
            os.remove(os.path.join(out_dir, f))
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
                    st = span.get('text', '').strip()
                    if not st or st.startswith(f'{prefix_tag}:'):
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
        if crop_bottom and max_y > 10:
            crop_h = min(h, max_y + 34)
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
