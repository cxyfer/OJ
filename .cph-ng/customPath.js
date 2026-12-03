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

      // 0. Virtual Judge: 比賽依賽事歸檔，單題轉導至對應原 OJ 規則或歸入 Others/{OJ}
      if (isHost('vjudge.net') || isHost('vjudge.net.cn')) {
        const contestMatch = u.pathname.match(/^\/contest\/(\d+)/);
        if (contestMatch) {
          const cid = contestMatch[1];
          const contestRaw = group.replace(/^Virtual Judge(?:\s*-\s*|\s*$)/i, '').trim() || cid;
          const hashMatch = u.hash.match(/#problem\/([^/?#]+)/i);
          const namePrefix = name.trim().match(/^([A-Za-z0-9]+)\s*-\s*(.+)$/);
          const num = hashMatch ? hashMatch[1] : namePrefix ? namePrefix[1] : '';
          const rawTitle = namePrefix ? namePrefix[2].trim() : name.trim();
          const cleanRaw = utils.sanitize(rawTitle || 'problem');
          const fileBase = num ? `${utils.sanitize(num)}_${cleanRaw}` : cleanRaw;
          return path.join(OJ_ROOT, 'Others', 'VJudge', 'Contest', utils.sanitize(contestRaw), `${fileBase}.${ext}`);
        }

        const probMatch = u.pathname.match(/^\/problem\/([^-]+)-(.+)/);
        if (probMatch) {
          const oj = probMatch[1];
          const pid = probMatch[2];
          const ojKey = oj.toLowerCase();
          let mapped = null;

          if (ojKey === 'codeforces' || ojKey === 'gym') {
            const m = pid.match(/^(\d+)([A-Za-z]\w*)$/);
            if (m) {
              const cfUrl =
                ojKey === 'gym'
                  ? `https://codeforces.com/gym/${m[1]}/problem/${m[2]}`
                  : `https://codeforces.com/problemset/problem/${m[1]}/${m[2]}`;
              mapped = { ...problem, url: cfUrl, group: '' };
            }
          } else if (ojKey === 'atcoder') {
            const m = pid.match(/^([a-z0-9-]+?)_([a-z0-9]+)$/i);
            if (m) {
              const cid = m[1].toLowerCase();
              const letter = m[2].toUpperCase();
              const hasPrefix = /^[A-Za-z0-9]+(?:\s+[-–]\s*|\.\s*)/.test(name);
              mapped = {
                ...problem,
                url: `https://atcoder.jp/contests/${cid}/tasks/${pid}`,
                group: '',
                name: hasPrefix ? name : `${letter} - ${name || pid}`,
              };
            }
          } else if (ojKey === 'luogu') {
            mapped = { ...problem, url: `https://www.luogu.com.cn/problem/${pid}`, group: '' };
          } else if (ojKey === 'uva') {
            const hasPrefix = /^\d+\s*[-–.]\s*/.test(name);
            mapped = {
              ...problem,
              url: `https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=${pid}`,
              group: '',
              name: hasPrefix ? name : `${pid} - ${name || pid}`,
            };
          } else if (ojKey === 'spoj') {
            mapped = { ...problem, url: `https://www.spoj.com/problems/${pid}/`, group: '' };
          } else if (ojKey === 'qoj') {
            mapped = { ...problem, url: `https://qoj.ac/problem/${pid}`, group: '' };
          } else if (ojKey === 'aizu') {
            const cat = pid.includes('_') ? pid.split('_')[0] : '';
            mapped = {
              ...problem,
              url: `https://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=${pid}`,
              group: cat ? `Aizu Online Judge - ${cat}` : 'Aizu Online Judge',
            };
          } else if (ojKey === 'uoj') {
            mapped = { ...problem, url: `https://uoj.ac/problem/${pid}`, group: '' };
          } else if (ojKey === 'kattis') {
            mapped = { ...problem, url: `https://open.kattis.com/problems/${pid}`, group: '' };
          } else if (ojKey === 'hackerrank') {
            mapped = { ...problem, url: `https://www.hackerrank.com/challenges/${pid}/problem`, group: '' };
          } else if (ojKey === 'daimayuan') {
            mapped = { ...problem, url: `https://daimayuan.top/problem/${pid}`, group: '' };
          }

          if (mapped) {
            return await resolveProblemPath(mapped, ext, skipCategoryPrompt);
          }
          return path.join(OJ_ROOT, 'Others', utils.sanitize(oj), `${utils.sanitize(pid)}_${cleanTitle(name || pid)}.${ext}`);
        }
      }

      // 1. AtCoder: ABC / ARC / AWC / AGC / AHC 依小寫場次資料夾，其餘歸入 Others（優先用比賽名稱）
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
          } else if (/^agc\d+$/.test(cid)) {
            subDir = path.join('AtCoder', 'AGC', cid);
          } else if (/^ahc\d+$/.test(cid)) {
            subDir = path.join('AtCoder', 'AHC', cid);
          } else {
            const contestName = group.replace(/^AtCoder(?:\s*-\s*|\s*$)/i, '').trim();
            subDir = path.join('AtCoder', 'Others', utils.sanitize(contestName || cid));
          }

          const titleMatch = name.match(/^([A-Za-z0-9]+)(?:\s+[-–]\s*|\.\s*)(.+)$/);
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

          if (/ICPC/i.test(contestRaw)) {
            return path.join(OJ_ROOT, 'Codeforces', 'ICPC', utils.sanitize(contestRaw), filename);
          }
          if (u.pathname.includes('/gym/')) {
            return path.join(OJ_ROOT, 'Codeforces', 'Gym', cid, filename);
          }
          if (u.pathname.includes('/problemset/') || !contestRaw) {
            return path.join(OJ_ROOT, 'Codeforces', 'Problem', filename);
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

      // 3. Luogu: CCF (CSP-J/CSP-S/NOIP) / 藍橋杯依年份歸檔，比賽依 LGR 或賽事 ID，主題庫 B/P 題進 Problem/{B|P}k-{B|P}(k+999)/{B|P}h-{B|P}(h+99)
      if (isHost('luogu.com.cn')) {
        const m = u.pathname.match(/\/problem\/([A-Za-z0-9_]+)/);
        if (m) {
          const pid = m[1];
          if (/^(CF|AT)/i.test(pid)) {
            logger.info('Ignored Luogu remote OJ problem', pid);
            return null;
          }
          const cleanName = utils.sanitize(buildLuoguTitle(pid, name));
          const fileBase = ext === 'cpp' ? pid : cleanName;

          const cspMatch = name.match(/\[(CSP-[JS])2?\s*(\d{4})\]/i);
          if (cspMatch) {
            return path.join(OJ_ROOT, 'Luogu', 'CCF', cspMatch[2], cspMatch[1].toUpperCase(), `${fileBase}.${ext}`);
          }

          const noipMatch = name.match(/\[NOIP\s*(\d{4})[^\]]*\]/i);
          if (noipMatch) {
            return path.join(OJ_ROOT, 'Luogu', 'CCF', noipMatch[1], 'NOIP', `${fileBase}.${ext}`);
          }

          const lanqiaoMatch = name.match(/\[蓝桥杯\s*(\d{4})/i);
          if (lanqiaoMatch) {
            return path.join(OJ_ROOT, 'Luogu', '蓝桥杯', lanqiaoMatch[1], `${fileBase}.${ext}`);
          }

          const contestId = u.searchParams.get('contestId');
          const contestRaw = group.replace(/^Luogu(?:\s*-\s*|\s*$)/i, '').trim();
          if (contestId || contestRaw) {
            if (/LGR/i.test(contestRaw)) {
              return path.join(OJ_ROOT, 'Luogu', 'Contest', 'LGR', utils.sanitize(contestRaw), `${fileBase}.${ext}`);
            }
            const folder = contestId || utils.sanitize(contestRaw);
            return path.join(OJ_ROOT, 'Luogu', 'Contest', folder, `${fileBase}.${ext}`);
          }

          const bpMatch = pid.match(/^([BP])(\d+)$/i);
          if (bpMatch) {
            const prefix = bpMatch[1].toUpperCase();
            const num = parseInt(bpMatch[2], 10);
            const lo1000 = Math.floor(num / 1000) * 1000;
            const hi1000 = lo1000 + 999;
            const lo100 = Math.floor(num / 100) * 100;
            const hi100 = lo100 + 99;
            return path.join(
              OJ_ROOT,
              'Luogu',
              'Problem',
              `${prefix}${lo1000}-${prefix}${hi1000}`,
              `${prefix}${lo100}-${prefix}${hi100}`,
              `${fileBase}.${ext}`,
            );
          }

          if (/^U\d+/i.test(pid)) {
            return path.join(OJ_ROOT, 'Luogu', 'U', `${fileBase}.${ext}`);
          }
          if (/^T\d+/i.test(pid)) {
            return path.join(OJ_ROOT, 'Luogu', 'T', `${fileBase}.${ext}`);
          }

          return path.join(OJ_ROOT, 'Luogu', `${fileBase}.${ext}`);
        }
      }

      // 4. QOJ: ICPC / CCPC / UCUP / Contest / Problem
      if (isHost('qoj.ac')) {
        const contestRaw = group.replace(/^QOJ(?:\s*-\s*|\s*$)/i, '').trim();
        const yearMatch = contestRaw.match(/\b(20\d{2})\b/);
        const probMatch = u.pathname.match(/\/problem\/(\d+)/);
        const titleMatch = name.match(/^([A-Za-z0-9]+)\.\s*(.+)$/);
        let fileBase;
        if (titleMatch) {
          fileBase = `${titleMatch[1]}_${utils.sanitize(titleMatch[2].trim())}`;
        } else if (!contestRaw && probMatch) {
          fileBase = `${probMatch[1]}_${utils.sanitize(name.trim() || 'problem')}`;
        } else {
          fileBase = utils.sanitize(name.trim() || 'problem');
        }

        let subDir;
        if (/ICPC/i.test(contestRaw)) {
          subDir = yearMatch
            ? path.join('Others', 'QOJ', 'ICPC', yearMatch[1], utils.sanitize(contestRaw))
            : path.join('Others', 'QOJ', 'ICPC', utils.sanitize(contestRaw));
        } else if (/CCPC/i.test(contestRaw)) {
          subDir = yearMatch
            ? path.join('Others', 'QOJ', 'CCPC', yearMatch[1], utils.sanitize(contestRaw))
            : path.join('Others', 'QOJ', 'CCPC', utils.sanitize(contestRaw));
        } else if (/Universal Cup|\bUCUP\b/i.test(contestRaw)) {
          const ucupSeason = contestRaw.match(/\b(\d+(?:st|nd|rd|th)\s+Universal Cup)\b/i);
          subDir = ucupSeason
            ? path.join('Others', 'QOJ', 'UCUP', utils.sanitize(ucupSeason[1]), utils.sanitize(contestRaw))
            : path.join('Others', 'QOJ', 'UCUP', utils.sanitize(contestRaw));
        } else if (contestRaw) {
          subDir = path.join('Others', 'QOJ', 'Contest', utils.sanitize(contestRaw));
        } else {
          subDir = path.join('Others', 'QOJ', 'Problem');
        }
        return path.join(OJ_ROOT, subDir, `${fileBase}.${ext}`);
      }

      // 5. NowCoder: Contest 依系列分類，單題依題號 10000/1000 雙層分區進 Problem
      if (isHost('nowcoder.com')) {
        const contestRaw = group.replace(/^NowCoder(?:\s*-\s*|\s*$)/i, '').trim();
        if (contestRaw && u.pathname.includes('/contest/')) {
          const ncSeries = [
            ['寒假算法基础集训营', '寒假算法基础集训营'],
            ['牛客周赛', '牛客周赛'],
            ['牛客小白月赛', '牛客小白月赛'],
            ['牛客练习赛', '牛客练习赛'],
            ['牛客挑战赛', '牛客挑战赛'],
            ['暑期多校', '暑期多校训练营'],
          ];
          const matchedSeries = ncSeries.find(([kw]) => contestRaw.includes(kw));
          const series = matchedSeries ? matchedSeries[1] : 'Others';
          const idxMatch = u.pathname.match(/\/contest\/\d+\/([^/?#]+)/);
          const idx = idxMatch ? utils.sanitize(idxMatch[1]) : '';
          const cleanName = utils.sanitize(name.trim() || idx || 'problem');
          const hasIdx = idx && new RegExp(`^${idx}(?:_|\\s|\\.)`, 'i').test(cleanName);
          const fileBase =
            ext === 'cpp' && idx ? idx : idx && !hasIdx ? `${idx}_${cleanName}` : cleanName;
          return path.join(
            OJ_ROOT,
            'NowCoder',
            'Contest',
            series,
            utils.sanitize(contestRaw),
            `${fileBase}.${ext}`,
          );
        }

        const pidMatch =
          (problem.pid && String(problem.pid).match(/^\d+$/)) ||
          u.pathname.match(/\/acm\/problem\/(\d+)/) ||
          (typeof problem.problemUrl === 'string' && problem.problemUrl.match(/\/acm\/problem\/(\d+)/));
        if (pidMatch) {
          const num = parseInt(pidMatch[1] || pidMatch[0], 10);
          const lo10k = Math.floor(num / 10000) * 10000;
          const lo1k = Math.floor(num / 1000) * 1000;
          const dir10k = `NC${lo10k}-NC${lo10k + 9999}`;
          const dir1k = `NC${lo1k}-NC${lo1k + 999}`;
          const fileBase = ext === 'cpp' ? `NC${num}` : `NC${num}_${cleanTitle(name || String(num))}`;
          return path.join(OJ_ROOT, 'NowCoder', 'Problem', dir10k, dir1k, `${fileBase}.${ext}`);
        }
        return path.join(OJ_ROOT, 'NowCoder', 'Problem', `${cleanTitle(name || 'problem')}.${ext}`);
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
        const code = m ? utils.sanitize(m[1].toUpperCase()) : cleanTitle(name);
        return path.join(OJ_ROOT, 'Others', 'SPOJ', `${code}.${ext}`);
      }
      if (isHost('onlinejudge.org') || isHost('uva.onlinejudge.org')) {
        const titleMatch = name.match(/^(\d+)\s*[-–.]\s*(.+)$/);
        const fileBase = titleMatch
          ? `UVA-${titleMatch[1]}_${utils.sanitize(titleMatch[2].trim())}`
          : utils.sanitize(name.trim() || 'problem');
        return path.join(OJ_ROOT, 'UVA', '未分類', `${fileBase}.${ext}`);
      }
      if (isHost('usaco.org') || isHost('train.usaco.org')) {
        const m = group.match(
          /\b(20\d{2})\s+(December|January|February|First|Second|Third|US\s*Open)\b/i,
        );
        const divMatch = group.match(/\b(Bronze|Silver|Gold|Platinum)\b/i);
        const fileBase = cleanTitle(
          (name || 'problem')
            .replace(/^Problem\s+(\d+)\.\s*/i, 'Problem $1 ')
            .replace(/['’]/g, '_'),
        );
        if (m) {
          const year = parseInt(m[1], 10);
          const stageRaw = m[2].toLowerCase().replace(/\s+/g, '');
          const stageMap = {
            december: 'DEC',
            january: 'JAN',
            february: 'FEB',
            first: 'FIRST',
            second: 'SECOND',
            third: 'THIRD',
            usopen: 'OPEN',
          };
          const stageTag = stageMap[stageRaw] || stageRaw.toUpperCase();
          const season = stageTag === 'DEC' ? String(year + 1) : String(year);
          const yy = String(year).slice(-2);
          const div = divMatch ? divMatch[1].charAt(0).toUpperCase() + divMatch[1].slice(1).toLowerCase() : '';
          const parts = [OJ_ROOT, 'Others', 'USACO', season, `${yy}${stageTag}`];
          if (div) parts.push(div);
          parts.push(`${fileBase}.${ext}`);
          return path.join(...parts);
        }
        return path.join(OJ_ROOT, 'Others', 'USACO', 'problems', `${fileBase}.${ext}`);
      }
      if (isHost('hackerrank.com')) {
        const m = u.pathname.match(/\/challenges\/([^/]+)/);
        const slug = m ? utils.sanitize(m[1]) : cleanTitle(name || 'problem');
        const catRaw = group.replace(/^HackerRank(?:\s*-\s*|\s*$)/i, '').trim();
        const parts = catRaw ? catRaw.split(/\s+-\s+/).filter(Boolean) : [];
        const category = parts.length > 0 ? utils.sanitize(parts[parts.length - 1]) : 'Others';
        return path.join(OJ_ROOT, 'Others', 'HackerRank', category, `${slug}.${ext}`);
      }
      if (isHost('kattis.com')) {
        const m = u.pathname.match(/\/problems\/([^/]+)/);
        const pid = m ? utils.sanitize(m[1]) : cleanTitle(name || 'problem');
        const contestRaw = group.replace(/^Kattis(?:\s*-\s*|\s*$)/i, '').trim();
        if (contestRaw) {
          return path.join(OJ_ROOT, 'Others', 'Kattis', 'Contest', utils.sanitize(contestRaw), `${pid}.${ext}`);
        }
        return path.join(OJ_ROOT, 'Others', 'Kattis', `${pid}.${ext}`);
      }
      if (isHost('u-aizu.ac.jp')) {
        const idParam = u.searchParams.get('id');
        const pathLast = u.pathname.split('/').filter(Boolean).pop();
        const pid = utils.sanitize(idParam || pathLast || 'problem');
        const catRaw = group.replace(/^Aizu Online Judge(?:\s*-\s*|\s*$)/i, '').trim();
        const firstCat = catRaw ? utils.sanitize(catRaw.split(/\s+-\s+/)[0].trim()) : '';
        const title = cleanTitle(name || pid);
        const fileBase = title.toLowerCase().startsWith(pid.toLowerCase()) ? title : `${pid}_${title}`;
        return firstCat
          ? path.join(OJ_ROOT, 'Others', 'Aizu', firstCat, `${fileBase}.${ext}`)
          : path.join(OJ_ROOT, 'Others', 'Aizu', `${fileBase}.${ext}`);
      }
      if (isHost('uoj.ac')) {
        const m = u.pathname.match(/\/problem\/(\d+)/);
        const pid = m ? m[1] : cleanTitle(name || 'problem');
        const cleanName = utils.sanitize((name || 'problem').replace(/^#?\d+\.\s*/, '').trim());
        const fileBase = m ? (ext === 'cpp' ? m[1] : `${pid}_${cleanName || 'problem'}`) : cleanName;
        const contestMatch = u.pathname.match(/\/contest\/(\d+)\//);
        const contestRaw = group.replace(/^UOJ(?:\s*-\s*|\s*$)/i, '').trim();
        if (contestMatch || contestRaw) {
          const folder = utils.sanitize(contestRaw || contestMatch[1]);
          return path.join(OJ_ROOT, 'Others', 'UOJ', 'Contest', folder, `${fileBase}.${ext}`);
        }
        return path.join(OJ_ROOT, 'Others', 'UOJ', `${fileBase}.${ext}`);
      }
      if (isHost('daimayuan.top')) {
        const m = u.pathname.match(/\/problem\/(\d+)/);
        const pid = m ? m[1] : cleanTitle(name || 'problem');
        const cleanName = utils.sanitize((name || 'problem').replace(/^#?\d+\.\s*/, '').trim());
        const fileBase = m ? (ext === 'cpp' ? m[1] : `${pid}_${cleanName || 'problem'}`) : cleanName;
        const groupRaw = group.replace(/^Daimayuan Online Judge(?:\s*-\s*|\s*$)/i, '').trim();
        const courseMatch = u.pathname.match(/\/course\/(\d+)\//);
        if (courseMatch) {
          const folder = utils.sanitize(groupRaw || courseMatch[1]);
          return path.join(OJ_ROOT, 'Others', 'Daimayuan', 'Course', folder, `${fileBase}.${ext}`);
        }
        const contestMatch = u.pathname.match(/\/contest\/(\d+)\//);
        if (contestMatch || groupRaw) {
          const folder = utils.sanitize(groupRaw || contestMatch[1]);
          return path.join(OJ_ROOT, 'Others', 'Daimayuan', 'Contest', folder, `${fileBase}.${ext}`);
        }
        return path.join(OJ_ROOT, 'Others', 'Daimayuan', 'Problem', `${fileBase}.${ext}`);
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
