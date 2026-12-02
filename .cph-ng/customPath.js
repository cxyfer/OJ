/// <reference path="C:/Users/shene/.vscode-insiders/extensions/langningchen.cph-ng-0.7.13/res/cph-ng.d.ts" />

const OJ_ROOT = 'D:\\OneDrive\\Workplace\\OJ';

const cleanTitle = (s) =>
  utils
    .sanitize(s.trim())
    .replace(/\s+/g, '_')
    .replace(/_+/g, '_')
    .replace(/^_|_$/g, '');

const buildLuoguTitle = (pid, name) => {
  const trimmed = (name || '').trim();
  if (!trimmed) return pid;
  return trimmed.startsWith(pid) ? trimmed : `${pid} ${trimmed}`;
};

const CSES_CATEGORIES = [
  '1. Introductory Problems',
  '2. Sorting and Searching',
  '3. Dynamic Programming',
  '4. Graph Algorithms',
  '5. Range Queries',
  '6. Tree Algorithms',
  '7. Mathematics',
  '8. String Algorithms',
  '9. Geometry',
  '10. Advanced Techniques',
  '11. Sliding Window Problems',
  '12. Interactive Problems',
  '13. Bitwise Operations',
  '14. Construction Problems',
  '15. Advanced Graph Problems',
  '16. Counting Problems',
  '17. Additional Problems I',
  '18. Additional Problems II',
  '(Custom folder...)',
  '(Root: CSES)',
];

const resolveProblemPath = async (problem, ext, skipCategoryPrompt = false) => {
  const { name = '', group = '', url = '' } = problem;
  logger.info('Routing problem', { name, group, url });

  if (url) {
    try {
      const u = new URL(url);
      const isHost = (h) => u.hostname === h || u.hostname.endsWith('.' + h);

      // 1. AtCoder: 小寫場次資料夾 + 題號_題名
      // 例: https://atcoder.jp/contests/abc465/tasks/abc465_a -> AtCoder\ABC\abc465\A_Octave.py
      if (isHost('atcoder.jp')) {
        const m = u.pathname.match(/^\/contests\/([^/]+)\/tasks\/([^/]+)/);
        if (m) {
          const cid = m[1].toLowerCase();
          const taskId = m[2];
          let subDir;
          if (/^abc\d+$/.test(cid)) {
            subDir = path.join('AtCoder', 'ABC', cid);
          } else if (/^arc\d+$/.test(cid)) {
            subDir = path.join('AtCoder', 'ARC', cid);
          } else if (/^awc\d+$/.test(cid)) {
            subDir = path.join('AtCoder', 'AWC', cid);
          } else {
            subDir = path.join('AtCoder', 'Misc', cid);
          }

          const titleMatch = name.match(/^([A-Za-z0-9]+)\s*[-–.]\s*(.+)$/);
          const fileBase = titleMatch
            ? `${titleMatch[1]}_${cleanTitle(titleMatch[2])}`
            : cleanTitle(name || taskId);
          return path.join(OJ_ROOT, subDir, `${fileBase}.${ext}`);
        }
      }

      // 2. Codeforces: Div 1/2/3/4、Div 1 & Div 2、EDU、ICPC、Problem
      if (isHost('codeforces.com')) {
        const m =
          u.pathname.match(/\/contest\/(\d+)\/problem\/(\w+)/) ||
          u.pathname.match(/\/problemset\/problem\/(\d+)\/(\w+)/) ||
          u.pathname.match(/\/gym\/(\d+)\/problem\/(\w+)/);
        if (m) {
          const cid = m[1];
          const pid = m[2];
          const filename = `${cid}${pid}.${ext}`;
          const contestRaw = group.replace(/^Codeforces\s*-\s*/i, '').trim();

          if (u.pathname.includes('/problemset/') || !contestRaw) {
            return path.join(OJ_ROOT, 'Codeforces', 'Problem', filename);
          }
          if (/ICPC/i.test(contestRaw)) {
            return path.join(OJ_ROOT, 'Codeforces', 'ICPC', utils.sanitize(contestRaw), filename);
          }
          if (u.pathname.includes('/gym/')) {
            return path.join(OJ_ROOT, 'Codeforces', 'Gym', cid, filename);
          }
          if (/Educational Codeforces Round/i.test(contestRaw)) {
            const folder = contestRaw.replace(/\s*\(Rated.*?\)\s*$/i, '').trim();
            return path.join(OJ_ROOT, 'Codeforces', 'EDU', utils.sanitize(folder), filename);
          }

          let divFolder = 'Others';
          if (/Div\.\s*1\s*\+\s*Div\.\s*2|Global Round/i.test(contestRaw)) {
            divFolder = 'Div 1 & Div 2';
          } else if (/Div\.\s*1/i.test(contestRaw)) {
            divFolder = 'Div 1';
          } else if (/Div\.\s*2/i.test(contestRaw)) {
            divFolder = 'Div 2';
          } else if (/Div\.\s*3/i.test(contestRaw)) {
            divFolder = 'Div 3';
          } else if (/Div\.\s*4/i.test(contestRaw)) {
            divFolder = 'Div 4';
          }

          const roundName = contestRaw.replace(/\s*\(Div\..*?\)\s*$/i, '').trim();
          return path.join(OJ_ROOT, 'Codeforces', divFolder, utils.sanitize(roundName), filename);
        }
      }

      // 3. Luogu: CSP / 藍橋杯依年份歸檔，一般 P 題進 problem/Pxxxx-Pxxxx/Pxxxx 題名.ext
      if (isHost('luogu.com.cn')) {
        const m = u.pathname.match(/\/problem\/([A-Za-z0-9_]+)/);
        if (m) {
          const pid = m[1];
          const cleanName = utils.sanitize(buildLuoguTitle(pid, name));

          const cspMatch = name.match(/\[CSP-[JS]\s*(\d{4})\]/i);
          if (cspMatch) {
            return path.join(OJ_ROOT, 'Luogu', 'CSP', cspMatch[1], `${cleanName}.${ext}`);
          }

          const lanqiaoMatch = name.match(/\[蓝桥杯\s*(\d{4})/i);
          if (lanqiaoMatch) {
            return path.join(OJ_ROOT, 'Luogu', '蓝桥杯', lanqiaoMatch[1], `${cleanName}.${ext}`);
          }

          const pNumMatch = pid.match(/^P(\d+)$/i);
          if (pNumMatch) {
            const num = parseInt(pNumMatch[1], 10);
            const lo = Math.floor(num / 100) * 100;
            const hi = lo + 99;
            return path.join(OJ_ROOT, 'Luogu', 'problem', `P${lo}-P${hi}`, `${cleanName}.${ext}`);
          }

          return path.join(OJ_ROOT, 'Luogu', `${cleanName}.${ext}`);
        }
      }

      // 4. QOJ: ICPC 依年份歸檔
      if (isHost('qoj.ac')) {
        const contestRaw = group.replace(/^QOJ\s*-\s*/i, '').trim();
        const yearMatch = contestRaw.match(/\b(20\d{2})\b/);
        const subDir =
          /ICPC/i.test(contestRaw) && yearMatch
            ? path.join('QOJ', 'ICPC', yearMatch[1], utils.sanitize(contestRaw))
            : path.join('QOJ', utils.sanitize(contestRaw || 'Misc'));
        const titleMatch = name.match(/^([A-Za-z0-9]+)\.\s*(.+)$/);
        const fileBase = titleMatch
          ? `${titleMatch[1]}_${utils.sanitize(titleMatch[2].trim())}`
          : utils.sanitize(name || 'problem');
        return path.join(OJ_ROOT, subDir, `${fileBase}.${ext}`);
      }

      // 5. NowCoder: Contest 依系列分類，單題進 Daily
      if (isHost('nowcoder.com')) {
        const contestRaw = group.replace(/^NowCoder\s*-\s*/i, '').trim();
        if (!contestRaw || !u.pathname.includes('/contest/')) {
          return path.join(OJ_ROOT, 'NowCoder', 'Daily', `${cleanTitle(name || 'problem')}.${ext}`);
        }
        let series = 'Others';
        if (contestRaw.includes('寒假算法基础集训营')) series = '寒假算法基础集训营';
        else if (contestRaw.includes('牛客周赛')) series = '牛客周赛';
        else if (contestRaw.includes('牛客小白月赛')) series = '牛客小白月赛';
        return path.join(
          OJ_ROOT,
          'NowCoder',
          'Contest',
          series,
          utils.sanitize(contestRaw),
          `${utils.sanitize(name.trim() || 'problem')}.${ext}`,
        );
      }

      // 6. CSES / SPOJ / UVA
      if (isHost('cses.fi')) {
        const m = u.pathname.match(/\/task\/(\d+)/);
        const fileBase = m ? `CSES-${m[1]}_${utils.sanitize(name.trim())}` : utils.sanitize(name.trim());
        if (skipCategoryPrompt) {
          return path.join(OJ_ROOT, 'CSES', `${fileBase}.${ext}`);
        }
        const cat = await ui.chooseItem(CSES_CATEGORIES, `Select CSES category for ${fileBase}`);
        if (!cat) return null;
        if (cat === '(Root: CSES)') {
          return path.join(OJ_ROOT, 'CSES', `${fileBase}.${ext}`);
        }
        if (cat === '(Custom folder...)') {
          const customCat = await ui.input('Enter CSES category folder name');
          if (!customCat || !customCat.trim()) return null;
          return path.join(OJ_ROOT, 'CSES', utils.sanitize(customCat.trim()), `${fileBase}.${ext}`);
        }
        return path.join(OJ_ROOT, 'CSES', cat, `${fileBase}.${ext}`);
      }
      if (isHost('spoj.com')) {
        const m = u.pathname.match(/\/problems\/([^/]+)/);
        return path.join(OJ_ROOT, 'SPOJ', `${m ? m[1] : cleanTitle(name)}.${ext}`);
      }
      if (isHost('onlinejudge.org') || isHost('uva.onlinejudge.org')) {
        const titleMatch = name.match(/^(\d+)\s*[-–.]\s*(.+)$/);
        const fileBase = titleMatch
          ? `UVA-${titleMatch[1]}_${utils.sanitize(titleMatch[2].trim())}`
          : utils.sanitize(name.trim() || 'problem');
        return path.join(OJ_ROOT, 'UVA', '未分類', `${fileBase}.${ext}`);
      }
    } catch (e) {
      logger.error('URL parse error', e.message);
    }
  }

  // Fallback：未匹配平台則存入目前工作區根目錄
  const fallbackDir = (workspaceFolders && workspaceFolders[0] && workspaceFolders[0].path) || OJ_ROOT;
  return path.join(fallbackDir, `${cleanTitle(name || 'problem')}.${ext}`);
};

const process = async () => {
  // 1. 每次匯入時選擇語言
  const ext = await ui.chooseItem(['py', 'cpp'], 'Select language');
  if (!ext) return 'Cancelled';

  // 2. 若目前工作區為 OJ 根目錄底下的子資料夾，詢問是否存進目前工作區
  const currentWs = workspaceFolders && workspaceFolders[0] && workspaceFolders[0].path;
  const norm = (p) => path.resolve(p).toLowerCase();
  const isSubfolder =
    Boolean(currentWs) &&
    norm(currentWs) !== norm(OJ_ROOT) &&
    norm(currentWs).startsWith(norm(OJ_ROOT) + path.sep.toLowerCase());

  let saveToCurrentWs = false;
  if (isSubfolder) {
    const choice = await ui.chooseItem(
      ['Auto route by OJ platform', `Save to current workspace (${workspaceFolders[0].name})`],
      'Select save destination',
    );
    if (!choice) return 'Cancelled';
    saveToCurrentWs = choice.startsWith('Save to current workspace');
  }

  const results = [];
  for (const p of problems) {
    try {
      const routed = await resolveProblemPath(p, ext, saveToCurrentWs);
      if (!routed) {
        results.push(null);
      } else if (saveToCurrentWs && currentWs) {
        results.push(path.join(currentWs, path.basename(routed)));
      } else {
        results.push(routed);
      }
    } catch (e) {
      logger.error('Error routing problem', e && e.message ? e.message : e);
      results.push(null);
    }
  }
  return results;
};
