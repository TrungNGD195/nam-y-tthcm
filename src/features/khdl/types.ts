export type KhdlPageImage = {
  src: string;
  width: number;
  height: number;
  pdfPage: number;
  sha256: string;
};

export type KhdlDocItem = {
  questionPages: KhdlPageImage[];
  answerPages: KhdlPageImage[];
  answerStartPage: number;
  answerEndPage: number;
  textSrc: string;
};

export type KhdlDocuments = {
  subjectId: string;
  version: string;
  book: { src: string; pages: number; sha256: string };
  items: Record<string, KhdlDocItem>;
};

export type KhdlTopic = {
  id: string;
  area: 'theory-calc' | 'python';
  chapter: number;
  order: number;
  title: string;
  priority: 'high' | 'medium' | 'low';
  summary: string;
};

export type KhdlItem = {
  id: string;
  revision: number;
  code: string;
  area: 'theory-calc' | 'python';
  chapter: number;
  topicId: string;
  title: string;
  prompt: string;
  keywords: string[];
  note: string;
};

export type KhdlExamQuestion = {
  order: number;
  points: number;
  chapter: number;
  itemId: string;
  label: string;
};

export type KhdlExam = {
  id: string;
  number: number;
  title: string;
  subtitle: string;
  isSample: boolean;
  durationMinutes: number;
  source: string;
  questions: KhdlExamQuestion[];
};

export type KhdlData = {
  subjectId: string;
  version: string;
  updatedAt: string;
  chapters: { number: number; title: string }[];
  topics: KhdlTopic[];
  items: KhdlItem[];
  exams: KhdlExam[];
  sources: { id: string; title: string; path: string }[];
  coverage: { total: number; theoryCalc: number; python: number; exams: number };
  examStructure: { durationMinutes: number; totalQuestions: number; pointsPerQuestion: number; note: string };
  documents?: KhdlDocuments;
};

export type KhdlMark = { revision: number; state: 'known' | 'review' };
