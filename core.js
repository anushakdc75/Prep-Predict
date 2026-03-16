/* ═══════════════════════════════════════════════════════════════
   PREP-PREDICT — Core JavaScript Components
   ═══════════════════════════════════════════════════════════════ */

// ─── Global State ───────────────────────────────────────────────
const PP = {
  theme: localStorage.getItem('pp-theme') || 'dark',
  user: JSON.parse(localStorage.getItem('pp-user') || '{"name":"Student","rank":null,"category":"GM"}'),
  savedColleges: JSON.parse(localStorage.getItem('pp-saved') || '[]'),
  chatHistory: [],

  save() {
    localStorage.setItem('pp-user', JSON.stringify(this.user));
    localStorage.setItem('pp-saved', JSON.stringify(this.savedColleges));
  },

  saveCollege(college) {
    const key = `${college.college}-${college.branch}`;
    if (!this.savedColleges.find(c => `${c.college}-${c.branch}` === key)) {
      this.savedColleges.push({ ...college, savedAt: Date.now() });
      this.save();
      toast('College saved! ✓', 'success');
      return true;
    }
    toast('Already saved', 'info');
    return false;
  },

  removeCollege(college) {
    const key = `${college.college}-${college.branch}`;
    this.savedColleges = this.savedColleges.filter(c => `${c.college}-${c.branch}` !== key);
    this.save();
  }
};

// ─── Theme System ───────────────────────────────────────────────
function initTheme() {
  document.documentElement.setAttribute('data-theme', PP.theme);
  updateThemeBtn();
}

function toggleTheme() {
  PP.theme = PP.theme === 'dark' ? 'light' : 'dark';
  localStorage.setItem('pp-theme', PP.theme);
  document.documentElement.setAttribute('data-theme', PP.theme);
  updateThemeBtn();
}

function updateThemeBtn() {
  const btn = document.getElementById('theme-toggle');
  if (btn) btn.textContent = PP.theme === 'dark' ? '☀️' : '🌙';
}

// ─── Toast Notifications ─────────────────────────────────────────
function toast(message, type = 'info', duration = 3500) {
  const container = document.getElementById('toast-container') || createToastContainer();
  const icons = { success: '✓', error: '✕', info: 'ℹ', warning: '⚠' };
  const colors = { success: '#10b981', error: '#f43f5e', info: '#6366f1', warning: '#f59e0b' };

  const el = document.createElement('div');
  el.className = `toast ${type}`;
  el.innerHTML = `
    <span style="font-size:16px;color:${colors[type]}">${icons[type]}</span>
    <span>${message}</span>
  `;
  container.appendChild(el);
  setTimeout(() => { el.style.animation = 'fadeIn 0.3s reverse both'; setTimeout(() => el.remove(), 300); }, duration);
}

function createToastContainer() {
  const div = document.createElement('div');
  div.id = 'toast-container';
  document.body.appendChild(div);
  return div;
}

// ─── Navigation ──────────────────────────────────────────────────
function initNav() {
  const nav = document.querySelector('.nav');
  if (!nav) return;

  window.addEventListener('scroll', () => {
    nav.classList.toggle('scrolled', window.scrollY > 20);
  }, { passive: true });

  // Mark active link
  const currentPath = window.location.pathname;
  document.querySelectorAll('.nav-links a').forEach(link => {
    if (link.getAttribute('href') === currentPath ||
        (currentPath !== '/' && link.getAttribute('href') !== '/' && currentPath.startsWith(link.getAttribute('href')))) {
      link.classList.add('active');
    }
  });
}

// ─── API Helper ──────────────────────────────────────────────────
async function api(endpoint, method = 'GET', body = null) {
  const opts = {
    method,
    headers: { 'Content-Type': 'application/json' }
  };
  if (body) opts.body = JSON.stringify(body);

  try {
    const res = await fetch(endpoint, opts);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } catch (err) {
    console.error(`API error [${endpoint}]:`, err);
    throw err;
  }
}

// ─── Probability Meter ───────────────────────────────────────────
function createProbMeter(container, probability, color = null) {
  const circumference = 339.3;
  const offset = circumference - (probability / 100) * circumference;

  const strokeColor = color || (probability >= 80 ? '#10b981' : probability >= 50 ? '#f59e0b' : probability >= 25 ? '#f97316' : '#f43f5e');
  const label = probability >= 80 ? 'High' : probability >= 50 ? 'Medium' : probability >= 25 ? 'Low' : 'Very Low';

  container.innerHTML = `
    <div class="prob-meter">
      <svg viewBox="0 0 120 120" width="120" height="120">
        <circle class="track" cx="60" cy="60" r="54"/>
        <circle class="fill" cx="60" cy="60" r="54" stroke="${strokeColor}"
          style="stroke-dashoffset:${circumference}; --target-offset:${offset}"/>
      </svg>
      <div class="label">
        <span class="prob-value" style="color:${strokeColor}">${probability}%</span>
        <span class="prob-text">${label}</span>
      </div>
    </div>
  `;

  // Animate after render
  requestAnimationFrame(() => {
    const fill = container.querySelector('.fill');
    if (fill) {
      setTimeout(() => {
        fill.style.transition = 'stroke-dashoffset 1.2s cubic-bezier(0.16,1,0.3,1)';
        fill.style.strokeDashoffset = offset;
      }, 100);
    }
  });
}

// ─── Animated Counter ────────────────────────────────────────────
function animateCounter(el, target, duration = 1500, prefix = '', suffix = '') {
  const start = 0;
  const startTime = performance.now();

  function update(currentTime) {
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    const current = Math.round(start + (target - start) * eased);
    el.textContent = prefix + current.toLocaleString() + suffix;
    if (progress < 1) requestAnimationFrame(update);
  }
  requestAnimationFrame(update);
}

// ─── Intersection Observer for Animations ────────────────────────
function initScrollAnimations() {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.animationPlayState = 'running';
        // Animate counters
        entry.target.querySelectorAll('[data-count]').forEach(el => {
          const target = parseFloat(el.dataset.count);
          const prefix = el.dataset.prefix || '';
          const suffix = el.dataset.suffix || '';
          animateCounter(el, target, 1500, prefix, suffix);
        });
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15 });

  document.querySelectorAll('.animate-fade-up, .animate-scale-in').forEach(el => {
    el.style.animationPlayState = 'paused';
    observer.observe(el);
  });

  // Also observe counter sections
  document.querySelectorAll('[data-count]').forEach(el => {
    const parent = el.closest('section') || el.parentElement;
    if (parent) observer.observe(parent);
  });
}

// ─── Loading Skeleton ────────────────────────────────────────────
function showSkeleton(container, count = 3) {
  container.innerHTML = Array(count).fill(`
    <div class="glass-card no-hover" style="padding:20px">
      <div class="skeleton" style="height:18px;width:60%;margin-bottom:12px"></div>
      <div class="skeleton" style="height:14px;width:80%;margin-bottom:8px"></div>
      <div class="skeleton" style="height:14px;width:45%"></div>
    </div>
  `).join('');
}

// ─── College Card Renderer ────────────────────────────────────────
function renderCollegeCard(college, showProbability = true) {
  const prob = college.probability || 0;
  const tierClass = `tier-${college.tier || 'tier3'}`;
  const tierLabel = { tier1: '🥇 Tier 1', tier2: '🥈 Tier 2', tier3: '🥉 Tier 3' }[college.tier] || 'Tier 3';

  return `
    <div class="glass-card college-card animate-fade-up">
      <div class="college-card-header">
        <div>
          <div class="college-name">${college.college}</div>
          <div class="college-branch">📚 ${college.branch}</div>
          <div style="margin-top:6px;font-size:0.8rem;color:var(--text-muted)">📍 ${college.location}</div>
        </div>
        <div style="display:flex;flex-direction:column;align-items:flex-end;gap:8px">
          <span class="badge ${tierClass}">${tierLabel}</span>
          ${showProbability ? `<span class="badge ${prob >= 70 ? 'badge-emerald' : prob >= 40 ? 'badge-amber' : 'badge-rose'}">${prob}% chance</span>` : ''}
        </div>
      </div>

      <div class="progress-bar"><div class="progress-fill" style="width:${prob}%;background:${college.probability_color || 'var(--grad-accent)'}"></div></div>

      <div class="college-stats">
        <div class="college-stat">
          <span class="college-stat-val" style="color:var(--emerald)">${college.placement_percent || 0}%</span>
          <span class="college-stat-lbl">Placement</span>
        </div>
        <div class="college-stat">
          <span class="college-stat-val" style="color:var(--accent)">₹${college.avg_package || 0}L</span>
          <span class="college-stat-lbl">Avg Package</span>
        </div>
        <div class="college-stat">
          <span class="college-stat-val" style="color:var(--amber)">${(college.cutoff || college.cutoff_gm || 0).toLocaleString()}</span>
          <span class="college-stat-lbl">Cutoff Rank</span>
        </div>
      </div>

      <div style="display:flex;gap:8px;margin-top:4px">
        <button class="btn btn-ghost btn-sm" onclick="PP.saveCollege(${JSON.stringify(college).replace(/"/g, '&quot;')})">
          🔖 Save
        </button>
        <button class="btn btn-secondary btn-sm" onclick="showCollegeDetail(${JSON.stringify(college).replace(/"/g, '&quot;')})">
          Details →
        </button>
      </div>
    </div>
  `;
}

// ─── Mobile Menu ─────────────────────────────────────────────────
function initMobileMenu() {
  const btn = document.getElementById('mobile-menu-btn');
  const menu = document.getElementById('mobile-menu');
  if (!btn || !menu) return;
  btn.addEventListener('click', () => menu.classList.toggle('open'));
  document.addEventListener('click', e => {
    if (!menu.contains(e.target) && !btn.contains(e.target)) menu.classList.remove('open');
  });
}

// ─── Chart Defaults ──────────────────────────────────────────────
function getChartDefaults() {
  const isDark = PP.theme === 'dark';
  return {
    textColor: isDark ? 'rgba(248,250,252,0.7)' : '#4a4a6a',
    gridColor: isDark ? 'rgba(255,255,255,0.06)' : 'rgba(99,102,241,0.1)',
    fontFamily: 'Sora, sans-serif',
    accentColors: ['#6366f1', '#8b5cf6', '#06b6d4', '#10b981', '#f59e0b', '#f43f5e'],
  };
}

// ─── Smooth Page Transitions ──────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  initNav();
  initScrollAnimations();
  initMobileMenu();

  document.querySelectorAll('[data-theme-toggle]').forEach(btn => {
    btn.addEventListener('click', toggleTheme);
  });

  // Page enter animation
  document.body.style.opacity = '0';
  requestAnimationFrame(() => {
    document.body.style.transition = 'opacity 0.4s ease';
    document.body.style.opacity = '1';
  });
});
