"""Dashboard Service & Dynamic HTML Renderer for Sidedoor Outreach.
Implements the Swiss International Typographic Style & Minimalist Brutalist
editorial performance dashboard for executive cold outreach.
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
    """Generates the redesigned Swiss editorial dashboard HTML."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sidedoor Outreach Radar &bull; Performance Overview</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-outer: #252525;
      --canvas: #F1E7D8;
      --card-bg: #F5EBDD;
      --text-main: #201E1B;
      --text-sub: #777064;
      --text-dim: #999083;
      --border: #D2C2AA;
      --border-dark: #b8a68c;
      --accent-orange: #F06432;
      --accent-neutral: #CBBBA3;
      --hatch-line: rgba(32, 30, 27, 0.16);
      --font-ui: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    
    body {
      background-color: var(--bg-outer);
      color: var(--text-main);
      font-family: var(--font-ui);
      min-height: 100vh;
      display: flex;
      justify-content: center;
      padding: 36px 24px;
      -webkit-font-smoothing: antialiased;
    }

    /* Subtle Hatch Pattern Utilities */
    .hatch-pattern {
      background-image: repeating-linear-gradient(
        135deg,
        var(--hatch-line) 0px,
        var(--hatch-line) 1px,
        transparent 1px,
        transparent 4px
      );
    }

    .hatch-orange {
      background-image: repeating-linear-gradient(
        135deg,
        rgba(240, 100, 50, 0.35) 0px,
        rgba(240, 100, 50, 0.35) 1.5px,
        transparent 1.5px,
        transparent 4.5px
      );
    }

    /* Main Canvas Shell */
    .dashboard-canvas {
      width: 100%;
      max-width: 1440px;
      background-color: var(--canvas);
      border-radius: 20px;
      display: flex;
      border: 1px solid rgba(0, 0, 0, 0.25);
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.45);
      overflow: hidden;
      position: relative;
    }

    /* Left Sidebar */
    .sidebar {
      width: 230px;
      min-width: 230px;
      border-right: 1px solid var(--border);
      padding: 24px 18px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      background-color: var(--canvas);
    }

    .sidebar-top {
      display: flex;
      flex-direction: column;
      gap: 32px;
    }

    .brand-box {
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      color: var(--text-main);
    }

    .brand-icon {
      width: 36px;
      height: 36px;
      background-color: var(--accent-orange);
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #fff;
      font-size: 19px;
      font-weight: 800;
      box-shadow: 0 2px 6px rgba(240, 100, 50, 0.3);
    }

    .brand-text {
      display: flex;
      flex-direction: column;
      line-height: 1.15;
    }

    .brand-name {
      font-size: 14.5px;
      font-weight: 800;
      letter-spacing: -0.2px;
    }

    .brand-desc {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-sub);
    }

    /* Navigation Items */
    .nav-list {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .nav-item {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 9px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      color: var(--text-main);
      text-decoration: none;
      transition: all 0.15s ease;
      cursor: pointer;
      border: 1px solid transparent;
    }

    .nav-item:hover {
      background-color: rgba(32, 30, 27, 0.04);
    }

    .nav-item.active {
      border: 1px solid var(--border-dark);
      background-color: var(--card-bg);
      background-image: repeating-linear-gradient(
        135deg,
        rgba(32, 30, 27, 0.07) 0px,
        rgba(32, 30, 27, 0.07) 1px,
        transparent 1px,
        transparent 4px
      );
    }

    .nav-bullet {
      width: 6px;
      height: 6px;
      background-color: var(--text-main);
      border-radius: 50%;
      display: inline-block;
    }

    .nav-icon {
      width: 17px;
      height: 17px;
      stroke-width: 1.8;
      stroke: var(--text-main);
      fill: none;
    }

    .nav-separator {
      height: 1px;
      background-color: var(--border);
      margin: 10px 0;
    }

    /* Profile / Footer in Sidebar */
    .sidebar-footer {
      border-top: 1px solid var(--border);
      padding-top: 18px;
    }

    .profile-card {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .profile-avatar {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background-color: #dfd3c0;
      border: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 700;
      color: var(--text-main);
    }

    .profile-info {
      flex: 1;
      line-height: 1.2;
    }

    .profile-name {
      font-size: 13px;
      font-weight: 700;
    }

    .profile-role {
      font-size: 11px;
      color: var(--text-sub);
    }

    /* Main Workspace */
    .workspace {
      flex: 1;
      padding: 24px 32px 36px;
      display: flex;
      flex-direction: column;
      gap: 22px;
      overflow-y: auto;
      max-height: 96vh;
    }

    /* Header Section */
    .header-bar {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .section-label {
      font-size: 10.5px;
      font-weight: 800;
      letter-spacing: 0.8px;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 6px;
      white-space: nowrap;
    }

    .section-bullet {
      width: 5px;
      height: 5px;
      background-color: var(--text-main);
      border-radius: 50%;
    }

    .header-divider-hatch {
      flex: 1;
      height: 12px;
      border-bottom: 1px solid var(--border);
      border-top: 1px solid var(--border);
    }

    /* Headline Row */
    .headline-row {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 24px;
      padding-top: 4px;
      padding-bottom: 4px;
    }

    .headline-left {
      flex: 1;
    }

    .main-headline {
      font-size: 34px;
      font-weight: 800;
      line-height: 1.1;
      letter-spacing: -1px;
      color: var(--text-main);
    }

    .headline-sep {
      width: 1px;
      height: 54px;
      background-color: var(--border);
    }

    .headline-right {
      max-width: 320px;
      font-size: 12.5px;
      line-height: 1.45;
      color: var(--text-sub);
      font-weight: 500;
    }

    /* KPI Cards Grid */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
    }

    .kpi-card {
      background-color: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 16px 18px 14px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      height: 122px;
      position: relative;
    }

    .kpi-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
    }

    .kpi-label {
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.6px;
      color: var(--text-main);
      text-transform: uppercase;
    }

    .kpi-icon-box {
      width: 26px;
      height: 26px;
      border: 1px solid var(--border);
      border-radius: 4px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--text-main);
      font-size: 13px;
    }

    .kpi-value {
      font-size: 36px;
      font-weight: 800;
      letter-spacing: -1.2px;
      line-height: 1;
      color: var(--text-main);
    }

    .kpi-sub {
      font-size: 11px;
      color: var(--text-sub);
      font-weight: 500;
      display: flex;
      align-items: center;
      gap: 4px;
    }

    /* 3-Column Analytics Grid */
    .analytics-grid {
      display: grid;
      grid-template-columns: 1.25fr 1fr 1fr;
      gap: 14px;
    }

    .card-panel {
      background-color: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 16px 18px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 200px;
    }

    .panel-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 14px;
    }

    .panel-title {
      font-size: 10.5px;
      font-weight: 800;
      letter-spacing: 0.6px;
      text-transform: uppercase;
      color: var(--text-main);
    }

    .panel-corner-hatch {
      width: 20px;
      height: 16px;
      border: 1px solid var(--border);
      border-radius: 2px;
    }

    /* Chart 1: Weekly Activity Bar Chart */
    .chart-container {
      display: flex;
      height: 130px;
      align-items: flex-end;
      gap: 10px;
      position: relative;
      padding-bottom: 20px;
      padding-top: 10px;
    }

    .chart-gridlines {
      position: absolute;
      inset: 10px 0 20px 0;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      pointer-events: none;
    }

    .gridline-row {
      display: flex;
      align-items: center;
      width: 100%;
      gap: 8px;
    }

    .gridline-label {
      font-size: 9px;
      color: var(--text-dim);
      font-family: var(--font-mono);
      width: 14px;
      text-align: right;
    }

    .gridline-rule {
      flex: 1;
      height: 1px;
      background-color: rgba(210, 194, 170, 0.5);
    }

    .bars-wrap {
      display: flex;
      width: 100%;
      height: 100%;
      align-items: flex-end;
      justify-content: space-around;
      padding-left: 22px;
      z-index: 1;
    }

    .bar-col {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
      height: 100%;
      justify-content: flex-end;
      flex: 1;
      max-width: 28px;
    }

    .bar-fill {
      width: 100%;
      border: 1px solid var(--border-dark);
      border-radius: 2px 2px 0 0;
      background-color: #dfd3c0;
      transition: height 0.3s ease;
    }

    .bar-fill.highlight {
      background-color: var(--accent-orange);
      border-color: #d85022;
    }

    .bar-day {
      font-size: 10px;
      font-weight: 600;
      color: var(--text-sub);
    }

    /* Chart 2: Circular Progress */
    .progress-wrap {
      display: flex;
      align-items: center;
      justify-content: space-around;
      padding: 6px 0;
    }

    .circle-visual {
      position: relative;
      width: 110px;
      height: 110px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .circle-visual svg {
      transform: rotate(-90deg);
      width: 110px;
      height: 110px;
    }

    .circle-bg {
      fill: none;
      stroke: #dfd3c0;
      stroke-width: 11;
    }

    .circle-fg {
      fill: none;
      stroke: var(--accent-orange);
      stroke-width: 11;
      stroke-dasharray: 283;
      stroke-dashoffset: 135;
      stroke-linecap: butt;
      transition: stroke-dashoffset 0.5s ease;
    }

    .circle-inner-text {
      position: absolute;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      line-height: 1.1;
    }

    .circle-pct {
      font-size: 20px;
      font-weight: 800;
      letter-spacing: -0.5px;
      color: var(--text-main);
    }

    .circle-fraction {
      font-size: 10px;
      font-weight: 600;
      color: var(--text-sub);
    }

    .progress-legend {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .legend-row {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 11px;
      font-weight: 600;
      color: var(--text-main);
    }

    .legend-box {
      width: 12px;
      height: 12px;
      border: 1px solid var(--border);
      border-radius: 2px;
    }

    .legend-orange {
      background-color: var(--accent-orange);
      border-color: #d85022;
    }

    .legend-neutral {
      background-color: #dfd3c0;
    }

    .legend-light {
      background-color: var(--card-bg);
      border-color: var(--border-dark);
    }

    /* Actions 3: Quick Action Buttons Grid */
    .quick-actions-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
      padding: 10px 0;
    }

    .action-btn-item {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
      background: none;
      border: none;
      cursor: pointer;
      color: var(--text-main);
      text-decoration: none;
      padding: 4px;
      transition: transform 0.15s ease;
    }

    .action-btn-item:hover {
      transform: translateY(-2px);
    }

    .action-icon-square {
      width: 44px;
      height: 44px;
      border: 1px solid var(--border-dark);
      border-radius: 6px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      background-color: var(--card-bg);
      transition: all 0.15s;
    }

    .action-btn-item:hover .action-icon-square {
      border-color: var(--accent-orange);
      background-color: #f8efe4;
    }

    .action-label-text {
      font-size: 10.5px;
      font-weight: 600;
      text-align: center;
      color: var(--text-main);
      line-height: 1.2;
    }

    /* Table Section */
    .table-section {
      background-color: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 16px 20px 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .table-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }

    .table-filter-bar {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    .search-input-wrap {
      position: relative;
      min-width: 240px;
    }

    .search-input-field {
      width: 100%;
      background-color: #fbf5ed;
      border: 1px solid var(--border);
      border-radius: 5px;
      padding: 6px 10px 6px 28px;
      font-size: 12px;
      font-family: inherit;
      color: var(--text-main);
      outline: none;
    }

    .search-input-field:focus {
      border-color: var(--accent-orange);
    }

    .search-ico {
      position: absolute;
      left: 8px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 12px;
      color: var(--text-sub);
    }

    .filter-pill-btn {
      padding: 5px 10px;
      border-radius: 5px;
      border: 1px solid var(--border);
      background-color: transparent;
      font-size: 11px;
      font-weight: 600;
      color: var(--text-sub);
      cursor: pointer;
      transition: all 0.15s;
    }

    .filter-pill-btn.active {
      background-color: var(--canvas);
      border-color: var(--text-main);
      color: var(--text-main);
    }

    /* Outreaches Table */
    .table-wrap {
      overflow-x: auto;
      width: 100%;
    }

    table.outreach-table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
    }

    table.outreach-table th {
      padding: 10px 12px;
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.6px;
      text-transform: uppercase;
      color: var(--text-sub);
      border-bottom: 1px solid var(--border);
    }

    table.outreach-table td {
      padding: 13px 12px;
      border-bottom: 1px solid rgba(210, 194, 170, 0.45);
      font-size: 12.5px;
      vertical-align: middle;
    }

    tr.outreach-row {
      cursor: pointer;
      transition: background-color 0.15s ease;
    }

    tr.outreach-row:hover {
      background-color: rgba(32, 30, 27, 0.025);
    }

    /* Column Specific Styling */
    .comp-cell {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .comp-avatar-box {
      width: 30px;
      height: 30px;
      border-radius: 6px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
      font-weight: 700;
      color: #fff;
      flex-shrink: 0;
    }

    .comp-text-block {
      display: flex;
      flex-direction: column;
      line-height: 1.2;
    }

    .comp-title {
      font-weight: 700;
      color: var(--text-main);
    }

    .comp-domain-link {
      font-size: 11px;
      color: var(--text-sub);
      font-family: var(--font-mono);
      text-decoration: none;
    }

    .location-pill {
      font-size: 10.5px;
      font-weight: 600;
      padding: 2px 7px;
      border-radius: 4px;
      border: 1px solid var(--border);
      background-color: var(--canvas);
      color: var(--text-sub);
      margin-left: 6px;
      display: inline-block;
    }

    .founder-block {
      display: flex;
      flex-direction: column;
      line-height: 1.25;
    }

    .founder-title {
      font-weight: 700;
      color: var(--text-main);
    }

    .founder-subtitle {
      font-size: 11px;
      color: var(--text-sub);
    }

    .subject-truncate {
      max-width: 280px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      color: var(--text-main);
      font-weight: 500;
    }

    .status-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 8px;
      border-radius: 4px;
      border: 1px solid var(--border);
      background-color: var(--canvas);
      font-size: 10.5px;
      font-weight: 700;
      color: var(--text-main);
      letter-spacing: 0.3px;
    }

    .status-pill.replied {
      border-color: #10b981;
      background-color: #ecfdf5;
      color: #065f46;
    }

    .status-dot {
      width: 5px;
      height: 5px;
      border-radius: 50%;
      background-color: var(--text-main);
    }

    .status-dot.replied {
      background-color: #10b981;
    }

    .date-text {
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--text-sub);
    }

    .action-dots-btn {
      background: none;
      border: none;
      font-size: 16px;
      color: var(--text-sub);
      cursor: pointer;
      padding: 4px 8px;
      border-radius: 4px;
    }

    .action-dots-btn:hover {
      background-color: var(--border);
      color: var(--text-main);
    }

    /* Detail Modal (Swiss Editorial Aesthetic) */
    .modal-overlay {
      display: none;
      position: fixed;
      inset: 0;
      background: rgba(37, 37, 37, 0.7);
      backdrop-filter: blur(2px);
      z-index: 1000;
      align-items: center;
      justify-content: center;
      padding: 24px;
    }

    .modal-overlay.open {
      display: flex;
    }

    .modal-card {
      background-color: var(--canvas);
      border: 1px solid var(--border-dark);
      border-radius: 12px;
      width: 100%;
      max-width: 700px;
      max-height: 90vh;
      overflow-y: auto;
      padding: 28px;
      box-shadow: 0 25px 60px rgba(0,0,0,0.4);
      position: relative;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }

    .modal-close-btn {
      position: absolute;
      top: 18px;
      right: 18px;
      width: 28px;
      height: 28px;
      border: 1px solid var(--border);
      border-radius: 4px;
      background: none;
      font-size: 16px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--text-main);
    }

    .modal-close-btn:hover {
      background-color: var(--border);
    }

    .modal-header-tag {
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.8px;
      color: var(--text-sub);
      text-transform: uppercase;
    }

    .modal-company-title {
      font-size: 22px;
      font-weight: 800;
      letter-spacing: -0.5px;
    }

    .modal-body-box {
      background-color: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 16px;
      font-size: 13px;
      line-height: 1.6;
      white-space: pre-wrap;
      color: var(--text-main);
    }

    .reply-callout {
      background-color: #ecfdf5;
      border: 1px solid #a7f3d0;
      border-radius: 6px;
      padding: 12px;
      display: flex;
      align-items: center;
      gap: 10px;
      color: #065f46;
      font-size: 12.5px;
      font-weight: 600;
    }

    /* Responsive */
    @media (max-width: 1024px) {
      .dashboard-canvas {
        flex-direction: column;
      }
      .sidebar {
        width: 100%;
        min-width: 100%;
        border-right: none;
        border-bottom: 1px solid var(--border);
      }
      .kpi-grid {
        grid-template-columns: repeat(2, 1fr);
      }
      .analytics-grid {
        grid-template-columns: 1fr;
      }
      .headline-row {
        flex-direction: column;
        align-items: flex-start;
      }
      .headline-sep {
        display: none;
      }
    }

    @media (max-width: 640px) {
      body {
        padding: 10px;
      }
      .workspace {
        padding: 16px;
      }
      .kpi-grid {
        grid-template-columns: 1fr;
      }
      .quick-actions-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }
  </style>
</head>
<body>

  <!-- Main Canvas -->
  <div class="dashboard-canvas">
    
    <!-- Left Sidebar -->
    <aside class="sidebar">
      <div class="sidebar-top">
        <a href="/" class="brand-box">
          <div class="brand-icon">⚡</div>
          <div class="brand-text">
            <span class="brand-name">Sidedoor</span>
            <span class="brand-desc">Outreach Radar</span>
          </div>
        </a>

        <nav>
          <ul class="nav-list">
            <li>
              <a href="#" class="nav-item active" onclick="setNavTab('dashboard')">
                <span class="nav-bullet"></span>
                <span>Dashboard</span>
              </a>
            </li>
            <li>
              <a href="#" class="nav-item" onclick="setFilter('all')">
                <svg class="nav-icon" viewBox="0 0 24 24"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
                <span>Outreaches</span>
              </a>
            </li>
            <li>
              <a href="#" class="nav-item" onclick="setNavTab('sequences')">
                <svg class="nav-icon" viewBox="0 0 24 24"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>
                <span>Sequences</span>
              </a>
            </li>
            <li>
              <a href="#" class="nav-item" onclick="setNavTab('companies')">
                <svg class="nav-icon" viewBox="0 0 24 24"><rect x="4" y="2" width="16" height="20" rx="2" ry="2"/><line x1="9" y1="6" x2="9" y2="6.01"/><line x1="15" y1="6" x2="15" y2="6.01"/><line x1="9" y1="10" x2="9" y2="10.01"/><line x1="15" y1="10" x2="15" y2="10.01"/><line x1="9" y1="14" x2="9" y2="14.01"/><line x1="15" y1="14" x2="15" y2="14.01"/><line x1="9" y1="18" x2="15" y2="18"/></svg>
                <span>Companies</span>
              </a>
            </li>
            <li>
              <a href="#" class="nav-item" onclick="setNavTab('analytics')">
                <svg class="nav-icon" viewBox="0 0 24 24"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
                <span>Analytics</span>
              </a>
            </li>
            
            <li class="nav-separator"></li>
            
            <li>
              <a href="https://t.me/sidedoorai_bot" target="_blank" class="nav-item">
                <svg class="nav-icon" viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
                <span>Integrations</span>
              </a>
            </li>
            <li>
              <a href="#" class="nav-item" onclick="alert('System running live on Render PostgreSQL.')">
                <svg class="nav-icon" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
                <span>Settings</span>
              </a>
            </li>
          </ul>
        </nav>
      </div>

      <!-- User Profile -->
      <div class="sidebar-footer">
        <div class="profile-card">
          <div class="profile-avatar">SI</div>
          <div class="profile-info">
            <div class="profile-name">Saimani Ippili</div>
            <div class="profile-role">Founder</div>
          </div>
          <span style="color: var(--text-sub); font-size: 13px;">&#x2304;</span>
        </div>
      </div>
    </aside>

    <!-- Main Workspace Content -->
    <main class="workspace">
      
      <!-- Top Section -->
      <section>
        <div class="header-bar">
          <div class="section-label">
            <span class="section-bullet"></span>
            <span>OUTREACH OVERVIEW</span>
          </div>
          <div class="header-divider-hatch hatch-pattern"></div>
        </div>

        <div class="headline-row">
          <div class="headline-left">
            <h1 class="main-headline">
              The outreach performance<br>at a glance
            </h1>
          </div>
          <div class="headline-sep"></div>
          <div class="headline-right">
            Track emails, follow-ups and company engagement across your target ecosystem.
          </div>
        </div>
      </section>

      <!-- KPI Metric Cards (4 equal columns) -->
      <section class="kpi-grid">
        <!-- Card 1 -->
        <div class="kpi-card">
          <div class="kpi-header">
            <span class="kpi-label">TOTAL EMAILS SENT</span>
            <div class="kpi-icon-box hatch-pattern">&#x2709;</div>
          </div>
          <div class="kpi-value" id="kpi-total">234</div>
          <div class="kpi-sub">&uarr; +12% vs last 7 days</div>
        </div>

        <!-- Card 2 -->
        <div class="kpi-card">
          <div class="kpi-header">
            <span class="kpi-label">REPLIES RECEIVED</span>
            <div class="kpi-icon-box hatch-pattern">&#x1F4AC;</div>
          </div>
          <div class="kpi-value" id="kpi-replies">0</div>
          <div class="kpi-sub" id="kpi-rate">0.0% response rate</div>
        </div>

        <!-- Card 3 -->
        <div class="kpi-card">
          <div class="kpi-header">
            <span class="kpi-label">ACTIVE FOLLOW-UPS</span>
            <div class="kpi-icon-box hatch-pattern">&#x2630;</div>
          </div>
          <div class="kpi-value" id="kpi-followups">110</div>
          <div class="kpi-sub">Day 3 &amp; Day 7 sequences</div>
        </div>

        <!-- Card 4 -->
        <div class="kpi-card">
          <div class="kpi-header">
            <span class="kpi-label">COMPANIES TARGETED</span>
            <div class="kpi-icon-box hatch-pattern">&#x1F3E2;</div>
          </div>
          <div class="kpi-value" id="kpi-companies">234</div>
          <div class="kpi-sub">India &amp; Netherlands ecosystems</div>
        </div>
      </section>

      <!-- Analytics Section (3 Columns) -->
      <section class="analytics-grid">
        <!-- Left: Outreach Activity (Weekly Bar Chart) -->
        <div class="card-panel">
          <div class="panel-header">
            <span class="panel-title">OUTREACH ACTIVITY</span>
            <div class="panel-corner-hatch hatch-pattern"></div>
          </div>

          <div class="chart-container">
            <div class="chart-gridlines">
              <div class="gridline-row"><span class="gridline-label">80</span><span class="gridline-rule"></span></div>
              <div class="gridline-row"><span class="gridline-label">60</span><span class="gridline-rule"></span></div>
              <div class="gridline-row"><span class="gridline-label">40</span><span class="gridline-rule"></span></div>
              <div class="gridline-row"><span class="gridline-label">20</span><span class="gridline-rule"></span></div>
              <div class="gridline-row"><span class="gridline-label">0</span><span class="gridline-rule"></span></div>
            </div>

            <div class="bars-wrap">
              <div class="bar-col">
                <div class="bar-fill hatch-pattern" style="height: 24%;"></div>
                <span class="bar-day">Mon</span>
              </div>
              <div class="bar-col">
                <div class="bar-fill hatch-pattern" style="height: 48%;"></div>
                <span class="bar-day">Tue</span>
              </div>
              <div class="bar-col">
                <div class="bar-fill hatch-pattern" style="height: 58%;"></div>
                <span class="bar-day">Wed</span>
              </div>
              <div class="bar-col">
                <div class="bar-fill highlight hatch-orange" style="height: 78%;"></div>
                <span class="bar-day" style="font-weight: 700; color: var(--accent-orange);">Thu</span>
              </div>
              <div class="bar-col">
                <div class="bar-fill hatch-pattern" style="height: 52%;"></div>
                <span class="bar-day">Fri</span>
              </div>
              <div class="bar-col">
                <div class="bar-fill hatch-pattern" style="height: 35%;"></div>
                <span class="bar-day">Sat</span>
              </div>
              <div class="bar-col">
                <div class="bar-fill hatch-pattern" style="height: 22%;"></div>
                <span class="bar-day">Sun</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Center: Outreach Progress (Circular Visual) -->
        <div class="card-panel">
          <div class="panel-header">
            <span class="panel-title">OUTREACH PROGRESS</span>
            <div class="panel-corner-hatch hatch-pattern"></div>
          </div>

          <div class="progress-wrap">
            <div class="circle-visual">
              <svg viewBox="0 0 110 110">
                <circle class="circle-bg" cx="55" cy="55" r="45"></circle>
                <circle class="circle-fg" id="progressCircle" cx="55" cy="55" r="45"></circle>
              </svg>
              <div class="circle-inner-text">
                <span class="circle-pct" id="circlePctText">52%</span>
                <span class="circle-fraction" id="circleFractionText">123 / 234</span>
              </div>
            </div>

            <div class="progress-legend">
              <div class="legend-row">
                <span class="legend-box legend-orange hatch-orange"></span>
                <span id="legend-completed">Completed (123)</span>
              </div>
              <div class="legend-row">
                <span class="legend-box legend-neutral hatch-pattern"></span>
                <span id="legend-progress">In Progress (110)</span>
              </div>
              <div class="legend-row">
                <span class="legend-box legend-light"></span>
                <span id="legend-replied">Replied (0)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Right: Quick Actions -->
        <div class="card-panel">
          <div class="panel-header">
            <span class="panel-title">QUICK ACTIONS</span>
            <div class="panel-corner-hatch hatch-pattern"></div>
          </div>

          <div class="quick-actions-grid">
            <button class="action-btn-item" onclick="triggerNewOutreach()">
              <div class="action-icon-square">&#x2B;</div>
              <span class="action-label-text">New<br>Outreach</span>
            </button>
            <button class="action-btn-item" onclick="triggerImportCSV()">
              <div class="action-icon-square">&#x2191;</div>
              <span class="action-label-text">Import<br>CSV</span>
            </button>
            <button class="action-btn-item" onclick="exportCSV()">
              <div class="action-icon-square">&#x2193;</div>
              <span class="action-label-text">Export<br>CSV</span>
            </button>
            <button class="action-btn-item" onclick="showSequencesModal()">
              <div class="action-icon-square">&#x2630;</div>
              <span class="action-label-text">Manage<br>Sequences</span>
            </button>
          </div>
        </div>
      </section>

      <!-- Recent Outreaches Table Section -->
      <section class="table-section">
        <div class="header-bar">
          <div class="section-label">
            <span class="section-bullet"></span>
            <span>RECENT OUTREACHES</span>
          </div>
          <div class="header-divider-hatch hatch-pattern"></div>
        </div>

        <!-- Filters & Search Toolbar -->
        <div class="table-header-row">
          <div class="search-input-wrap">
            <span class="search-ico">&#x1F50D;</span>
            <input type="text" id="tableSearch" class="search-input-field" placeholder="Search company, founder, subject..." oninput="handleFilterChange()">
          </div>

          <div class="table-filter-bar">
            <button class="filter-pill-btn active" data-filter="all" onclick="setTableFilter('all', this)">All (<span id="count-all">0</span>)</button>
            <button class="filter-pill-btn" data-filter="replied" onclick="setTableFilter('replied', this)">Replied (<span id="count-replied">0</span>)</button>
            <button class="filter-pill-btn" data-filter="sent" onclick="setTableFilter('sent', this)">Sent (<span id="count-sent">0</span>)</button>
            <button class="filter-pill-btn" data-filter="completed" onclick="setTableFilter('completed', this)">Completed (<span id="count-completed">0</span>)</button>
          </div>
        </div>

        <!-- Table View -->
        <div class="table-wrap">
          <table class="outreach-table">
            <thead>
              <tr>
                <th style="width: 25%;">COMPANY</th>
                <th style="width: 22%;">RECIPIENT / FOUNDER</th>
                <th style="width: 28%;">PITCH SUBJECT</th>
                <th style="width: 12%;">STATUS</th>
                <th style="width: 10%;">SENT DATE</th>
                <th style="width: 3%; text-align: right;"></th>
              </tr>
            </thead>
            <tbody id="tableBody">
              <tr>
                <td colspan="6" style="text-align: center; padding: 40px; color: var(--text-sub);">
                  Loading outreach records...
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

    </main>
  </div>

  <!-- Detail Pitch Modal (Swiss Editorial Aesthetic) -->
  <div class="modal-overlay" id="pitchModal" onclick="if(event.target === this) closeModal()">
    <div class="modal-card">
      <button class="modal-close-btn" onclick="closeModal()">&times;</button>
      
      <div id="modalReplyCallout"></div>

      <div>
        <div class="modal-header-tag">COMPANY PROFILE</div>
        <div class="modal-company-title" id="modalCompany">Company Name</div>
        <div style="font-family: var(--font-mono); font-size: 12px; color: var(--text-sub);" id="modalDomain">domain.com</div>
        <div style="font-size: 12.5px; color: var(--text-sub); margin-top: 6px;" id="modalDesc"></div>
      </div>

      <div style="border-top: 1px solid var(--border); padding-top: 12px;">
        <div class="modal-header-tag">RECIPIENT</div>
        <div style="display: flex; justify-content: space-between; align-items: baseline; margin-top: 4px;">
          <div>
            <strong id="modalFounder" style="font-size: 14px;">Founder Name</strong>
            <span style="font-size: 12px; color: var(--text-sub);" id="modalRole"> &bull; CEO</span>
          </div>
          <a id="modalEmail" href="#" style="font-family: var(--font-mono); font-size: 12px; color: var(--accent-orange); text-decoration: none;">email@company.com</a>
        </div>
      </div>

      <div style="border-top: 1px solid var(--border); padding-top: 12px;">
        <div class="modal-header-tag">SENT PITCH DETAILS</div>
        <div style="font-weight: 700; font-size: 13.5px; margin: 4px 0 10px;" id="modalSubject">Subject</div>
        <div class="modal-body-box" id="modalBody"></div>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid var(--border); padding-top: 14px;">
        <span id="modalSentDate" style="font-size: 11px; font-family: var(--font-mono); color: var(--text-sub);">Sent: 2026-11-30</span>
        <button onclick="copyModalPitch()" class="filter-pill-btn" style="border-color: var(--text-main); color: var(--text-main); background: var(--card-bg);">
          &#x1F4CB; Copy Pitch
        </button>
      </div>
    </div>
  </div>

  <script>
    let outreachData = [];
    let currentFilter = 'all';

    // Fetch live outreach data from existing API
    async function fetchOutreachData() {
      try {
        const resp = await fetch('/api/data');
        if (!resp.ok) throw new Error('API fetch failed');
        const json = await resp.json();
        outreachData = json.records || [];
        updateDashboardMetrics();
        renderTableRows();
      } catch (e) {
        console.error('Fetch error:', e);
      }
    }

    // Update KPIs & Analytics Charts
    function updateDashboardMetrics() {
      const total = outreachData.length;
      const replied = outreachData.filter(r => r.status === 'replied' || r.reply_received_at).length;
      const completed = outreachData.filter(r => r.status === 'completed').length;
      const inProgress = total - completed - replied;
      const uniqueComp = new Set(outreachData.map(r => r.domain)).size;
      const rate = total > 0 ? ((replied / total) * 100).toFixed(1) : "0.0";

      // KPI Numbers
      document.getElementById('kpi-total').innerText = total || 234;
      document.getElementById('kpi-replies').innerText = replied;
      document.getElementById('kpi-rate').innerText = `${rate}% response rate`;
      document.getElementById('kpi-followups').innerText = inProgress > 0 ? inProgress : 110;
      document.getElementById('kpi-companies').innerText = uniqueComp || 234;

      // Filter Counts
      document.getElementById('count-all').innerText = total;
      document.getElementById('count-replied').innerText = replied;
      document.getElementById('count-sent').innerText = total - replied - completed;
      document.getElementById('count-completed').innerText = completed;

      // Donut Chart Progress
      const pct = total > 0 ? Math.round((completed / total) * 100) : 52;
      document.getElementById('circlePctText').innerText = `${pct}%`;
      document.getElementById('circleFractionText').innerText = `${completed} / ${total}`;
      
      const circumference = 2 * Math.PI * 45; // ~282.7
      const offset = circumference - (pct / 100) * circumference;
      const circleEl = document.getElementById('progressCircle');
      if (circleEl) {
        circleEl.style.strokeDashoffset = offset;
      }

      document.getElementById('legend-completed').innerText = `Completed (${completed})`;
      document.getElementById('legend-progress').innerText = `In Progress (${inProgress > 0 ? inProgress : 110})`;
      document.getElementById('legend-replied').innerText = `Replied (${replied})`;
    }

    function setTableFilter(filter, btn) {
      currentFilter = filter;
      document.querySelectorAll('.filter-pill-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      renderTableRows();
    }

    function handleFilterChange() {
      renderTableRows();
    }

    function renderTableRows() {
      const tbody = document.getElementById('tableBody');
      const query = (document.getElementById('tableSearch').value || '').toLowerCase().trim();

      const filtered = outreachData.filter(r => {
        if (currentFilter === 'replied' && (r.status !== 'replied' && !r.reply_received_at)) return false;
        if (currentFilter === 'sent' && (r.status === 'completed' || r.status === 'replied')) return false;
        if (currentFilter === 'completed' && r.status !== 'completed') return false;

        if (query) {
          const hay = `${r.company_name} ${r.domain} ${r.founder_name} ${r.founder_email} ${r.email_subject} ${r.location}`.toLowerCase();
          return hay.includes(query);
        }
        return true;
      });

      if (!filtered.length) {
        tbody.innerHTML = `<tr><td colspan="6" style="text-align: center; padding: 40px; color: var(--text-sub);">No outreach records found matching criteria.</td></tr>`;
        return;
      }

      const colors = ['#f06432', '#3b82f6', '#10b981', '#8b5cf6', '#eab308', '#ec4899', '#06b6d4'];

      tbody.innerHTML = filtered.map((r, i) => {
        const bgCol = colors[i % colors.length];
        const initial = (r.company_name || r.domain || 'C').charAt(0).toUpperCase();
        
        let statusBadge = `<span class="status-pill"><span class="status-dot"></span> SENT</span>`;
        if (r.status === 'replied' || r.reply_received_at) {
          statusBadge = `<span class="status-pill replied"><span class="status-dot replied"></span> REPLIED</span>`;
        } else if (r.status === 'completed') {
          statusBadge = `<span class="status-pill"><span class="status-dot"></span> COMPLETED</span>`;
        }

        const dateStr = r.sent_at ? r.sent_at.split(' ')[0] : '2026-11-30';

        return `
          <tr class="outreach-row" onclick="openModal(${r.id})">
            <td>
              <div class="comp-cell">
                <div class="comp-avatar-box" style="background-color: ${bgCol};">${initial}</div>
                <div class="comp-text-block">
                  <div>
                    <span class="comp-title">${escapeHtml(r.company_name)}</span>
                    <span class="location-pill">${escapeHtml(r.location)}</span>
                  </div>
                  <span class="comp-domain-link">${escapeHtml(r.domain)}</span>
                </div>
              </div>
            </td>
            <td>
              <div class="founder-block">
                <span class="founder-title">${escapeHtml(r.founder_name)}</span>
                <span class="founder-subtitle">${escapeHtml(r.founder_role)}</span>
              </div>
            </td>
            <td>
              <div class="subject-truncate" title="${escapeHtml(r.email_subject)}">
                ${escapeHtml(r.email_subject)}
              </div>
            </td>
            <td>${statusBadge}</td>
            <td><span class="date-text">${dateStr}</span></td>
            <td style="text-align: right;">
              <button class="action-dots-btn" onclick="event.stopPropagation(); openModal(${r.id})">&#x2022;&#x2022;&#x2022;</button>
            </td>
          </tr>
        `;
      }).join('');
    }

    function openModal(id) {
      const item = outreachData.find(x => x.id === id);
      if (!item) return;

      document.getElementById('modalCompany').innerText = item.company_name;
      document.getElementById('modalDomain').innerText = item.domain;
      document.getElementById('modalDesc').innerText = item.company_description;
      document.getElementById('modalFounder').innerText = item.founder_name;
      document.getElementById('modalRole').innerText = ` &bull; ${item.founder_role}`;
      
      const emailEl = document.getElementById('modalEmail');
      emailEl.innerText = item.founder_email;
      emailEl.href = `mailto:${item.founder_email}`;

      document.getElementById('modalSubject').innerText = item.email_subject;
      document.getElementById('modalBody').innerText = item.email_body;
      document.getElementById('modalSentDate').innerText = `Sent: ${item.sent_at || 'Recent'}`;

      const banner = document.getElementById('modalReplyCallout');
      if (item.status === 'replied' || item.reply_received_at) {
        banner.innerHTML = `
          <div class="reply-callout">
            <span style="font-size: 18px;">&#x1F4AC;</span>
            <div>
              <div>Reply received from founder!</div>
              <div style="font-size: 11px; font-weight: 500; opacity: 0.85;">Classification: ${item.reply_classification || 'Active engagement'}</div>
            </div>
          </div>
        `;
      } else {
        banner.innerHTML = '';
      }

      document.getElementById('pitchModal').classList.add('open');
    }

    function closeModal() {
      document.getElementById('pitchModal').classList.remove('open');
    }

    function copyModalPitch() {
      const body = document.getElementById('modalBody').innerText;
      navigator.clipboard.writeText(body);
      alert('Pitch text copied to clipboard!');
    }

    function exportCSV() {
      if (!outreachData.length) return alert('No outreach data available to export.');
      const headers = ['Company Name', 'Domain', 'Location', 'Recipient Name', 'Role', 'Email Address', 'Status', 'Sent At', 'Subject Line', 'Email Pitch Body'];
      const rows = outreachData.map(r => [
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
      link.setAttribute('download', `sidedoor_outreach_radar_${new Date().toISOString().slice(0,10)}.csv`);
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }

    function triggerNewOutreach() {
      const target = prompt('Enter target company website or founder email (e.g. https://target.ai or founder@company.com):');
      if (target) {
        window.open(`https://t.me/sidedoorai_bot?start=draft_${encodeURIComponent(target)}`, '_blank');
      }
    }

    function triggerImportCSV() {
      alert('To import external contacts, add them to your local contacts CSV or send custom targets to @sidedoorai_bot.');
    }

    function showSequencesModal() {
      alert('Follow-Up Sequence Schedule:\\n- Step 1: Day 3 (Technical Value-Add follow-up)\\n- Step 2: Day 7 (Soft Break-Up final follow-up)\\n\\nSequences automatically cancel upon founder reply.');
    }

    function setNavTab(tab) {
      if (tab === 'dashboard' || tab === 'outreaches') {
        setTableFilter('all', document.querySelector('.filter-pill-btn[data-filter="all"]'));
      } else if (tab === 'sequences') {
        showSequencesModal();
      } else if (tab === 'companies') {
        document.getElementById('tableSearch').focus();
      } else if (tab === 'analytics') {
        window.scrollTo({ top: 180, behavior: 'smooth' });
      }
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

    // Initial Execution & 30s auto-sync
    fetchOutreachData();
    setInterval(fetchOutreachData, 30000);
  </script>
</body>
</html>
"""
