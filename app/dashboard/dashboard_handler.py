"""Dashboard Service & Dynamic HTML Renderer for Sidedoor Outreach.
Serves a responsive luxury SaaS dashboard displaying all sent founder emails,
replies, delivery metrics, and email pitch details.
"""

import json
from datetime import datetime
from sqlalchemy.orm import Session
from app.database.models import Company, Founder, Opportunity, Outreach

def get_outreach_records(db: Session):
    """Fetches all outreach records joined with founder and company details."""
    rows = (
        db.query(Outreach, Opportunity, Founder, Company)
        .join(Opportunity, Outreach.opportunity_id == Opportunity.id)
        .join(Founder, Opportunity.founder_id == Founder.id)
        .join(Company, Opportunity.company_id == Company.id)
        .order_by(Outreach.sent_at.desc().nullslast(), Outreach.id.desc())
        .all()
    )
    
    records = []
    for out, opp, founder, comp in rows:
        sent_iso = out.sent_at.strftime("%Y-%m-%d %H:%M:%S") if out.sent_at else ""
        reply_iso = out.reply_received_at.strftime("%Y-%m-%d %H:%M:%S") if out.reply_received_at else ""
        
        # Display status
        display_status = out.status or "sent"
        if out.reply_received_at or out.status == "replied":
            display_status = "replied"
        elif display_status == "completed":
            display_status = "completed"
        elif display_status == "sent":
            if out.followup_count > 0:
                display_status = f"followup_{out.followup_count}"
            else:
                display_status = "sent"
                
        records.append({
            "id": out.id,
            "company_name": comp.name or comp.domain,
            "domain": comp.domain,
            "location": comp.location or "India",
            "company_description": comp.description or "Early-stage technology startup",
            "founder_name": founder.name or "Founder",
            "founder_role": founder.role or "Founder / Leader",
            "founder_email": founder.email,
            "email_subject": out.email_subject or "(No Subject)",
            "email_body": out.email_body or "",
            "framework": out.framework or "PROOF_OF_WORK",
            "status": display_status,
            "sent_at": sent_iso,
            "reply_received_at": reply_iso,
            "reply_classification": out.reply_classification or "",
            "followup_count": out.followup_count or 0,
        })
    return records

def get_dashboard_html():
    """Generates the modern single-page dashboard HTML."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sidedoor | Live Founder Outreach Radar</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #0b0f19;
      --card-bg: rgba(17, 24, 39, 0.7);
      --card-border: rgba(255, 255, 255, 0.08);
      --card-hover: rgba(30, 41, 59, 0.6);
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
      --primary: #3b82f6;
      --primary-glow: rgba(59, 130, 246, 0.25);
      --emerald: #10b981;
      --emerald-glow: rgba(16, 185, 129, 0.2);
      --amber: #f59e0b;
      --purple: #8b5cf6;
      --accent: #06b6d4;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      background: radial-gradient(circle at top right, #1e1b4b 0%, #0b0f19 50%, #020617 100%);
      color: var(--text-main);
      min-height: 100vh;
      padding: 24px 20px 60px;
    }

    .container {
      max-width: 1400px;
      margin: 0 auto;
    }

    /* Header */
    header {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      margin-bottom: 28px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--card-border);
    }
    .brand-group {
      display: flex;
      align-items: center;
      gap: 14px;
    }
    .logo-icon {
      width: 44px;
      height: 44px;
      border-radius: 12px;
      background: linear-gradient(135deg, #3b82f6, #8b5cf6);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 22px;
      box-shadow: 0 0 20px rgba(99, 102, 241, 0.4);
    }
    .brand-title {
      font-size: 22px;
      font-weight: 800;
      letter-spacing: -0.5px;
      background: linear-gradient(135deg, #ffffff 40%, #94a3b8);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .brand-subtitle {
      font-size: 13px;
      color: var(--text-muted);
      font-weight: 500;
    }
    .header-actions {
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .badge-live {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 14px;
      background: rgba(16, 185, 129, 0.12);
      border: 1px solid rgba(16, 185, 129, 0.3);
      border-radius: 999px;
      color: #34d399;
      font-size: 12px;
      font-weight: 600;
    }
    .pulse-dot {
      width: 8px;
      height: 8px;
      background: #10b981;
      border-radius: 50%;
      box-shadow: 0 0 8px #10b981;
      animation: pulse 2s infinite;
    }
    @keyframes pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.4; transform: scale(0.8); }
    }
    .btn-tg {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 16px;
      background: rgba(59, 130, 246, 0.15);
      border: 1px solid rgba(59, 130, 246, 0.4);
      color: #60a5fa;
      text-decoration: none;
      border-radius: 10px;
      font-size: 13px;
      font-weight: 600;
      transition: all 0.2s;
    }
    .btn-tg:hover {
      background: rgba(59, 130, 246, 0.3);
      transform: translateY(-1px);
    }

    /* Metric Cards */
    .metrics-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 16px;
      margin-bottom: 28px;
    }
    .metric-card {
      background: var(--card-bg);
      backdrop-filter: blur(12px);
      border: 1px solid var(--card-border);
      border-radius: 16px;
      padding: 20px;
      position: relative;
      overflow: hidden;
      transition: all 0.2s;
    }
    .metric-card:hover {
      border-color: rgba(255, 255, 255, 0.18);
      transform: translateY(-2px);
    }
    .metric-label {
      font-size: 13px;
      font-weight: 600;
      color: var(--text-muted);
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .metric-value {
      font-size: 32px;
      font-weight: 800;
      letter-spacing: -1px;
      line-height: 1;
      margin-bottom: 6px;
    }
    .metric-sub {
      font-size: 12px;
      color: var(--text-dim);
    }

    /* Filter & Search Bar */
    .controls-card {
      background: var(--card-bg);
      backdrop-filter: blur(12px);
      border: 1px solid var(--card-border);
      border-radius: 16px;
      padding: 16px 20px;
      margin-bottom: 20px;
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
      align-items: center;
      justify-content: space-between;
    }
    .search-box {
      flex: 1;
      min-width: 280px;
      position: relative;
    }
    .search-input {
      width: 100%;
      background: rgba(15, 23, 42, 0.8);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 10px;
      padding: 10px 14px 10px 38px;
      color: #fff;
      font-size: 14px;
      outline: none;
      transition: all 0.2s;
    }
    .search-input:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px var(--primary-glow);
    }
    .search-icon {
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-dim);
      font-size: 16px;
    }
    .filter-tabs {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }
    .tab-btn {
      padding: 8px 14px;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 8px;
      color: var(--text-muted);
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s;
    }
    .tab-btn:hover {
      background: rgba(255, 255, 255, 0.08);
      color: #fff;
    }
    .tab-btn.active {
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
      box-shadow: 0 0 14px var(--primary-glow);
    }
    .btn-export {
      padding: 8px 16px;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.15);
      border-radius: 8px;
      color: #fff;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.2s;
    }
    .btn-export:hover {
      background: rgba(255, 255, 255, 0.16);
    }

    /* Outreach Table */
    .table-container {
      background: var(--card-bg);
      backdrop-filter: blur(12px);
      border: 1px solid var(--card-border);
      border-radius: 16px;
      overflow: hidden;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }
    th {
      background: rgba(15, 23, 42, 0.95);
      padding: 14px 18px;
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: var(--text-dim);
      border-bottom: 1px solid var(--card-border);
    }
    td {
      padding: 14px 18px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.04);
      font-size: 13px;
      vertical-align: middle;
    }
    tr.table-row {
      transition: background 0.15s;
      cursor: pointer;
    }
    tr.table-row:hover {
      background: var(--card-hover);
    }

    .comp-name {
      font-weight: 700;
      color: #fff;
      font-size: 14px;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .comp-domain {
      font-size: 11px;
      color: var(--text-dim);
      font-family: 'JetBrains Mono', monospace;
    }
    .founder-info {
      display: flex;
      flex-direction: column;
    }
    .founder-name {
      font-weight: 600;
      color: #e2e8f0;
    }
    .founder-role {
      font-size: 11px;
      color: var(--text-dim);
    }
    .email-chip {
      font-family: 'JetBrains Mono', monospace;
      font-size: 12px;
      color: #93c5fd;
      text-decoration: none;
    }
    .email-chip:hover {
      text-decoration: underline;
    }
    .subject-text {
      color: #cbd5e1;
      max-width: 320px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    /* Badges */
    .badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.3px;
    }
    .badge-replied {
      background: rgba(16, 185, 129, 0.18);
      border: 1px solid rgba(16, 185, 129, 0.4);
      color: #34d399;
      box-shadow: 0 0 10px rgba(16, 185, 129, 0.2);
    }
    .badge-sent {
      background: rgba(59, 130, 246, 0.15);
      border: 1px solid rgba(59, 130, 246, 0.35);
      color: #93c5fd;
    }
    .badge-followup {
      background: rgba(245, 158, 11, 0.15);
      border: 1px solid rgba(245, 158, 11, 0.35);
      color: #fcd34d;
    }
    .badge-completed {
      background: rgba(139, 92, 246, 0.15);
      border: 1px solid rgba(139, 92, 246, 0.35);
      color: #c4b5fd;
    }
    .badge-location {
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: #94a3b8;
      font-size: 10px;
      padding: 2px 6px;
      border-radius: 4px;
    }

    /* Action Buttons */
    .btn-view {
      padding: 6px 12px;
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 6px;
      color: #e2e8f0;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }
    .btn-view:hover {
      background: var(--primary);
      border-color: var(--primary);
      color: #fff;
    }

    /* Modal / Drawer */
    .modal-backdrop {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.75);
      backdrop-filter: blur(6px);
      z-index: 1000;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .modal-backdrop.open {
      display: flex;
    }
    .modal-content {
      background: #111827;
      border: 1px solid rgba(255, 255, 255, 0.15);
      border-radius: 18px;
      width: 100%;
      max-width: 720px;
      max-height: 85vh;
      overflow-y: auto;
      padding: 28px;
      position: relative;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.7);
    }
    .modal-close {
      position: absolute;
      top: 20px;
      right: 20px;
      background: rgba(255, 255, 255, 0.08);
      border: none;
      color: #94a3b8;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      font-size: 16px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .modal-close:hover {
      background: rgba(255, 255, 255, 0.2);
      color: #fff;
    }
    .modal-section {
      margin-bottom: 20px;
    }
    .modal-section-title {
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: var(--text-dim);
      margin-bottom: 8px;
      font-weight: 700;
    }
    .modal-email-body {
      background: rgba(15, 23, 42, 0.9);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 12px;
      padding: 16px;
      font-size: 13px;
      line-height: 1.6;
      color: #e2e8f0;
      white-space: pre-wrap;
      font-family: inherit;
    }
    .reply-alert-box {
      background: rgba(16, 185, 129, 0.12);
      border: 1px solid rgba(16, 185, 129, 0.35);
      border-radius: 12px;
      padding: 14px;
      margin-bottom: 20px;
      display: flex;
      align-items: flex-start;
      gap: 12px;
    }

    /* Empty state */
    .empty-state {
      padding: 60px 20px;
      text-align: center;
      color: var(--text-muted);
    }
  </style>
</head>
<body>
  <div class="container">
    <!-- Header -->
    <header>
      <div class="brand-group">
        <div class="logo-icon">⚡</div>
        <div>
          <div class="brand-title">Sidedoor Outreach Radar</div>
          <div class="brand-subtitle">Executive cold outreach & founder reply intelligence &bull; Saimani Ippili</div>
        </div>
      </div>
      <div class="header-actions">
        <span class="badge-live"><span class="pulse-dot"></span> Live Cloud Sync</span>
        <button onclick="fetchData()" class="btn-export" style="background: rgba(59, 130, 246, 0.2); border-color: rgba(59, 130, 246, 0.4);">🔄 Refresh</button>
        <a href="https://t.me/sidedoorai_bot" target="_blank" class="btn-tg">✈️ Open Telegram Bot</a>
      </div>
    </header>

    <!-- Metrics Grid -->
    <div class="metrics-grid">
      <div class="metric-card">
        <div class="metric-label">
          <span>TOTAL EMAILS SENT</span>
          <span style="font-size: 16px;">🚀</span>
        </div>
        <div class="metric-value" id="stat-total" style="color: #60a5fa;">--</div>
        <div class="metric-sub" id="stat-companies">Across verified startups</div>
      </div>

      <div class="metric-card">
        <div class="metric-label">
          <span>REPLIES RECEIVED</span>
          <span style="font-size: 16px;">💬</span>
        </div>
        <div class="metric-value" id="stat-replies" style="color: #34d399;">--</div>
        <div class="metric-sub" id="stat-reply-rate">Response rate calculation</div>
      </div>

      <div class="metric-card">
        <div class="metric-label">
          <span>ACTIVE FOLLOW-UPS</span>
          <span style="font-size: 16px;">⏳</span>
        </div>
        <div class="metric-value" id="stat-followups" style="color: #fcd34d;">--</div>
        <div class="metric-sub">Day 3 & Day 7 sequences</div>
      </div>

      <div class="metric-card">
        <div class="metric-label">
          <span>COMPANIES TARGETED</span>
          <span style="font-size: 16px;">🏢</span>
        </div>
        <div class="metric-value" id="stat-unique-comp" style="color: #c4b5fd;">--</div>
        <div class="metric-sub">India & Netherlands ecosystems</div>
      </div>
    </div>

    <!-- Controls Bar -->
    <div class="controls-card">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input type="text" id="searchInput" class="search-input" placeholder="Search company, founder, email, or keywords..." oninput="filterData()">
      </div>
      <div class="filter-tabs">
        <button class="tab-btn active" data-filter="all" onclick="setFilter('all', this)">All Outreaches (<span id="count-all">0</span>)</button>
        <button class="tab-btn" data-filter="replied" onclick="setFilter('replied', this)">💬 Replied (<span id="count-replied">0</span>)</button>
        <button class="tab-btn" data-filter="sent" onclick="setFilter('sent', this)">📬 Sent (<span id="count-sent">0</span>)</button>
        <button class="tab-btn" data-filter="completed" onclick="setFilter('completed', this)">✅ Completed (<span id="count-completed">0</span>)</button>
      </div>
      <button class="btn-export" onclick="exportCSV()">📥 Export to CSV</button>
    </div>

    <!-- Outreach Table -->
    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th>Company</th>
            <th>Recipient Founder</th>
            <th>Email</th>
            <th>Pitch Subject</th>
            <th>Status</th>
            <th>Sent Date</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody id="outreachTableBody">
          <tr>
            <td colspan="7" class="empty-state">Loading outreach intelligence...</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- Details Modal -->
  <div class="modal-backdrop" id="detailsModal">
    <div class="modal-content">
      <button class="modal-close" onclick="closeModal()">&times;</button>
      
      <div id="modalReplyBanner"></div>

      <div class="modal-section">
        <div class="modal-section-title">TARGET DETAILS</div>
        <h2 id="modalCompany" style="font-size: 20px; font-weight: 800; margin-bottom: 4px;"></h2>
        <div id="modalDomain" style="color: var(--text-dim); font-size: 13px; font-family: 'JetBrains Mono', monospace; margin-bottom: 10px;"></div>
        <div id="modalDescription" style="font-size: 13px; color: var(--text-muted); line-height: 1.5;"></div>
      </div>

      <div class="modal-section">
        <div class="modal-section-title">RECIPIENT</div>
        <div style="display: flex; justify-content: space-between; align-items: center; background: rgba(255,255,255,0.03); padding: 12px 14px; border-radius: 8px;">
          <div>
            <div id="modalFounder" style="font-weight: 700; color: #fff;"></div>
            <div id="modalRole" style="font-size: 12px; color: var(--text-dim);"></div>
          </div>
          <div>
            <a id="modalEmail" href="#" class="email-chip"></a>
          </div>
        </div>
      </div>

      <div class="modal-section">
        <div class="modal-section-title">OUTREACH PITCH</div>
        <div style="font-weight: 600; font-size: 14px; margin-bottom: 8px;" id="modalSubject"></div>
        <div class="modal-email-body" id="modalBody"></div>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: center; padding-top: 10px;">
        <span id="modalSentAt" style="font-size: 12px; color: var(--text-dim);"></span>
        <button onclick="copyPitch()" class="btn-export">📋 Copy Pitch Text</button>
      </div>
    </div>
  </div>

  <script>
    let allRecords = [];
    let currentFilter = 'all';

    async function fetchData() {
      try {
        const resp = await fetch('/api/data');
        if (!resp.ok) throw new Error('API request failed');
        const data = await resp.json();
        allRecords = data.records || [];
        updateStats();
        filterData();
      } catch (err) {
        console.error('Fetch error:', err);
        document.getElementById('outreachTableBody').innerHTML = `
          <tr><td colspan="7" class="empty-state" style="color: #ef4444;">Failed to load data. Please retry.</td></tr>
        `;
      }
    }

    function updateStats() {
      const total = allRecords.length;
      const replied = allRecords.filter(r => r.status === 'replied' || r.reply_received_at).length;
      const sent = allRecords.filter(r => r.status.startsWith('sent') || r.status.startsWith('followup')).length;
      const completed = allRecords.filter(r => r.status === 'completed').length;
      const uniqueCompanies = new Set(allRecords.map(r => r.domain)).size;
      const rate = total > 0 ? ((replied / total) * 100).toFixed(1) : 0;

      document.getElementById('stat-total').innerText = total;
      document.getElementById('stat-replies').innerText = replied;
      document.getElementById('stat-reply-rate').innerText = `${rate}% response rate`;
      document.getElementById('stat-followups').innerText = sent;
      document.getElementById('stat-unique-comp').innerText = uniqueCompanies;

      document.getElementById('count-all').innerText = total;
      document.getElementById('count-replied').innerText = replied;
      document.getElementById('count-sent').innerText = sent;
      document.getElementById('count-completed').innerText = completed;
    }

    function setFilter(filter, el) {
      currentFilter = filter;
      document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
      el.classList.add('active');
      filterData();
    }

    function filterData() {
      const query = (document.getElementById('searchInput').value || '').toLowerCase().trim();
      
      const filtered = allRecords.filter(row => {
        // Tab filter
        let matchesTab = true;
        if (currentFilter === 'replied') {
          matchesTab = row.status === 'replied' || !!row.reply_received_at;
        } else if (currentFilter === 'sent') {
          matchesTab = row.status.startsWith('sent') || row.status.startsWith('followup');
        } else if (currentFilter === 'completed') {
          matchesTab = row.status === 'completed';
        }

        if (!matchesTab) return false;

        // Search filter
        if (query) {
          const matchText = `${row.company_name} ${row.domain} ${row.founder_name} ${row.founder_email} ${row.email_subject} ${row.location}`.toLowerCase();
          return matchText.includes(query);
        }
        return true;
      });

      renderTable(filtered);
    }

    function renderTable(records) {
      const tbody = document.getElementById('outreachTableBody');
      if (!records.length) {
        tbody.innerHTML = `<tr><td colspan="7" class="empty-state">No matching outreaches found.</td></tr>`;
        return;
      }

      tbody.innerHTML = records.map(r => {
        let badgeHtml = '';
        if (r.status === 'replied' || r.reply_received_at) {
          badgeHtml = `<span class="badge badge-replied">💬 Replied</span>`;
        } else if (r.status.startsWith('followup')) {
          badgeHtml = `<span class="badge badge-followup">⏳ Follow-up ${r.followup_count || 1}</span>`;
        } else if (r.status === 'completed') {
          badgeHtml = `<span class="badge badge-completed">✅ Sequence Done</span>`;
        } else {
          badgeHtml = `<span class="badge badge-sent">📬 Sent</span>`;
        }

        const dateStr = r.sent_at ? r.sent_at.split(' ')[0] : 'Recent';

        return `
          <tr class="table-row" onclick="openModal(${r.id})">
            <td>
              <div class="comp-name">
                ${escapeHtml(r.company_name)}
                <span class="badge-location">${escapeHtml(r.location)}</span>
              </div>
              <div class="comp-domain">${escapeHtml(r.domain)}</div>
            </td>
            <td>
              <div class="founder-info">
                <span class="founder-name">${escapeHtml(r.founder_name)}</span>
                <span class="founder-role">${escapeHtml(r.founder_role)}</span>
              </div>
            </td>
            <td>
              <a href="mailto:${escapeHtml(r.founder_email)}" class="email-chip" onclick="event.stopPropagation()">${escapeHtml(r.founder_email)}</a>
            </td>
            <td>
              <div class="subject-text" title="${escapeHtml(r.email_subject)}">${escapeHtml(r.email_subject)}</div>
            </td>
            <td>${badgeHtml}</td>
            <td style="color: var(--text-dim); font-size: 12px;">${dateStr}</td>
            <td>
              <button class="btn-view" onclick="event.stopPropagation(); openModal(${r.id})">View Pitch &rarr;</button>
            </td>
          </tr>
        `;
      }).join('');
    }

    function openModal(id) {
      const item = allRecords.find(r => r.id === id);
      if (!item) return;

      document.getElementById('modalCompany').innerText = item.company_name;
      document.getElementById('modalDomain').innerText = item.domain;
      document.getElementById('modalDescription').innerText = item.company_description;
      document.getElementById('modalFounder').innerText = item.founder_name;
      document.getElementById('modalRole').innerText = item.founder_role;
      
      const emailEl = document.getElementById('modalEmail');
      emailEl.innerText = item.founder_email;
      emailEl.href = `mailto:${item.founder_email}`;

      document.getElementById('modalSubject').innerText = item.email_subject;
      document.getElementById('modalBody').innerText = item.email_body;
      document.getElementById('modalSentAt').innerText = `Sent: ${item.sent_at || 'Recently'}`;

      const banner = document.getElementById('modalReplyBanner');
      if (item.status === 'replied' || item.reply_received_at) {
        banner.innerHTML = `
          <div class="reply-alert-box">
            <span style="font-size: 20px;">💬</span>
            <div>
              <div style="font-weight: 700; color: #34d399;">Reply Received from Founder!</div>
              <div style="font-size: 12px; color: #a7f3d0;">Status: ${item.reply_classification || 'Active conversation'} &bull; Check Gmail thread directly.</div>
            </div>
          </div>
        `;
      } else {
        banner.innerHTML = '';
      }

      document.getElementById('detailsModal').classList.add('open');
    }

    function closeModal() {
      document.getElementById('detailsModal').classList.remove('open');
    }

    document.getElementById('detailsModal').addEventListener('click', (e) => {
      if (e.target.id === 'detailsModal') closeModal();
    });

    function copyPitch() {
      const body = document.getElementById('modalBody').innerText;
      navigator.clipboard.writeText(body);
      alert('Pitch text copied to clipboard!');
    }

    function exportCSV() {
      if (!allRecords.length) return alert('No data to export');
      const headers = ['Company Name', 'Domain', 'Location', 'Recipient Name', 'Role', 'Email', 'Status', 'Sent At', 'Subject', 'Email Body'];
      const rows = allRecords.map(r => [
        `"${(r.company_name || '').replace(/"/g, '""')}"`,
        `"${(r.domain || '').replace(/"/g, '""')}"`,
        `"${(r.location || '').replace(/"/g, '""')}"`,
        `"${(r.founder_name || '').replace(/"/g, '""')}"`,
        `"${(r.founder_role || '').replace(/"/g, '""')}"`,
        `"${(r.founder_email || '').replace(/"/g, '""')}"`,
        `"${(r.status || '').replace(/"/g, '""')}"`,
        `"${(r.sent_at || '').replace(/"/g, '""')}"`,
        `"${(r.email_subject || '').replace(/"/g, '""')}"`,
        `"${(r.email_body || '').replace(/"/g, '""')}"`,
      ]);

      const csvContent = 'data:text/csv;charset=utf-8,' + [headers.join(','), ...rows.map(e => e.join(','))].join('\\n');
      const encodedUri = encodeURI(csvContent);
      const link = document.createElement('a');
      link.setAttribute('href', encodedUri);
      link.setAttribute('download', `sidedoor_outreach_export_${new Date().toISOString().slice(0,10)}.csv`);
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }

    function escapeHtml(str) {
      if (!str) return '';
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }

    // Initial Load
    fetchData();
    setInterval(fetchData, 30000); // 30s auto-refresh
  </script>
</body>
</html>
"""
