import '../../shared/styles/solutions.css';
import '../../shared/styles/khdl.css';
import type { Subject } from '../../core/types.ts';
import type { KhdlData, KhdlExam, KhdlItem, KhdlMark, KhdlTopic } from './types.ts';
import { subjects } from '../../app/subjects.ts';
import { resolveRoute, subjectHref } from '../../app/router.ts';
import { catalogShell } from '../subjects/catalog.ts';
import { durationText, esc, icon, link, pill } from '../../shared/ui.ts';
import { normalize } from '../../core/engine.ts';

function marksStorageKey(subjectId: string): string {
  return `nam-y:solutions:v1:${subjectId}`;
}

function loadMarks(subjectId: string, items: KhdlItem[]): Record<string, KhdlMark> {
  const raw = localStorage.getItem(marksStorageKey(subjectId));
  if (!raw) return {};
  const parsed = JSON.parse(raw);
  if (!parsed || typeof parsed !== 'object') return {};
  const valid = new Map(items.map((i) => [i.id, i.revision]));
  const out: Record<string, KhdlMark> = {};
  for (const [id, entry] of Object.entries(parsed as Record<string, unknown>)) {
    const rev = valid.get(id);
    if (!rev || !entry || typeof entry !== 'object') continue;
    const e = entry as { revision?: unknown; state?: unknown };
    if (e.revision === rev && (e.state === 'known' || e.state === 'review')) {
      out[id] = { revision: rev, state: e.state };
    }
  }
  return out;
}

export function mountKhdl(subject: Subject, data: KhdlData): { render: () => void; dispose: () => void } {
  const app = document.querySelector<HTMLDivElement>('#app')!;
  let disposed = false;
  let marks: Record<string, KhdlMark> = {};
  let storageAvailable = true;
  try {
    marks = loadMarks(subject.id, data.items);
  } catch {
    storageAvailable = false;
  }

  let revealed = false;
  let lastItem = '';
  let query = '';
  let stateFilter = 'all';
  let listContext = '';

  // Exam practice state
  let activeExamId = '';
  const examRevealed = new Set<string>();
  let examMinutes = 90;
  let examRemainingMs = 90 * 60_000;
  let examRunning = false;
  let lastTick = Date.now();

  const href = (path = '') => subjectHref(subject.id, '#/' + path);
  const url = (src: string) => import.meta.env.BASE_URL + src;
  const itemMap = new Map(data.items.map((i) => [i.id, i]));
  const examMap = new Map(data.exams.map((e) => [e.id, e]));
  const topics = data.topics ?? [];
  const topicMap = new Map(topics.map((t) => [t.id, t]));
  const chapterTopics = (area: KhdlItem['area'], ch: number): KhdlTopic[] =>
    topics.filter((t) => t.area === area && t.chapter === ch).sort((a, b) => a.order - b.order);
  const topicCode = (t: KhdlTopic) => `${t.area === 'python' ? 'P' : ''}${t.chapter}.${t.order}`;
  const topicHref = (t: KhdlTopic) => href(`${areaSlug(t.area)}/chuong/${t.chapter}/dang/${t.id}`);
  const priorityMeta = (p: KhdlTopic['priority']): { label: string; color: string } =>
    p === 'high' ? { label: 'Trọng tâm thi', color: 'red' } : p === 'medium' ? { label: 'Nên ôn kỹ', color: 'orange' } : { label: 'Ít gặp', color: '' };
  const chapterTitle = (n: number) => data.chapters.find((c) => c.number === n)?.title ?? `Chương ${n}`;
  const areaSlug = (area: KhdlItem['area']) => (area === 'theory-calc' ? 'ly-thuyet-tinh' : 'code-python');
  const areaLabel = (area: KhdlItem['area']) => (area === 'theory-calc' ? 'Lý thuyết & Bài tính' : 'Bài code Python');
  const markLabel = (item: KhdlItem) =>
    marks[item.id]?.state === 'known' ? 'Đã nắm' : marks[item.id]?.state === 'review' ? 'Cần ôn' : 'Chưa đánh dấu';

  function route(): string {
    const cur = resolveRoute(location.hash);
    return cur.kind === 'subject' ? cur.localHash.replace(/^#\/?/, '') : '';
  }

  function saveMarks(): void {
    try {
      localStorage.setItem(marksStorageKey(subject.id), JSON.stringify(marks));
      storageAvailable = true;
    } catch {
      storageAvailable = false;
    }
  }

  function questionImagesHtml(item: KhdlItem): string {
    const doc = data.documents?.items[item.id];
    if (!doc?.questionPages?.length) {
      return `<p>${esc(item.prompt)}</p>`;
    }
    return `<div class="khdl-question-pages">${doc.questionPages
      .map(
        (p, idx) =>
          `<figure><a href="${esc(url(p.src))}" target="_blank" rel="noopener" title="Mở ảnh đề bài cỡ lớn"><img src="${esc(url(p.src))}" width="${p.width}" height="${p.height}" alt="Đề bài ${esc(item.code)} — trang ${idx + 1}" loading="${idx ? 'lazy' : 'eager'}" decoding="async"></a></figure>`
      )
      .join('')}</div><details class="original-transcript"><summary>Bản văn bản của đề bài</summary><pre>${esc(item.prompt)}</pre></details>`;
  }

  function answerImagesHtml(item: KhdlItem, showToolbar = true): string {
    const docs = data.documents;
    const doc = docs?.items[item.id];
    if (!docs || !doc?.answerPages?.length) {
      return `<section class="worked-answer" id="worked-answer"><p>Chưa tải được ảnh bài giải.</p></section>`;
    }
    const toolbar = showToolbar
      ? `<div class="document-toolbar"><a class="btn" href="${esc(url(docs.book.src))}#page=${doc.answerStartPage}" target="_blank" rel="noopener">${icon('book')} Xem PDF tại bài này</a><a class="btn" href="${esc(url(docs.book.src))}" download="Khoa-hoc-du-lieu-loi-giai.pdf">Tải PDF trọn bộ</a><a class="text-link" href="${esc(url(doc.textSrc))}" target="_blank" rel="noopener">Bản văn bản</a></div>`
      : '';
    return `<section class="worked-answer document-answer" id="worked-answer" tabindex="-1" aria-label="Lời giải dạng ảnh">
      <div class="answer-heading"><span class="eyebrow">${item.area === 'python' ? 'LỜI GIẢI CODE PYTHON' : 'LỜI GIẢI CHI TIẾT'}</span><h2>Bài giải dạng ảnh (${doc.answerPages.length} trang)</h2><p>Bám sát giáo trình & slide · Bấm vào trang để phóng to.</p></div>
      ${toolbar}
      <div class="answer-document-pages">${doc.answerPages
        .map(
          (p, idx) =>
            `<figure class="answer-document-page" data-document-page="${p.pdfPage}"><a href="${esc(url(p.src))}" target="_blank" rel="noopener" title="Mở trang lời giải cỡ lớn"><img src="${esc(url(p.src))}" width="${p.width}" height="${p.height}" alt="Lời giải bài ${esc(item.code)} — trang ${idx + 1}/${doc.answerPages.length}" loading="${idx ? 'lazy' : 'eager'}" decoding="async"></a><figcaption>Trang lời giải ${idx + 1}/${doc.answerPages.length}</figcaption></figure>`
        )
        .join('')}</div>
    </section>`;
  }

  function landing(): string {
    const known = data.items.filter((i) => marks[i.id]?.state === 'known').length;
    const review = data.items.filter((i) => marks[i.id]?.state === 'review').length;
    return `<div class="solution-intro"><span class="eyebrow">NHẬP MÔN KHOA HỌC DỮ LIỆU · INT14150</span><h1>Chọn khu ôn tập để bắt đầu.</h1><p>Giải toàn bộ bài tập trong ngân hàng bám sát giáo trình và slide. Đề bài và bài giải đều hiển thị dạng ảnh rõ nét.</p></div>
      <section class="khdl-areas" aria-label="Ba khu vực ôn tập">
        <article class="solution-area"><span class="area-symbol">${icon('book')}</span><span class="eyebrow">KHU 01 · ${data.coverage.theoryCalc} BÀI</span><h2>Lý thuyết & Bài tính</h2><p>Xác suất, thống kê, ngoại lai Boxplot/3s, PCA, đánh giá mô hình, BoW và lọc cộng tác.<br>Chia theo <strong>Chương 1, 2, 4, 6</strong>.</p>${link(href('ly-thuyet-tinh'), 'Vào Lý thuyết & Bài tính ' + icon('arrow'), 'btn primary full')}</article>
        <article class="solution-area"><span class="area-symbol">${icon('layers')}</span><span class="eyebrow">KHU 02 · ${data.coverage.python} BÀI</span><h2>Bài code Python</h2><p>Matplotlib vẽ đường & histogram, kiểm nghiệm scipy.stats, tiền xử lý UCI, cài đặt CF.<br>Chia theo <strong>Chương 1, 2, 3, 6</strong>.</p>${link(href('code-python'), 'Vào Bài code Python ' + icon('arrow'), 'btn primary full')}</article>
        <article class="solution-area"><span class="area-symbol">${icon('target')}</span><span class="eyebrow">KHU 03 · ${data.coverage.exams} ĐỀ THI</span><h2>Luyện đề thi 90 phút</h2><p>Lấy <strong>Đề thi mẫu INT14150</strong> làm chuẩn cấu trúc kiêm Đề 01, kèm đề HK1 2025–2026, Kỳ hè 2026, 2 đề 2026–2027 và đề luyện.</p>${link(href('luyen-de'), 'Vào Luyện đề thi ' + icon('arrow'), 'btn primary full')}</article>
      </section>
      <section class="exam-map" aria-label="Cấu trúc đề thi mẫu"><div><strong>Câu 1–2</strong><span>Ch1 & Ch2 (4 điểm)<small>Thống kê / Ngoại lai / PCA</small></span></div><div><strong>Câu 3</strong><span>Ch3 Python (2 điểm)<small>Vẽ đồ thị Matplotlib</small></span></div><div><strong>Câu 4–5</strong><span>Ch4 & Ch6 (4 điểm)<small>Học máy & Hệ khuyến nghị</small></span></div></section>
      <p class="course-scope">${esc(data.examStructure.note)}</p>
      <div class="solution-shortcuts">${link(href('can-on'), `${icon('flag')} Cần ôn (${review})`, 'btn')}<span>${known}/${data.items.length} bài đã tự đánh dấu nắm được</span>${link(href('nguon'), 'Nguồn & quy ước tính', 'text-link')}</div>
      <div class="solution-how">1. Chọn khu & chương <span>→</span> 2. Đọc ảnh đề và tự làm <span>→</span> 3. Mở ảnh lời giải đối chiếu <span>→</span> 4. Luyện đề 90 phút</div>`;
  }

  function groupsPage(area: KhdlItem['area']): string {
    const chaptersInArea = [...new Set(data.items.filter((i) => i.area === area).map((i) => i.chapter))].sort((a, b) => a - b);
    return `<div class="solution-intro">${link(href(), icon('back') + ' Trang Khoa học dữ liệu', 'text-link')}<h1>${areaLabel(area)}</h1><p>${area === 'theory-calc' ? 'Các bài lý thuyết và tính toán chia theo chương và tách rõ từng dạng bài để luyện có trọng tâm.' : 'Các bài lập trình Python chia theo chương và từng dạng biểu đồ / kiểm nghiệm, kèm mã nguồn chuẩn và hình kết quả.'}</p></div>
      <section class="solution-groups" aria-label="Chọn chương">${chaptersInArea
        .map((ch) => {
          const items = data.items.filter((i) => i.area === area && i.chapter === ch);
          const known = items.filter((i) => marks[i.id]?.state === 'known').length;
          const chTopics = chapterTopics(area, ch);
          return `<a class="solution-group" href="${href(`${areaSlug(area)}/chuong/${ch}`)}"><span class="group-number">Chương ${ch}${chTopics.length ? ` · ${chTopics.length} dạng bài` : ''}</span><h2>${esc(chapterTitle(ch))}</h2><p>${items.length} bài${known ? ` · ${known} đã nắm` : ''}</p>${chTopics.length ? `<div class="khdl-topic-preview">${chTopics.map((t) => `<span class="khdl-topic-tag ${t.priority === 'high' ? 'high' : ''}">Dạng ${esc(topicCode(t))}: ${esc(t.title)}</span>`).join('')}</div>` : ''}<span class="group-start">Xem các dạng bài ${icon('arrow')}</span></a>`;
        })
        .join('')}</section>`;
  }

  function filterVisible(items: KhdlItem[]): KhdlItem[] {
    const q = normalize(query.trim());
    return items.filter((i) => {
      if (stateFilter === 'new' && marks[i.id]) return false;
      if (stateFilter === 'review' && marks[i.id]?.state !== 'review') return false;
      if (stateFilter === 'known' && marks[i.id]?.state !== 'known') return false;
      if (!q) return true;
      const tTitle = topicMap.get(i.topicId)?.title ?? '';
      return normalize([i.code, i.title, i.prompt, tTitle, ...i.keywords].join(' ')).includes(q);
    });
  }

  function rowHtml(item: KhdlItem, activeTopicId?: string): string {
    const t = topicMap.get(item.topicId);
    const itemUrl = activeTopicId ? href(`dang/${activeTopicId}/bai/${item.id}`) : href('bai/' + item.id);
    return `<a class="solution-row" href="${itemUrl}"><span class="item-code">Bài ${esc(item.code)}</span><div><h2>${esc(item.title)}</h2><p>${esc(item.keywords.join(' · '))}</p></div><span class="row-status">${t && !activeTopicId ? pill(`Dạng ${topicCode(t)}`) : pill(item.area === 'python' ? 'Python' : 'Lý thuyết & Tính')}${marks[item.id] ? pill(markLabel(item), marks[item.id].state === 'known' ? 'green' : '') : ''}</span><span class="read-item">Xem bài ${icon('chevron')}</span></a>`;
  }

  function rowsHtml(items: KhdlItem[], groupByTopic = false, activeTopicId?: string): string {
    const visible = filterVisible(items);
    if (!visible.length) {
      return `<p class="solution-count" role="status">0/${items.length} bài phù hợp.</p><div class="empty-state"><h2>Không có bài phù hợp</h2><p>Thử đổi từ khóa hoặc bộ lọc trạng thái.</p></div>`;
    }
    if (groupByTopic && !activeTopicId) {
      const grouped = new Map<string, KhdlItem[]>();
      for (const item of visible) {
        const list = grouped.get(item.topicId) ?? [];
        list.push(item);
        grouped.set(item.topicId, list);
      }
      const orderedTopics = [...grouped.keys()]
        .map((tid) => topicMap.get(tid))
        .filter((t): t is KhdlTopic => !!t)
        .sort((a, b) => a.chapter - b.chapter || a.order - b.order);
      return `<p class="solution-count" role="status">${visible.length}/${items.length} bài · Đang chia theo ${orderedTopics.length} dạng bài. Chọn một dạng ở trên để luyện tập trung hoặc bấm thẳng vào bài.</p>
        <div class="khdl-topic-sections">${orderedTopics
          .map((t) => {
            const tItems = grouped.get(t.id) ?? [];
            const tAll = items.filter((i) => i.topicId === t.id);
            const tKnown = tAll.filter((i) => marks[i.id]?.state === 'known').length;
            const pm = priorityMeta(t.priority);
            return `<section class="khdl-topic-section" data-topic-section="${esc(t.id)}">
              <header class="khdl-topic-section-head">
                <div>
                  <div class="row wrap" style="margin-bottom:4px">${pill(`DẠNG ${topicCode(t)}`)}${pill(pm.label, pm.color)}${pill(`${tKnown}/${tAll.length} đã nắm`, tKnown === tAll.length && tAll.length > 0 ? 'green' : '')}</div>
                  <h2>${esc(t.title)}</h2>
                  <p>${esc(t.summary)}</p>
                </div>
                <div class="khdl-topic-section-actions">
                  ${link(topicHref(t), `Luyện riêng dạng này (${tAll.length} bài) ${icon('arrow')}`, 'btn small primary')}
                </div>
              </header>
              <div class="solution-rows">${tItems.map((it) => rowHtml(it, t.id)).join('')}</div>
            </section>`;
          })
          .join('')}</div>`;
    }
    return `<p class="solution-count" role="status">${visible.length}/${items.length} bài · Chọn một bài để xem ảnh đề và tự làm.</p><div class="solution-rows">${visible.map((item) => rowHtml(item, activeTopicId)).join('')}</div>`;
  }

  function topicOverviewBarHtml(area: KhdlItem['area'], ch: number, allChapterItems: KhdlItem[], activeTopic?: KhdlTopic): string {
    const chTopics = chapterTopics(area, ch);
    if (!chTopics.length) return '';
    const chHref = href(`${areaSlug(area)}/chuong/${ch}`);
    const chKnown = allChapterItems.filter((i) => marks[i.id]?.state === 'known').length;
    return `<section class="khdl-topic-picker" aria-label="Chọn dạng bài trong chương ${ch}">
      <div class="khdl-topic-picker-head">
        <strong>Các dạng bài trong Chương ${ch} (${chTopics.length} dạng)</strong>
        <span class="small muted">Chọn một dạng để luyện liên tục từ đầu đến cuối dạng đó</span>
      </div>
      <div class="khdl-topic-grid">
        <a class="khdl-topic-chip all ${!activeTopic ? 'active' : ''}" href="${chHref}" data-topic-chip="all">
          <div class="row between"><strong>Tất cả dạng</strong><span class="small muted">${chKnown}/${allChapterItems.length}</span></div>
          <span class="small muted">Xem toàn bộ ${allChapterItems.length} bài chia nhóm theo dạng</span>
        </a>
        ${chTopics
          .map((t) => {
            const tItems = allChapterItems.filter((i) => i.topicId === t.id);
            const tKnown = tItems.filter((i) => marks[i.id]?.state === 'known').length;
            const pm = priorityMeta(t.priority);
            const active = activeTopic?.id === t.id;
            return `<a class="khdl-topic-chip ${active ? 'active' : ''} ${t.priority === 'high' ? 'priority-high' : ''}" href="${topicHref(t)}" data-topic-chip="${esc(t.id)}">
              <div class="row between wrap"><span class="khdl-topic-code">Dạng ${esc(topicCode(t))}</span>${pill(pm.label, pm.color)}</div>
              <strong>${esc(t.title)}</strong>
              <span class="small muted">${tItems.length} bài${tKnown ? ` · ${tKnown} đã nắm` : ''}</span>
            </a>`;
          })
          .join('')}
      </div>
      ${activeTopic ? (() => {
        const tItems = allChapterItems.filter((i) => i.topicId === activeTopic.id);
        const firstUnseen = tItems.find((i) => marks[i.id]?.state !== 'known') ?? tItems[0];
        const pm = priorityMeta(activeTopic.priority);
        return `<div class="khdl-topic-focus" data-active-topic="${esc(activeTopic.id)}">
          <div>
            <div class="row wrap" style="margin-bottom:4px">${pill(`ĐANG LUYỆN DẠNG ${topicCode(activeTopic)}`)}${pill(pm.label, pm.color)}</div>
            <h2>${esc(activeTopic.title)}</h2>
            <p>${esc(activeTopic.summary)}</p>
          </div>
          <div class="row wrap">
            ${firstUnseen ? link(href(`dang/${activeTopic.id}/bai/${firstUnseen.id}`), `${icon('arrow')} Luyện ngay (${firstUnseen.code})`, 'btn primary') : ''}
            ${link(chHref, 'Xem tất cả dạng', 'btn ghost')}
          </div>
        </div>`;
      })() : ''}
    </section>`;
  }

  function listPage(
    title: string,
    items: KhdlItem[],
    context: string,
    backHref: string,
    backLabel: string,
    opts?: { groupByTopic?: boolean; activeTopic?: KhdlTopic; area?: KhdlItem['area']; chapter?: number; allChapterItems?: KhdlItem[] }
  ): string {
    if (listContext !== context) {
      query = '';
      stateFilter = context === 'review' ? 'review' : 'all';
      listContext = context;
    }
    const groupByTopic = !!opts?.groupByTopic;
    const activeTopicId = opts?.activeTopic?.id ?? '';
    const topicBar = opts?.area && opts?.chapter && opts?.allChapterItems
      ? topicOverviewBarHtml(opts.area, opts.chapter, opts.allChapterItems, opts.activeTopic)
      : '';
    return `${link(backHref, icon('back') + ' ' + backLabel, 'text-link')}<h1 class="solution-list-title">${esc(title)}</h1>
      ${topicBar}
      <div class="solution-filters"><label class="solution-search">${icon('search')}<span class="sr-only">Tìm bài</span><input id="khdl-search" type="search" placeholder="Tìm mã bài, tiêu đề, dạng bài hoặc keyword…" value="${esc(query)}"></label>
      <label><span class="sr-only">Trạng thái</span><select id="khdl-state">${[['all', 'Mọi trạng thái'], ['new', 'Chưa đánh dấu'], ['review', 'Cần ôn'], ['known', 'Đã nắm']].map(([v, t]) => `<option value="${v}" ${stateFilter === v ? 'selected' : ''}>${t}</option>`).join('')}</select></label></div>
      <div id="khdl-results" data-ids="${items.map((i) => i.id).join(',')}" data-grouped="${groupByTopic ? '1' : '0'}" data-topic="${esc(activeTopicId)}">${rowsHtml(items, groupByTopic, activeTopicId || undefined)}</div>`;
  }

  function itemPage(item: KhdlItem, focusedTopic?: KhdlTopic): string {
    if (lastItem !== item.id) {
      revealed = false;
      lastItem = item.id;
    }
    const topic = focusedTopic ?? topicMap.get(item.topicId);
    const inTopicMode = !!focusedTopic && focusedTopic.id === item.topicId;
    const siblings = inTopicMode
      ? data.items.filter((i) => i.topicId === focusedTopic.id)
      : data.items.filter((i) => i.area === item.area && i.chapter === item.chapter);
    const at = siblings.findIndex((i) => i.id === item.id);
    const backUrl = inTopicMode
      ? topicHref(focusedTopic)
      : href(`${areaSlug(item.area)}/chuong/${item.chapter}`);
    const backText = inTopicMode
      ? `Dạng ${topicCode(focusedTopic)}: ${focusedTopic.title}`
      : `${areaLabel(item.area)} · Chương ${item.chapter}`;
    const siblingUrl = (id: string) => (inTopicMode ? href(`dang/${focusedTopic.id}/bai/${id}`) : href('bai/' + id));
    return `<div class="solution-breadcrumb">${link(backUrl, `${icon('back')} ${backText}`, 'text-link')}<span>${inTopicMode ? `Bài trong dạng: ` : ''}${at + 1}/${siblings.length}</span></div>
      <article class="solved-item" data-item-id="${item.id}">
        <div class="solved-heading">${pill(item.area === 'python' ? 'BÀI CODE PYTHON' : 'LÝ THUYẾT & BÀI TÍNH')}${topic ? `<a class="khdl-topic-badge" href="${topicHref(topic)}" title="Luyện toàn bộ bài thuộc dạng này">Dạng ${esc(topicCode(topic))} · ${esc(topic.title)}</a>` : ''}<span class="muted">Bài ${esc(item.code)}</span><h1>${esc(item.title)}</h1></div>
        <section class="original-problem" aria-label="Đề bài dạng ảnh"><h2>Đề bài</h2>${questionImagesHtml(item)}</section>
        ${item.note ? `<aside class="source-correction"><strong>Lưu ý dữ kiện / quy ước</strong><p>${esc(item.note)}</p></aside>` : ''}
        <div class="answer-toggle"><button class="btn primary" data-khdl-action="reveal" aria-expanded="${revealed}" aria-controls="worked-answer">${icon(revealed ? 'eye' : 'book')} ${revealed ? 'Ẩn lời giải' : 'Mở lời giải'}</button><span>Hãy tự giải trên giấy hoặc IDE trước khi đối chiếu.</span></div>
        ${revealed ? answerImagesHtml(item, true) : '<div id="worked-answer" hidden></div>'}
        <div class="reading-marks" aria-label="Tự đánh giá"><strong>Tự đánh giá:</strong><button class="btn ${marks[item.id]?.state === 'review' ? 'selected' : ''}" data-khdl-action="mark" data-id="${item.id}" data-state="review" aria-pressed="${marks[item.id]?.state === 'review'}">${icon('flag')} Cần ôn</button><button class="btn ${marks[item.id]?.state === 'known' ? 'selected' : ''}" data-khdl-action="mark" data-id="${item.id}" data-state="known" aria-pressed="${marks[item.id]?.state === 'known'}">${icon('check')} Đã nắm</button><span role="status" class="small muted">${markLabel(item)}</span></div>
      </article>
      <nav class="item-pagination" aria-label="Bài trước và sau">${at > 0 ? link(siblingUrl(siblings[at - 1].id), icon('back') + ' Bài trước', 'btn') : '<span></span>'}${link(backUrl, inTopicMode ? 'Danh sách dạng này' : 'Danh sách chương', 'btn')}${at < siblings.length - 1 ? link(siblingUrl(siblings[at + 1].id), 'Bài tiếp ' + icon('arrow'), 'btn primary') : '<span></span>'}</nav>`;
  }

  function examsListPage(): string {
    return `<div class="solution-intro">${link(href(), icon('back') + ' Trang Khoa học dữ liệu', 'text-link')}<h1>Luyện đề thi Nhập môn Khoa học dữ liệu</h1><p>Mỗi đề gồm 5 câu × 2 điểm = 10 điểm (thời gian chuẩn 90 phút). <strong>Đề 01 là Đề thi mẫu INT14150</strong> làm chuẩn cấu trúc cho toàn bộ khu luyện đề.</p></div>
      <section class="khdl-exam-grid" aria-label="Danh sách đề luyện">${data.exams
        .map((ex) => {
          const knownCount = ex.questions.filter((q) => marks[q.itemId]?.state === 'known').length;
          return `<article class="khdl-exam-card ${ex.isSample ? 'sample' : ''}" data-exam-id="${ex.id}">
            <div class="row wrap">${ex.isSample ? pill('ĐỀ THI MẪU CHUẨN', 'red') : pill(`ĐỀ ${String(ex.number).padStart(2, '0')}`)}${pill(`${ex.durationMinutes} PHÚT`)}${knownCount ? pill(`${knownCount}/${ex.questions.length} đã nắm`, 'green') : ''}</div>
            <h2>${esc(ex.title)}</h2>
            <p>${esc(ex.subtitle)}</p>
            <ol class="khdl-exam-list">${ex.questions.map((q) => `<li>${esc(q.label)}</li>`).join('')}</ol>
            <div style="margin-top:auto">${link(href('luyen-de/' + ex.id), 'Vào làm đề này ' + icon('arrow'), 'btn primary full')}</div>
          </article>`;
        })
        .join('')}</section>`;
  }

  function examDetailPage(ex: KhdlExam): string {
    if (activeExamId !== ex.id) {
      activeExamId = ex.id;
      examRevealed.clear();
      examMinutes = ex.durationMinutes;
      examRemainingMs = examMinutes * 60_000;
      examRunning = false;
    }
    const allOpen = ex.questions.every((q) => examRevealed.has(q.itemId));
    return `<div class="solution-breadcrumb">${link(href('luyen-de'), icon('back') + ' Danh sách đề thi', 'text-link')}<span>${ex.questions.length} câu · ${ex.durationMinutes} phút</span></div>
      <div class="solution-intro" style="margin-bottom:8px"><div class="row wrap" style="margin-bottom:6px">${ex.isSample ? pill('ĐỀ THI MẪU INT14150', 'red') : pill(`ĐỀ SỐ ${String(ex.number).padStart(2, '0')}`)}${pill('5 CÂU × 2 ĐIỂM = 10 ĐIỂM')}</div><h1>${esc(ex.title)}</h1><p>${esc(ex.subtitle)} · Nguồn: ${esc(ex.source)}</p></div>
      <section class="khdl-exam-toolbar" aria-label="Đồng hồ và điều khiển đề thi">
        <div class="khdl-timer-group">
          <label for="khdl-exam-minutes" class="small muted">Thời gian:</label>
          <select id="khdl-exam-minutes" class="filter-select">${[[90, '90 phút (chuẩn)'], [60, '60 phút'], [0, 'Không giới hạn']].map(([v, t]) => `<option value="${v}" ${examMinutes === v ? 'selected' : ''}>${t}</option>`).join('')}</select>
          ${examMinutes > 0 ? `<span id="khdl-timer" class="khdl-timer-readout ${examRemainingMs < 300_000 ? 'urgent' : ''}">${durationText(examRemainingMs)}</span><button type="button" class="btn small primary" data-khdl-action="timer-toggle">${examRunning ? 'Tạm dừng' : 'Bắt đầu bấm giờ'}</button><button type="button" class="btn small ghost" data-khdl-action="timer-reset">Đặt lại</button>` : '<span class="small muted">Chế độ tự luyện không giới hạn giờ</span>'}
        </div>
        <button type="button" class="btn small" data-khdl-action="exam-reveal-all">${icon(allOpen ? 'eye' : 'book')} ${allOpen ? 'Ẩn toàn bộ lời giải' : 'Mở toàn bộ lời giải'}</button>
      </section>
      <nav class="khdl-exam-nav" aria-label="Chuyển nhanh câu trong đề">${ex.questions
        .map(
          (q) =>
            `<button type="button" class="btn small ${marks[q.itemId]?.state === 'known' ? 'selected' : ''}" data-khdl-action="exam-jump" data-target="exam-q-${q.order}">Câu ${q.order} (Ch${q.chapter})</button>`
        )
        .join('')}</nav>
      ${ex.questions
        .map((q) => {
          const item = itemMap.get(q.itemId);
          if (!item) return '';
          const isOpen = examRevealed.has(item.id);
          return `<article class="khdl-exam-q" id="exam-q-${q.order}" data-exam-question="${q.order}">
            <header class="khdl-exam-q-head">
              <div><div class="row wrap" style="margin-bottom:4px">${pill(`CÂU ${q.order} · ${q.points} ĐIỂM`)}${pill(`CHƯƠNG ${q.chapter}`)}${item.area === 'python' ? pill('CODE PYTHON', 'orange') : ''}</div><h2>${esc(item.title)}</h2></div>
              ${link(href('bai/' + item.id), 'Mở trang riêng ' + icon('chevron'), 'text-link')}
            </header>
            ${questionImagesHtml(item)}
            ${item.note ? `<aside class="source-correction"><strong>Lưu ý:</strong> ${esc(item.note)}</aside>` : ''}
            <div class="khdl-exam-q-actions">
              <button type="button" class="btn primary" data-khdl-action="exam-reveal" data-id="${item.id}" aria-expanded="${isOpen}">${icon(isOpen ? 'eye' : 'book')} ${isOpen ? `Ẩn lời giải Câu ${q.order}` : `Mở lời giải Câu ${q.order}`}</button>
              <div class="row wrap"><button type="button" class="btn small ${marks[item.id]?.state === 'review' ? 'selected' : ''}" data-khdl-action="mark" data-id="${item.id}" data-state="review">${icon('flag')} Cần ôn</button><button type="button" class="btn small ${marks[item.id]?.state === 'known' ? 'selected' : ''}" data-khdl-action="mark" data-id="${item.id}" data-state="known">${icon('check')} Đã nắm</button></div>
            </div>
            ${isOpen ? answerImagesHtml(item, false) : ''}
          </article>`;
        })
        .join('')}`;
  }

  function sourcesPage(): string {
    return `${link(href(), icon('back') + ' Trang Khoa học dữ liệu', 'text-link')}<h1>Nguồn & quy ước tính toán</h1>
      <section class="source-panel"><h2>Phạm vi nội dung (${data.coverage.total} bài giải & ${data.coverage.exams} đề luyện)</h2>
        <p>Khu Lý thuyết & Bài tính: <strong>${data.coverage.theoryCalc} bài</strong> (Chương 1, 2, 4, 6). Khu Bài code Python: <strong>${data.coverage.python} bài</strong> (Chương 1, 2, 3, 6). Các bài trùng nguyên văn trong file ngân hàng đã được gộp sạch và ghi chú rõ.</p>
        <ul>
          <li><strong>Phương sai & độ lệch chuẩn mẫu:</strong> dùng công thức hiệu chỉnh mẫu $s^2 = \\frac{1}{n-1}\\sum (x_i - \\bar{x})^2$.</li>
          <li><strong>Biểu đồ hộp (Boxplot):</strong> $Q_1, Q_2, Q_3$ theo phương pháp chia đôi trung vị; ngoại lai nằm ngoài $[Q_1 - 1{,}5\\,\\mathrm{IQR};\\; Q_3 + 1{,}5\\,\\mathrm{IQR}]$ (Giáo trình tr. 61).</li>
          <li><strong>Khoảng tin cậy & kiểm định:</strong> dùng $z$ khi đã biết $\\sigma$ hoặc $n \\ge 30$; dùng phân phối Student $t$ ($df = n - 1$) khi chưa biết $\\sigma$ và $n < 30$.</li>
          <li><strong>Lọc cộng tác (CF):</strong> theo giáo trình tr. 186–188 (trừ trung bình, điền $0$ cho ô thiếu, công thức (6.9)–(6.10)); riêng với 2 đề 2026–2027 tuân thủ đúng công thức in trên đề (tính cosine chỉ trên tập mục cùng đánh giá $I_{uv}$, không gán $0$, lấy tối đa 2 láng giềng có độ tương đồng dương lớn nhất).</li>
        </ul>
      </section>
      <section class="source-panel"><h2>Tài liệu nguồn</h2>${data.sources.map((s) => `<p><strong>${esc(s.title)}</strong> <small>${esc(s.path)}</small></p>`).join('')}</section>`;
  }

  function render(): void {
    if (disposed) return;
    const path = route();
    let content = '';
    let m: RegExpMatchArray | null;
    if (!path) content = landing();
    else if (path === 'ly-thuyet-tinh') content = groupsPage('theory-calc');
    else if (path === 'code-python') content = groupsPage('python');
    else if (path === 'luyen-de') content = examsListPage();
    else if ((m = path.match(/^luyen-de\/([a-z0-9-]+)$/)) && examMap.has(m[1])) content = examDetailPage(examMap.get(m[1])!);
    else if ((m = path.match(/^(ly-thuyet-tinh|code-python)\/chuong\/(\d+)\/dang\/([a-z0-9-]+)$/)) && topicMap.has(m[3])) {
      const area: KhdlItem['area'] = m[1] === 'ly-thuyet-tinh' ? 'theory-calc' : 'python';
      const ch = Number(m[2]);
      const activeTopic = topicMap.get(m[3])!;
      if (activeTopic.area === area && activeTopic.chapter === ch) {
        const chItems = data.items.filter((i) => i.area === area && i.chapter === ch);
        const tItems = chItems.filter((i) => i.topicId === activeTopic.id);
        content = listPage(
          `${areaLabel(area)} · Chương ${ch}: ${chapterTitle(ch)}`,
          tItems,
          `${areaSlug(area)}-${ch}-${activeTopic.id}`,
          href(areaSlug(area)),
          'Chọn chương khác',
          { groupByTopic: false, activeTopic, area, chapter: ch, allChapterItems: chItems }
        );
      } else {
        content = `<div class="empty-state"><h1>Không tìm thấy dạng bài này</h1>${link(href(), 'Về môn Khoa học dữ liệu')}</div>`;
      }
    } else if ((m = path.match(/^ly-thuyet-tinh\/chuong\/(\d+)$/)) && data.chapters.some((c) => c.number === Number(m![1]))) {
      const ch = Number(m[1]);
      const chItems = data.items.filter((i) => i.area === 'theory-calc' && i.chapter === ch);
      content = listPage(`Lý thuyết & Bài tính · Chương ${ch}: ${chapterTitle(ch)}`, chItems, `tc-${ch}`, href('ly-thuyet-tinh'), 'Chọn chương khác', {
        groupByTopic: true,
        area: 'theory-calc',
        chapter: ch,
        allChapterItems: chItems,
      });
    } else if ((m = path.match(/^code-python\/chuong\/(\d+)$/)) && data.chapters.some((c) => c.number === Number(m![1]))) {
      const ch = Number(m[1]);
      const chItems = data.items.filter((i) => i.area === 'python' && i.chapter === ch);
      content = listPage(`Bài code Python · Chương ${ch}: ${chapterTitle(ch)}`, chItems, `py-${ch}`, href('code-python'), 'Chọn chương khác', {
        groupByTopic: true,
        area: 'python',
        chapter: ch,
        allChapterItems: chItems,
      });
    } else if (path === 'can-on') content = listPage('Những bài cần ôn lại', data.items, 'review', href(), 'Trang Khoa học dữ liệu');
    else if (path === 'nguon') content = sourcesPage();
    else if ((m = path.match(/^dang\/([a-z0-9-]+)\/bai\/([a-z0-9-]+)$/)) && topicMap.has(m[1]) && itemMap.has(m[2])) {
      content = itemPage(itemMap.get(m[2])!, topicMap.get(m[1])!);
    } else if (path.startsWith('bai/') && itemMap.has(path.slice(4))) content = itemPage(itemMap.get(path.slice(4))!);
    else content = `<div class="empty-state"><h1>Không tìm thấy mục này</h1>${link(href(), 'Về môn Khoa học dữ liệu')}</div>`;

    const activeItemId = path.startsWith('bai/') ? path.slice(4) : path.match(/^dang\/[a-z0-9-]+\/bai\/([a-z0-9-]+)$/)?.[1];
    document.title = `${activeItemId && itemMap.has(activeItemId) ? itemMap.get(activeItemId)!.title + ' — ' : ''}${subject.name} — Nắm ý`;
    app.innerHTML = catalogShell(
      `<div class="solutions-page">${!storageAvailable ? '<p class="storage-notice" role="status">Trình duyệt chưa lưu được tự đánh giá.</p>' : ''}${content}</div>`,
      subjects,
      subject.id
    );
    const nav = app.querySelector('aside nav');
    nav?.insertAdjacentHTML(
      'beforeend',
      `<p class="nav-label">KHOA HỌC DỮ LIỆU</p>
       <a class="nav-link ${path.startsWith('ly-thuyet-tinh') ? 'active' : ''}" href="${href('ly-thuyet-tinh')}">${icon('book')}Lý thuyết & Bài tính</a>
       <a class="nav-link ${path.startsWith('code-python') ? 'active' : ''}" href="${href('code-python')}">${icon('layers')}Bài code Python</a>
       <a class="nav-link ${path.startsWith('luyen-de') ? 'active' : ''}" href="${href('luyen-de')}">${icon('target')}Luyện đề thi</a>
       <a class="nav-link ${path === 'can-on' ? 'active' : ''}" href="${href('can-on')}">${icon('flag')}Cần ôn lại</a>`
    );
  }

  function updateResults(): void {
    const el = app.querySelector<HTMLElement>('#khdl-results');
    if (!el) return;
    const items = (el.dataset.ids ?? '').split(',').map((id) => itemMap.get(id)).filter((i): i is KhdlItem => !!i);
    const grouped = el.dataset.grouped === '1';
    const activeTopicId = el.dataset.topic || undefined;
    el.innerHTML = rowsHtml(items, grouped, activeTopicId);
  }

  function onClick(event: Event): void {
    const target = (event.target as Element).closest<HTMLElement>('[data-khdl-action],[data-action]');
    if (!target) return;
    if (target.dataset.action === 'menu') {
      const sidebar = app.querySelector('.sidebar');
      const open = !sidebar?.classList.contains('open');
      sidebar?.classList.toggle('open', open);
      app.querySelector('.mobile-shade')?.classList.toggle('visible', open);
      app.querySelector('.menu-toggle')?.setAttribute('aria-expanded', String(open));
      return;
    }
    const act = target.dataset.khdlAction;
    if (act === 'reveal') {
      const y = window.scrollY;
      revealed = !revealed;
      render();
      window.scrollTo(0, y);
      return;
    }
    if (act === 'mark') {
      const id = target.dataset.id ?? '';
      const next = target.dataset.state as 'known' | 'review';
      const item = itemMap.get(id);
      if (!item || !['known', 'review'].includes(next)) return;
      if (marks[id]?.state === next) delete marks[id];
      else marks[id] = { revision: item.revision, state: next };
      saveMarks();
      const y = window.scrollY;
      render();
      window.scrollTo(0, y);
      return;
    }
    if (act === 'exam-reveal') {
      const id = target.dataset.id ?? '';
      if (!id) return;
      if (examRevealed.has(id)) examRevealed.delete(id);
      else examRevealed.add(id);
      const y = window.scrollY;
      render();
      window.scrollTo(0, y);
      return;
    }
    if (act === 'exam-reveal-all') {
      const ex = examMap.get(activeExamId);
      if (!ex) return;
      const allOpen = ex.questions.every((q) => examRevealed.has(q.itemId));
      if (allOpen) examRevealed.clear();
      else ex.questions.forEach((q) => examRevealed.add(q.itemId));
      const y = window.scrollY;
      render();
      window.scrollTo(0, y);
      return;
    }
    if (act === 'exam-jump') {
      const tid = target.dataset.target ?? '';
      document.getElementById(tid)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
      return;
    }
    if (act === 'timer-toggle') {
      examRunning = !examRunning;
      lastTick = Date.now();
      render();
      return;
    }
    if (act === 'timer-reset') {
      examRunning = false;
      examRemainingMs = examMinutes * 60_000;
      render();
    }
  }

  function onInput(event: Event): void {
    const el = event.target as HTMLInputElement | HTMLSelectElement;
    if (el.id === 'khdl-search') {
      query = el.value;
      updateResults();
    } else if (el.id === 'khdl-state') {
      stateFilter = el.value;
      updateResults();
    }
  }

  function onChange(event: Event): void {
    const el = event.target as HTMLSelectElement;
    if (el.id === 'khdl-exam-minutes') {
      examMinutes = Number(el.value);
      examRemainingMs = examMinutes * 60_000;
      examRunning = false;
      render();
    }
  }

  const timer = setInterval(() => {
    if (!examRunning || examMinutes <= 0) return;
    const now = Date.now();
    examRemainingMs = Math.max(0, examRemainingMs - (now - lastTick));
    lastTick = now;
    const el = app.querySelector<HTMLElement>('#khdl-timer');
    if (el) {
      el.textContent = durationText(examRemainingMs);
      el.classList.toggle('urgent', examRemainingMs < 300_000);
    }
    if (examRemainingMs <= 0) {
      examRunning = false;
      render();
    }
  }, 1000);

  app.addEventListener('click', onClick);
  app.addEventListener('input', onInput);
  app.addEventListener('change', onChange);
  render();

  return {
    render,
    dispose: () => {
      disposed = true;
      clearInterval(timer);
      app.removeEventListener('click', onClick);
      app.removeEventListener('input', onInput);
      app.removeEventListener('change', onChange);
    },
  };
}
