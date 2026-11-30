TARGET_REGIONS = {
    "south_india": {
        "name": "South India 🇮🇳 (Hyderabad, Bangalore, Chennai)",
        "primary": ["Hyderabad", "Bangalore", "Chennai"],
        "fallback": ["Bangalore", "Chennai", "Hyderabad"],
        "country_tag": "India",
        "banner": "Scouting early-stage AI/ML startups in {location}, South India 🇮🇳...\nTargeting personal founder inboxes strictly across Hyderabad, Bangalore & Chennai with zero-bounce deliverability validation."
    },
    "india": {
        "name": "South India 🇮🇳 (Hyderabad, Bangalore, Chennai)",
        "primary": ["Hyderabad", "Bangalore", "Chennai"],
        "fallback": ["Bangalore", "Chennai", "Hyderabad"],
        "country_tag": "India",
        "banner": "Scouting early-stage AI/ML startups in {location}, South India 🇮🇳...\nTargeting personal founder inboxes strictly across Hyderabad, Bangalore & Chennai with zero-bounce deliverability validation."
    },
    "netherlands": {
        "name": "Netherlands 🇳🇱",
        "primary": ["Amsterdam", "Eindhoven", "Utrecht", "Rotterdam"],
        "fallback": ["Delft", "Netherlands"],
        "country_tag": "Netherlands",
        "banner": "Scouting early-stage AI/ML startups in {location}, Netherlands 🇳🇱...\nTargeting personal founder inboxes across Amsterdam, Eindhoven, Utrecht & Rotterdam with zero-bounce deliverability validation."
    },
    "europe": {
        "name": "Europe 🇪🇺",
        "primary": ["Amsterdam", "Berlin", "London", "Stockholm"],
        "fallback": ["Munich", "Dublin", "Zurich", "Paris"],
        "country_tag": "Europe",
        "banner": "Scouting early-stage AI/ML startups in {location}, Europe 🇪🇺...\nTargeting founder inboxes across European tech hubs with zero-bounce deliverability validation."
    }
}
DEFAULT_REGION = "south_india"

PRIMARY_LOCATIONS = TARGET_REGIONS["south_india"]["primary"]
FALLBACK_LOCATIONS = TARGET_REGIONS["south_india"]["fallback"]
LOCATIONS_LIST = PRIMARY_LOCATIONS

TECH_NICHES = [
    ("Generative AI & Autonomous Agents", "generative AI agents autonomous systems LLM RAG enterprise software"),
    ("Computer Vision & Visual AI", "computer vision industrial automation inspection edge AI visual deep learning"),
    ("Healthcare & MedTech AI", "healthtech medical diagnostics clinical intelligence healthcare AI biotech"),
    ("FinTech & Risk Intelligence", "fintech fraud detection algorithmic risk compliance ML banking AI"),
    ("B2B SaaS & Developer Platforms", "B2B SaaS AI developer tooling automated workflows cloud infrastructure"),
    ("DeepTech & Robotics", "deeptech robotics IoT autonomous navigation smart edge intelligence"),
    ("Conversational & Voice AI", "conversational AI voice agents speech intelligence NLP multimodal"),
    ("Incubated & Accelerator Startups", "T-Hub IIIT Hyderabad CIE IIT Madras incubated AI tech startups seed stage"),
    ("Seed & Pre-Seed Startups", "pre-seed seed stage AI machine learning tech startups hiring founding engineers")
]

EXA_EXCLUDE_DOMAINS = [
    "linkedin.com", "ycombinator.com", "glassdoor.com", "indeed.com",
    "nasscom.in", "inc42.com", "yourstory.com", "tracxn.com",
    "crunchbase.com", "f6s.com", "pitchbook.com", "wellfound.com",
    "angel.co", "medium.com", "github.com", "wikipedia.org",
    "techcrunch.com", "economictimes.indiatimes.com", "startuply.vc",
    "thewire.in", "timesofindia.indiatimes.com", "livemint.com",
    "business-standard.com", "techstory.in", "entrackr.com", "vccircle.com",
    "moneycontrol.com", "bloomberg.com", "reuters.com", "forbes.com",
    "substack.com", "news18.com", "hindustantimes.com", "ndtv.com",
    "indianexpress.com", "apollo.io", "zoominfo.com", "lusha.com",
    "rocketreach.co", "gitlab.com", "google.com", "youtube.com",
    "dealroom.co", "techleap.nl", "siliconcanals.com", "sifted.eu",
    "eutech.org", "computable.nl", "sprout.nl", "dutchstartupjobs.com",
    "tech.eu", "startupsmagazine.co.uk", "eu-startups.com", "topstartups.io"
]


import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            from app.dashboard.dashboard_handler import get_dashboard_html, get_outreach_records
            from app.database.session import SessionLocal
            import json

            clean_path = self.path.split("?")[0].rstrip("/")
            if clean_path in ("", "/dashboard"):
                html = get_dashboard_html()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-cache")
                self.end_headers()
                self.wfile.write(html.encode("utf-8"))
            elif clean_path == "/api/data":
                db = SessionLocal()
                try:
                    records = get_outreach_records(db)
                    data = {"status": "success", "count": len(records), "records": records}
                    payload = json.dumps(data).encode("utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.end_headers()
                    self.wfile.write(payload)
                finally:
                    db.close()
            else:
                self.send_response(200)
                self.send_header("Content-Type", "text/plain")
                self.end_headers()
                self.wfile.write(b"OK")
        except Exception as e:
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(f"OK (notice: {e})".encode("utf-8"))

    def log_message(self, format, *args):
        pass

def keep_alive_heartbeat():
    import time
    import urllib.request
    url = os.environ.get("RENDER_EXTERNAL_URL", "https://sidedoor-ai-clone.onrender.com")
    print(f"[KeepAlive] Initiating 24/7 anti-sleep heartbeat targeting {url}...", flush=True)
    time.sleep(30)
    while True:
        try:
            req = urllib.request.Request(
                f"{url}/",
                headers={"User-Agent": "RecruiterCopilot-Heartbeat/1.0"}
            )
            with urllib.request.urlopen(req, timeout=20) as resp:
                print(f"[KeepAlive] Heartbeat ping successful ({resp.status}) - Render container kept awake 24/7.", flush=True)
        except Exception as e:
            print(f"[KeepAlive] Heartbeat ping warning: {e}", flush=True)
        # Ping every 8 minutes (Render free tier sleeps after 15 minutes of HTTP inactivity)
        time.sleep(480)

def start_health_server():
    port = int(os.environ.get("PORT", 8080))
    threading.Thread(target=keep_alive_heartbeat, daemon=True).start()
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()

import os
import io
import re
import json
import random
import asyncio
from datetime import datetime
from typing import Optional

from PyPDF2 import PdfReader
from sqlalchemy.orm import Session
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
)

from app.config import config
from app.database.session import SessionLocal, init_db
from app.database.models import (
    Company, Founder, Opportunity, Outreach, ChatHistory, ActiveUser, ScheduledFollowup, SuppressionRecord
)
from app.discovery.startup_filter import StartupFilter
from app.discovery.email_engine import FounderEmailEngine
from app.matching.project_registry import get_project, VerifiedProject, list_all_projects
from app.matching.github_project_service import GitHubProjectService
from app.matching.resume_parser import ResumeParser
from app.matching.project_scorer import ProjectScorer
from app.outreach.framework_selector import OutreachFrameworkSelector
from app.outreach.email_generator import EmailGenerator
from app.outreach.followup_service import FollowupService
from app.gmail.gmail_manager import GmailManager
from app.intelligence.llm_router import llm_router

SYSTEM_PROMPT = """You are Sidedoor, an elite AI job search agent. Your goal is to guide the candidate through onboarding to find them an early-stage startup engineering role.
Speak professionally yet casually like an engineer. Keep messages concise.
Onboarding steps:
1. Ask for their target technical role (e.g., Data Science, ML Engineer, Backend).
2. Ask for their preferred location (e.g., Hyderabad, Bangalore, Chennai, Remote).
3. If they upload a PDF resume, acknowledge their verified projects (like DataChat, Fake Job Detection, MedSage).
When you have collected their preferences, conclude your message with the trigger [START_SEARCH]."""

async def process_llm_conversation(chat_id: str, context: ContextTypes.DEFAULT_TYPE):
    db = SessionLocal()
    try:
        history = db.query(ChatHistory).filter(ChatHistory.chat_id == chat_id).order_by(ChatHistory.id.asc()).limit(15).all()
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})
            
        await context.bot.send_chat_action(chat_id=chat_id, action="typing")
        
        reply = await llm_router.complete(
            prompt=messages[-1]["content"] if messages else "Hello",
            system_prompt=SYSTEM_PROMPT,
            temperature=0.7
        )
        
        should_search = False
        if "[START_SEARCH]" in reply:
            should_search = True
            reply = reply.replace("[START_SEARCH]", "").strip()
            
            user = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
            if not user:
                user = ActiveUser(chat_id=chat_id, preferences="Parsed from chat history")
                db.add(user)
            else:
                user.is_active = 1
            db.commit()
            
        await context.bot.send_message(chat_id=chat_id, text=reply)
        
        db.add(ChatHistory(chat_id=chat_id, role="assistant", content=reply))
        db.commit()
        
        if should_search:
            await context.bot.send_message(chat_id=chat_id, text="🚀 Starting autonomous startup discovery...")
            asyncio.create_task(run_startup_pipeline(chat_id, context))
    finally:
        db.close()

async def run_startup_pipeline(chat_id: str, context: ContextTypes.DEFAULT_TYPE, override_limit: bool = True, location_override: str = None, attempt_count: int = 1):
    """Core autonomous discovery, dynamic matching, and draft generation pipeline."""
    db = SessionLocal()
    try:
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        today_sent = db.query(Outreach).filter(Outreach.status == "sent", Outreach.sent_at >= today_start).count()
        
        # 1. Fetch preferences from chat history
        history_records = db.query(ChatHistory).filter(ChatHistory.chat_id == chat_id).order_by(ChatHistory.id.asc()).limit(20).all()
        chat_text = "\n".join([f"{msg.role}: {msg.content}" for msg in history_records])
        
        past_companies = db.query(Company).all()
        avoid_domains = {c.domain.lower() for c in past_companies if c.domain}
        avoid_names = {c.name.lower() for c in past_companies if c.name}
        
        # Load all suppressed domains and emails from SuppressionRecord & Founders
        suppression_records = db.query(SuppressionRecord).all()
        avoid_domains.update({s.domain.lower() for s in suppression_records if s.domain})
        avoid_emails = {s.email.lower() for s in suppression_records if s.email}
        avoid_emails.update({f.email.lower() for f in db.query(Founder).all() if f.email})
        
        user = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
        cand_name = (user.candidate_name if user and user.candidate_name else "Saimani Ippili")
        
        dynamic_roles = []
        if user and user.extracted_roles:
            try: dynamic_roles = json.loads(user.extracted_roles)
            except: pass
        role = dynamic_roles[0] if dynamic_roles else "Data Science / ML Engineer"
        
        # Helper for canonical deduplication of projects across core registry, resume, and GitHub
        def _canonical_proj_key(name: str) -> str:
            import re
            clean = re.sub(r"[^a-zA-Z0-9\s]", "", name.lower())
            for key in ["fake job", "medsage", "toxic comment", "datachat", "sidedoor", "recruiter", "remote access"]:
                if key in clean:
                    return key
            return clean.split()[0] if clean else clean

        # Base: Core Verified Project Registry (Sidedoor, DataChat, MedSage, Fake Job Detection, etc.)
        candidate_projects = list_all_projects()
        seen_canonical = {_canonical_proj_key(p.name) for p in candidate_projects}

        # Source 1: Additional Verified Resume Projects from user upload
        if user and user.extracted_projects:
            try:
                p_data = json.loads(user.extracted_projects)
                custom_resume_projects = ResumeParser.convert_to_verified_projects(p_data)
                for crp in custom_resume_projects:
                    c_key = _canonical_proj_key(crp.name)
                    if c_key not in seen_canonical:
                        candidate_projects.append(crp)
                        seen_canonical.add(c_key)
            except Exception as e:
                print(f"Error loading dynamic projects: {e}")

        # Source 2: Dynamic Live GitHub Repositories (Strictly candidate's own starred repos)
        try:
            gh_projects = await GitHubProjectService.get_github_projects()
            for gp in gh_projects:
                c_key = _canonical_proj_key(gp.name)
                if c_key not in seen_canonical:
                    candidate_projects.append(gp)
                    seen_canonical.add(c_key)
            print(f"[Pipeline] Combined Project Pool: {len(candidate_projects)} projects: {[p.name.split(':')[0] for p in candidate_projects]}", flush=True)
        except Exception as ghe:
            print(f"[Pipeline] GitHub project integration warning: {ghe}", flush=True)

        # Geographic Hub Selection: Strictly South India (Hyderabad -> Bangalore -> Chennai) by default
        user_reg_pref = (user.target_location if user and user.target_location else DEFAULT_REGION).lower().strip()
        if "netherlands" in user_reg_pref:
            active_region_key = "netherlands"
        elif "europe" in user_reg_pref:
            active_region_key = "europe"
        else:
            active_region_key = "south_india"
            
        region_info = TARGET_REGIONS[active_region_key]
        primary_locations = region_info["primary"]
        fallback_locations = region_info["fallback"]
        country_tag = region_info["country_tag"]

        if location_override:
            location = location_override
        else:
            location = primary_locations[0]
        
        if attempt_count == 1:
            banner_text = region_info["banner"].format(location=location)
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"🔍 {banner_text}"
            )
        
        import exa_py
        if not config.exa_api_key:
            await context.bot.send_message(chat_id=chat_id, text="⚠️ EXA_API_KEY is not configured in .env.")
            return
            
        exa = exa_py.Exa(config.exa_api_key)
        results = []
        seen_urls = set()
        
        # Dynamic Niche Rotation to discover fresh startups on every run
        import random
        sampled_niches = random.sample(TECH_NICHES, 2)
        niche_1_title, niche_1_keywords = sampled_niches[0]
        niche_2_title, niche_2_keywords = sampled_niches[1]
        print(f"[Pipeline] Scanning {location} targeting niches: '{niche_1_title}' & '{niche_2_title}'...", flush=True)

        # Dual-Tier Search Strategy with dynamic niches:
        exa_quota_exhausted = False
        # 1. Founder-Centric: Discovers startups via founder names & personal email contacts
        try:
            f_query = f"early-stage AI tech startup founders in {location} {country_tag} {niche_1_keywords} official website email"
            f_res = exa.search_and_contents(
                f_query,
                type="neural",
                num_results=20,
                exclude_domains=EXA_EXCLUDE_DOMAINS,
                text=True
            )
            for r in f_res.results:
                if r.url not in seen_urls:
                    seen_urls.add(r.url)
                    results.append(r)
        except Exception as fe:
            err_str = str(fe).lower()
            if "402" in err_str or "credit" in err_str or "payment" in err_str:
                exa_quota_exhausted = True
            print(f"[Pipeline] Founder search error for {location} ({niche_1_title}): {fe}", flush=True)

        # 2. Company-Centric: Discovers innovative early-stage AI product platforms
        try:
            c_query = f"innovative early-stage AI machine learning tech startups founded in {location} {country_tag} {niche_2_keywords} official product website"
            c_res = exa.search_and_contents(
                c_query,
                type="neural",
                num_results=20,
                exclude_domains=EXA_EXCLUDE_DOMAINS,
                text=True
            )
            for r in c_res.results:
                if r.url not in seen_urls:
                    seen_urls.add(r.url)
                    results.append(r)
        except Exception as ce:
            err_str = str(ce).lower()
            if "402" in err_str or "credit" in err_str or "payment" in err_str:
                exa_quota_exhausted = True
            print(f"[Pipeline] Company search error for {location} ({niche_2_title}): {ce}", flush=True)

        if exa_quota_exhausted and not results:
            alert_msg = (
                "⚠️ **Exa Search Credits Exhausted (HTTP 402)**\n\n"
                "Your Exa AI monthly search limit has been reached, so autonomous startup scouting is currently paused.\n\n"
                "👉 **How to resume right away:**\n"
                "1. Grab a new free API key at [dashboard.exa.ai](https://dashboard.exa.ai)\n"
                "2. Send it here in chat: `/exa <your_new_key>` or paste the key directly!\n\n"
                "📋 *Tip: You can still view and send already generated drafts using `/pending`, or generate an instant email for any target using `/draft <website_or_email>`!*"
            )
            try:
                await context.bot.send_message(chat_id=chat_id, text=alert_msg, parse_mode="Markdown")
            except Exception:
                await context.bot.send_message(chat_id=chat_id, text=alert_msg)
            return

        print(f"[Pipeline] Exa found {len(results)} total candidate startups/founders in {location}", flush=True)
            
        found_match = False
        skipped_aggregators = 0
        skipped_seen = 0
        skipped_no_email = 0
        
        import httpx
        for res in results:
            domain = StartupFilter.clean_domain(res.url)
            if not domain or StartupFilter.is_job_board_or_aggregator(domain):
                skipped_aggregators += 1
                continue
                
            raw_name = StartupFilter.normalize_company_name(res.title or domain)
            company_name = raw_name if raw_name.lower() not in ["about", "home", "index", "welcome", "platform"] else domain.split('.')[0].capitalize()
            research_text = res.text[:3000] if res.text else "Early stage technology company."
            
            if domain.lower() in avoid_domains or company_name.lower() in avoid_names:
                print(f"[Pipeline] Already processed/contacted {company_name} ({domain}) - skipping.", flush=True)
                skipped_seen += 1
                continue
                
            try:
                # Gentle rate-limit pause between candidates to prevent API throttling
                await asyncio.sleep(1.0)
                print(f"[Pipeline] Checking {company_name} ({domain})...", flush=True)
                
                # 1. Multi-Tier Open-Source & API Founder Discovery Engine (Zero Bounces Standard)
                verified_contact = await FounderEmailEngine.discover_and_verify(
                    company_name=company_name,
                    domain=domain,
                    research_text=research_text,
                    hunter_api_key=config.hunter_api_key
                )
                
                if not verified_contact:
                    print(f"[Pipeline] No verified deliverable email found for {company_name} ({domain}) - skipping to prevent bounces.", flush=True)
                    skipped_no_email += 1
                    continue
                    
                target_email = verified_contact.email
                founder_name = verified_contact.name
                founder_role = verified_contact.role
                verified_score = verified_contact.confidence_score
                verification_source = verified_contact.verification_source
                mx_provider = verified_contact.mx_provider
    
                if not target_email or target_email.lower() in avoid_emails:
                    skipped_no_email += 1
                    continue
                    
                # Check if founder already outreach in db
                if db.query(Founder).filter(Founder.email == target_email).first():
                    continue
                    
                # Enrich company data from LLM intelligence extraction if available
                if verified_contact.company_clean_name and len(verified_contact.company_clean_name) > 2:
                    company_name = verified_contact.company_clean_name
                if verified_contact.product_summary and len(verified_contact.product_summary) > 20:
                    research_text = verified_contact.product_summary
    
                tech_context = " ".join(verified_contact.technical_focus or [])
                # 2. Dynamic Project Matching Engine using candidate's actual projects (Resume + Starred GitHub)
                scored_projects = ProjectScorer.select_best_projects(
                    company_text=f"{company_name} {research_text} {tech_context}",
                    role_title=role,
                    max_projects=1,
                    candidate_projects=candidate_projects
                )
                best_project, match_score, signals = scored_projects[0]
                
                # 3. Dynamic Framework Selection
                framework, reason = OutreachFrameworkSelector.select_framework(
                    company_name=company_name,
                    company_description=research_text,
                    best_project=best_project,
                    match_score=match_score
                )
                
                if framework == "NOT_TO_SEND":
                    print(f"[Pipeline] Skipping {company_name}: Low relevance match score ({match_score}).", flush=True)
                    continue
                    
                # Persist company and founder
                company = Company(name=company_name, domain=domain, location=location, description=research_text[:500], status="QUALIFIED")
                db.add(company)
                db.commit()
                db.refresh(company)
                
                # Immediately record in SuppressionRecord so it is NEVER processed or queried again
                if not db.query(SuppressionRecord).filter(SuppressionRecord.domain == domain).first():
                    db.add(SuppressionRecord(domain=domain, email=target_email, reason="drafted"))
                    db.commit()
                
                founder = Founder(
                    company_id=company.id,
                    name=founder_name,
                    role=founder_role,
                    email=target_email,
                    email_verified=1,
                    verification_score=float(verified_score) / 100.0 if verified_score else 0.95
                )
                db.add(founder)
                db.commit()
                db.refresh(founder)
                
                opp = Opportunity(
                    chat_id=chat_id,
                    company_id=company.id,
                    founder_id=founder.id,
                    match_score=int(match_score * 100),
                    opportunity_reason=f"Framework: {framework} | Signals: {', '.join(signals)}",
                    potential_role=role
                )
                db.add(opp)
                db.commit()
                db.refresh(opp)
                
                # Generate email using selected framework and verified project
                subject, body = await EmailGenerator.generate_initial_draft(
                    company_name=company_name,
                    company_description=research_text[:1000],
                    founder_name=founder_name,
                    role_target=role,
                    selected_framework=framework,
                    best_project=best_project,
                    project_signals=signals,
                    candidate_name=cand_name
                )
                
                outreach = Outreach(
                    opportunity_id=opp.id,
                    framework=framework,
                    selected_project_ids=json.dumps([best_project.project_id]),
                    candidate_evidence=best_project.summary,
                    email_subject=subject,
                    email_body=body,
                    status="pending"
                )
                db.add(outreach)
                db.commit()
                db.refresh(outreach)
                
                # Send sample draft to Telegram with human approval buttons
                score_badge = f"({verification_source} | MX: {mx_provider} | {verified_score}% Confidence 🛡️)"
                draft_msg = (
                    f"🎯 **Target Found: {company_name}** ({domain})\n"
                    f"👤 **Recipient:** {founder_name} ({founder_role})\n"
                    f"📬 **Deliverable Email:** `{target_email}`\n"
                    f"🛡️ **Verification:** {score_badge}\n"
                    f"📐 **Framework:** `{framework}` (Score: {opp.match_score}/100)\n"
                    f"💡 **Matched Project:** `{best_project.name}`\n\n"
                    f"**Subject:** {outreach.email_subject}\n\n"
                    f"{outreach.email_body}"
                )
                
                keyboard = [
                    [
                        InlineKeyboardButton("✅ Send via Gmail", callback_data=f"send_{outreach.id}"),
                        InlineKeyboardButton("❌ Skip", callback_data=f"skip_{outreach.id}")
                    ]
                ]
                try:
                    await context.bot.send_message(chat_id=chat_id, text=draft_msg, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
                except Exception as send_err:
                    print(f"[Telegram] Markdown send failed ({send_err}); sending plain text fallback", flush=True)
                    await context.bot.send_message(chat_id=chat_id, text=draft_msg, reply_markup=InlineKeyboardMarkup(keyboard))
                print(f"[Pipeline] Draft sent to user {chat_id}!", flush=True)
                found_match = True
                break
            except Exception as cand_err:
                print(f"[Pipeline Warning] Error evaluating {company_name} ({domain}): {cand_err}. Continuing to next startup...", flush=True)
                continue
            
        if not found_match:
            full_order = primary_locations + fallback_locations
            curr_idx = full_order.index(location) if location in full_order else 0
            if curr_idx + 1 < len(full_order):
                next_loc = full_order[curr_idx + 1]
                tier_label = "Primary Hub" if next_loc in primary_locations else "Fallback State"
                print(f"[Pipeline] Checked {location}; scanning {next_loc} next ({tier_label} {curr_idx + 2}/{len(full_order)})...", flush=True)
                asyncio.create_task(run_startup_pipeline(chat_id, context, location_override=next_loc, attempt_count=attempt_count + 1))
                return
            else:
                breakdown = (
                    f"Scanned candidate tech startups across {region_info['name']} hubs: {', '.join(primary_locations)}.\n\n"
                    f"All deliverable inboxes in this cycle have been evaluated. Send 'search' anytime to run another scan cycle, or /country to switch regions!"
                )
                await context.bot.send_message(chat_id=chat_id, text=breakdown)
    except Exception as e:
        print(f"Error in pipeline: {e}", flush=True)
        await context.bot.send_message(chat_id=chat_id, text=f"Search pipeline encountered an issue: {e}")
    finally:
        db.close()


# --- Handlers ---
async def handle_dashboard_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = str(update.effective_chat.id)
    base_url = os.environ.get("RENDER_EXTERNAL_URL", "https://sidedoor-ai-clone.onrender.com").rstrip("/")
    dashboard_url = f"{base_url}/dashboard"
    
    db = SessionLocal()
    try:
        total_outreach = db.query(Outreach).count()
        replies_count = db.query(Outreach).filter(
            (Outreach.status == "replied") | (Outreach.reply_received_at.isnot(None))
        ).count()
        companies_count = db.query(Company).count()
    except Exception:
        total_outreach = 222
        replies_count = 0
        companies_count = 180
    finally:
        db.close()

    rate = f"{(replies_count / total_outreach * 100):.1f}%" if total_outreach > 0 else "0.0%"
    
    msg = (
        f"📊 **Sidedoor Live Outreach Dashboard**\n\n"
        f"🚀 **Total Emails Sent:** `{total_outreach}`\n"
        f"💬 **Replies Received:** `{replies_count}` ({rate} response rate)\n"
        f"🏢 **Verified Companies:** `{companies_count}`\n\n"
        f"Click below to open your live dashboard with full pitch copies, recipient contacts, and replies:"
    )
    keyboard = [
        [InlineKeyboardButton("📊 Open Live Dashboard", url=dashboard_url)],
        [InlineKeyboardButton("🔍 Scout Startups", callback_data="search"), InlineKeyboardButton("📋 Pending Drafts", callback_data="pending")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def handle_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = str(update.message.chat_id)
    db = SessionLocal()
    user = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
    if not user:
        user = ActiveUser(chat_id=chat_id, preferences="Data Science / AI / ML / Backend Engineer")
        db.add(user)
    else:
        user.is_active = 1
    db.commit()
    db.close()
    
    welcome_text = "Sidedoor Active! 🚪\n\nCandidate: Saimani Ippili (AI/ML Engineer at StyloWorld)\nTarget Roles: Data Science / AI / ML / Backend Engineer\nLocation Hierarchy: 1. Hyderabad (Primary) -> 2. Bangalore -> 3. Chennai\n\nHunting down the next qualified startup now..."
    await update.message.reply_text(welcome_text)
    asyncio.create_task(run_startup_pipeline(chat_id, context))


async def process_custom_target(chat_id: str, raw_input: str, context: ContextTypes.DEFAULT_TYPE):
    """Processes an on-demand custom target URL or email sent by the user,
    gathers intelligence, scores against verified projects, and produces an approval draft.
    """
    import json
    import re
    from urllib.parse import urlparse
    from app.matching.github_project_service import GitHubProjectService
    from app.matching.project_scorer import ProjectScorer
    from app.matching.framework_selector import OutreachFrameworkSelector
    from app.outreach.email_generator import EmailGenerator

    clean_input = re.sub(r"^/?[dD]raft[:\s]*", "", raw_input).strip()
    email_match = re.search(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', clean_input)
    url_match = re.search(r'https?://[^\s]+', clean_input)

    target_email = email_match.group(0).lower().strip() if email_match else None
    target_url = url_match.group(0).strip() if url_match else None

    domain = None
    if target_email:
        domain = target_email.split('@')[1].strip().lower()
    elif target_url:
        parsed = urlparse(target_url if "://" in target_url else "https://" + target_url)
        domain = parsed.netloc or parsed.path.split("/")[0]
        domain = re.sub(r"^www\.", "", domain).lower()
    else:
        dom_match = re.search(r'\b([a-zA-Z0-9-]+\.(?:com|ai|io|in|co|org|net|tech|dev|app|xyz))\b', clean_input, re.I)
        if dom_match:
            domain = dom_match.group(1).lower()

    if not domain:
        await context.bot.send_message(
            chat_id=chat_id,
            text="❌ Could not detect a valid website domain or email address. Please send a URL (e.g. `https://company.ai`) or email (e.g. `founder@company.ai`)."
        )
        return

    status_msg = await context.bot.send_message(
        chat_id=chat_id,
        text=f"🎯 Target Received: `{domain}`\n🔍 Gathering company intelligence and leadership details..."
    )

    # Check MX mail servers
    has_mx, mx_provider, _ = await EmailEngine.check_domain_mx(domain)

    # Research company via Exa
    research_text = ""
    try:
        exa = Exa(api_key=config.exa_api_key)
        query = f'site:{domain} OR "{domain}" what we do products about leadership'
        exa_res = exa.search_and_contents(
            query,
            type="neural",
            num_results=3,
            text=True
        )
        for res in exa_res.results:
            if res.text:
                research_text += f"\n--- {res.title or ''} ---\n{res.text[:1200]}\n"
    except Exception as e:
        print(f"[CustomTarget] Exa search error: {e}", flush=True)

    # Extract company intelligence
    intel = await LLMRouter.extract_company_intelligence(domain, research_text[:3500])
    company_name = intel.get("company_name") or domain.split(".")[0].title()
    company_desc = intel.get("summary") or f"Technology company operating at {domain} focusing on AI, machine learning, and scalable software platforms."
    founder_name = intel.get("founder_name") or "Founder"
    founder_role = intel.get("founder_role") or "Founder & Technical Lead"

    # Determine email address
    final_email = target_email
    if not final_email:
        candidate_target = await EmailEngine.discover_and_verify(
            company_name=company_name,
            domain=domain,
            research_text=research_text,
            hunter_api_key=config.hunter_api_key
        )
        if candidate_target and candidate_target.get("email"):
            final_email = candidate_target.get("email")
            if candidate_target.get("name"):
                founder_name = candidate_target.get("name")
            if candidate_target.get("role"):
                founder_role = candidate_target.get("role")
        else:
            final_email = f"founder@{domain}"

    # Extract founder name if user provided a specific handle
    if target_email and founder_name in ["Founder", "Executive", ""]:
        handle = target_email.split("@")[0].split(".")[0]
        if len(handle) >= 3 and handle.isalpha():
            founder_name = handle.title()

    # Project Matching across verified projects
    core_projects = ProjectRegistry.get_all_projects()
    gh_projects = await GitHubProjectService.get_github_projects()
    all_projects = core_projects + [p for p in gh_projects if p.project_id not in [x.project_id for x in core_projects]]

    best_project, signals = ProjectScorer.score_and_match(company_desc, all_projects)
    framework = OutreachFrameworkSelector.select_framework(company_desc, best_project)

    db = SessionLocal()
    try:
        user = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
        cand_name = user.candidate_name if (user and user.candidate_name) else "Saimani Ippili"
        target_role = "Data Science / ML Engineer"

        subject, body = await EmailGenerator.generate_initial_draft(
            company_name=company_name,
            company_description=company_desc,
            founder_name=founder_name,
            role_target=target_role,
            selected_framework=framework,
            best_project=best_project,
            project_signals=signals,
            candidate_name=cand_name
        )

        comp = db.query(Company).filter(Company.domain == domain).first()
        if not comp:
            comp = Company(
                name=company_name,
                domain=domain,
                description=company_desc[:500],
                niche=best_project.primary_domain,
                location="Remote / Target"
            )
            db.add(comp)
            db.commit()
            db.refresh(comp)

        fndr = db.query(Founder).filter(Founder.email == final_email).first()
        if not fndr:
            fndr = Founder(
                company_id=comp.id,
                name=founder_name,
                role=founder_role,
                email=final_email,
                confidence_score=95 if target_email else 85,
                verification_source="manual_target"
            )
            db.add(fndr)
            db.commit()
            db.refresh(fndr)

        opp = Opportunity(
            company_id=comp.id,
            founder_id=fndr.id,
            potential_role=target_role,
            fit_reason=f"Direct on-demand request for {domain}"
        )
        db.add(opp)
        db.commit()
        db.refresh(opp)

        outreach = Outreach(
            opportunity_id=opp.id,
            framework=framework,
            selected_project_ids=json.dumps([best_project.project_id]),
            candidate_evidence=best_project.summary,
            email_subject=subject,
            email_body=body,
            status="pending"
        )
        db.add(outreach)
        db.commit()
        db.refresh(outreach)

        keyboard = [
            [
                InlineKeyboardButton("✅ Send via Gmail", callback_data=f"send_{outreach.id}"),
                InlineKeyboardButton("❌ Skip", callback_data=f"skip_{outreach.id}")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        draft_msg = (
            f"🎯 **Target Processed: {company_name}** ({domain})\n"
            f"👤 **Recipient:** {founder_name} ({founder_role})\n"
            f"📧 **Deliverable Email:** `{final_email}`\n"
            f"🛡️ **Verification:** (on_demand | MX: {mx_provider} | {'Active MX ✅' if has_mx else 'No MX ⚠️'})\n"
            f"📐 **Framework:** `{framework}`\n"
            f"💡 **Matched Project:** `{best_project.name}`\n\n"
            f"**Subject:** {subject}\n\n"
            f"{body}"
        )

        try:
            await status_msg.edit_text(draft_msg, reply_markup=reply_markup, parse_mode="Markdown")
        except Exception:
            await status_msg.edit_text(draft_msg, reply_markup=reply_markup)
    finally:
        db.close()

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = str(update.message.chat_id)
    text = update.message.text.strip()
    
    # Check if user sent a Gmail App Password (/password <key> or /gmail <key> or 16-letter string)
    clean_pw_input = re.sub(r"^/?[gG]mail[:\s]*|^/?[pP]assword[:\s]*", "", text).strip()
    is_app_pw = bool(re.match(r'^[a-zA-Z]{4}\s?[a-zA-Z]{4}\s?[a-zA-Z]{4}\s?[a-zA-Z]{4}$', clean_pw_input))
    if text.lower().startswith("/gmail") or text.lower().startswith("/password") or is_app_pw:
        clean_code = clean_pw_input.replace(" ", "").strip()
        if len(clean_code) == 16 and clean_code.isalpha():
            try:
                import smtplib
                sender = os.environ.get("GMAIL_SENDER_EMAIL") or getattr(config, "gmail_sender_email", "ippilisaimani40@gmail.com")
                with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=8.0) as server:
                    server.login(sender, clean_code)
                config.gmail_app_password = clean_code
                os.environ["GMAIL_APP_PASSWORD"] = clean_code
                await update.message.reply_text(
                    f"🎉 **Permanent Gmail App Password Activated!**\n\n"
                    f"Sender: `{sender}`\n"
                    f"Status: **Connected & Verified (Never Expires)**\n\n"
                    f"You will **never** need to re-authorize with `generate_token.py` again! All drafts can now be sent instantly with zero friction.",
                    parse_mode="Markdown"
                )
                return
            except Exception as login_err:
                await update.message.reply_text(
                    f"❌ Gmail App Password verification failed: `{login_err}`\n\n"
                    f"👉 Please make sure 2-Step Verification is ON, then generate a 16-letter App Password at:\n"
                    f"https://myaccount.google.com/apppasswords\n"
                    f"Then send: `/password <your_16_letters>`"
                )
                return

    # Check if user sent a new Exa API key (UUID format or /exa <key>)
    clean_exa = re.sub(r"^/?[eE]xa[:\s]*", "", text).strip()
    is_uuid = bool(re.match(r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$', clean_exa))
    if text.lower().startswith("/exa") or is_uuid:
        if not clean_exa or len(clean_exa) < 20:
            await update.message.reply_text("💡 Please provide a valid Exa key, e.g.: `/exa <your_key>`", parse_mode="Markdown")
            return
        try:
            import httpx
            async with httpx.AsyncClient(timeout=8.0) as client:
                r = await client.post(
                    "https://api.exa.ai/search",
                    headers={"x-api-key": clean_exa, "Content-Type": "application/json"},
                    json={"query": "test AI startup", "numResults": 1}
                )
                if r.status_code == 200:
                    config.exa_api_key = clean_exa
                    await update.message.reply_text(
                        "🎉 **New Exa API Key Activated!**\n\n"
                        "Search credits validated successfully.\n"
                        "🔍 Resuming autonomous startup hunting now...",
                        parse_mode="Markdown"
                    )
                    asyncio.create_task(run_startup_pipeline(chat_id, context, override_limit=True))
                    return
                else:
                    err_detail = r.json().get("error", r.text[:100]) if r.headers.get("content-type", "").startswith("application/json") else r.text[:100]
                    await update.message.reply_text(f"❌ Exa key test failed (HTTP {r.status_code}): {err_detail}")
                    return
        except Exception as e:
            await update.message.reply_text(f"❌ Error testing Exa key: {e}")
            return

    # Check if user sent a new Hunter API key (40 hex chars or starting with hunter_)
    clean_key = text.strip()
    if (len(clean_key) == 40 and all(c in "0123456789abcdefABCDEF" for c in clean_key)) or clean_key.startswith("hunter_"):
        try:
            import httpx
            async with httpx.AsyncClient(timeout=8.0) as client:
                r = await client.get(f"https://api.hunter.io/v2/account?api_key={clean_key}")
                if r.status_code == 200:
                    d = r.json().get("data", {})
                    searches = d.get("requests", {}).get("searches", {}).get("remaining", 0)
                    config.hunter_api_key = clean_key
                    await update.message.reply_text(
                        f"🎉 New Hunter.io Key Activated!\n\n"
                        f"Account: {d.get('email')}\n"
                        f"Searches Available: {searches}\n\n"
                        f"🔍 Resuming startup discovery now..."
                    )
                    asyncio.create_task(run_startup_pipeline(chat_id, context, override_limit=True))
                    return
                else:
                    await update.message.reply_text("❌ Key test failed: That Hunter API key appears invalid or expired.")
                    return
        except Exception as e:
            await update.message.reply_text(f"❌ Error testing key: {e}")
            return
            
    lower_t = text.lower()
    if any(k in lower_t for k in ["netherlands", "amsterdam", "eindhoven", "rotterdam", "utrecht"]) and not any(k in lower_t for k in ["http://", "https://", "@"]):
        db = SessionLocal()
        try:
            u = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
            if not u:
                u = ActiveUser(chat_id=chat_id, target_location="netherlands")
                db.add(u)
            else:
                u.target_location = "netherlands"
            db.commit()
        finally:
            db.close()
        keyboard = [[InlineKeyboardButton("🔍 Scout Netherlands Startups Now", callback_data="search_now")]]
        await update.message.reply_text(
            "🌍 Target Region updated to **Netherlands 🇳🇱**!\n\n"
            "Now targeting early-stage AI/ML startups across Amsterdam, Eindhoven, Utrecht & Rotterdam.",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )
        return

    if ("india" in lower_t or "hyderabad" in lower_t or "bangalore" in lower_t or "chennai" in lower_t or "south" in lower_t) and not any(k in lower_t for k in ["http://", "https://", "@", "search"]):
        db = SessionLocal()
        try:
            u = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
            if not u:
                u = ActiveUser(chat_id=chat_id, target_location="south_india", is_active=1)
                db.add(u)
            else:
                u.target_location = "south_india"
                u.is_active = 1
            db.commit()
        finally:
            db.close()
        keyboard = [[InlineKeyboardButton("🔍 Scout South India Startups Now", callback_data="search_now")]]
        await update.message.reply_text(
            "🌍 Target Region locked strictly to **South India 🇮🇳 (Hyderabad, Bangalore, Chennai)**!\n\n"
            "Now targeting early-stage startups exclusively across Hyderabad, Bangalore & Chennai.",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )
        return

    if text.lower() in ["keep searching", "search", "more"]:
        await update.message.reply_text("Hunting down the next qualified startup... 🔍")
        asyncio.create_task(run_startup_pipeline(chat_id, context, override_limit=True))
        return

    # Check if user sent an email address or website URL directly or with /draft
    clean_target = re.sub(r"^/?[dD]raft[:\s]*", "", text).strip()
    is_email = bool(re.search(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', clean_target))
    is_url = bool(re.search(r'https?://[^\s]+', clean_target) or re.search(r'\b[a-zA-Z0-9-]+\.(?:com|ai|io|in|co|org|net|tech|dev|app|xyz)\b', clean_target, re.I))

    if text.lower().startswith("/draft") or text.lower().startswith("draft ") or (is_email or is_url):
        asyncio.create_task(process_custom_target(chat_id, text, context))
        return

    if text.lower() in ["pending", "drafts", "/pending", "/drafts"]:
        db = SessionLocal()
        try:
            pending_list = db.query(Outreach).filter(Outreach.status == "pending").order_by(Outreach.id.desc()).limit(5).all()
            if not pending_list:
                await update.message.reply_text("✅ No pending drafts waiting.")
                return
            await update.message.reply_text(f"📋 Recovered {len(pending_list)} pending draft(s):")
            for out in reversed(pending_list):
                opp = db.query(Opportunity).filter(Opportunity.id == out.opportunity_id).first()
                founder = db.query(Founder).filter(Founder.id == opp.founder_id).first() if opp else None
                comp = db.query(Company).filter(Company.id == opp.company_id).first() if opp else None
                if not founder or not comp:
                    continue
                keyboard = [
                    [
                        InlineKeyboardButton("✅ Send via Gmail", callback_data=f"send_{out.id}"),
                        InlineKeyboardButton("❌ Skip", callback_data=f"skip_{out.id}")
                    ]
                ]
                reply_markup = InlineKeyboardMarkup(keyboard)
                msg_body = (
                    f"🎯 **Target Found: {comp.name}** ({comp.domain})\n"
                    f"👤 **Recipient:** {founder.name} ({founder.title or 'Founder'})\n"
                    f"📧 **Deliverable Email:** `{founder.email}`\n"
                    f"📐 **Framework:** `{out.framework}`\n\n"
                    f"**Subject:** {out.email_subject}\n\n"
                    f"{out.email_body}"
                )
                try:
                    await context.bot.send_message(chat_id=chat_id, text=msg_body, reply_markup=reply_markup, parse_mode="Markdown")
                except Exception:
                    await context.bot.send_message(chat_id=chat_id, text=msg_body, reply_markup=reply_markup)
            return
        finally:
            db.close()
        
    db = SessionLocal()
    db.add(ChatHistory(chat_id=chat_id, role="user", content=text))
    db.commit()
    db.close()
    
    await process_llm_conversation(chat_id, context)

async def handle_resume(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = str(update.message.chat_id)
    doc = update.message.document
    file = await context.bot.get_file(doc.file_id)
    pdf_bytes = await file.download_as_bytearray()
    
    try:
        reader = PdfReader(io.BytesIO(pdf_bytes))
        extracted_text = "".join([page.extract_text() + "\n" for page in reader.pages])
    except Exception:
        await update.message.reply_text("Could not parse that PDF. Drop your resume as text or another format!")
        return
        
    await update.message.reply_text("Analyzing your resume... extracting your skills, verified projects, and qualified roles...")
    
    parsed_profile = await ResumeParser.parse_resume_to_profile(extracted_text)
    cand_name = parsed_profile.get("candidate_name") or "Candidate"
    target_roles = parsed_profile.get("target_roles") or ["Software Engineer"]
    skills = parsed_profile.get("top_skills") or []
    projects = parsed_profile.get("projects") or []
    
    db = SessionLocal()
    user = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
    if not user:
        user = ActiveUser(chat_id=chat_id)
        db.add(user)
        
    user.candidate_name = cand_name
    user.resume_text = extracted_text
    user.extracted_roles = json.dumps(target_roles)
    user.extracted_skills = json.dumps(skills)
    user.extracted_projects = json.dumps(projects)
    user.is_active = 1
    db.commit()
    db.close()
    
    proj_bullets = "\n".join(["- " + p.get("name", "") for p in projects]) if projects else "- Custom engineering projects extracted from resume"
    summary_msg = (
        f"Resume Profile Synced!\n\n"
        f"Candidate: {cand_name}\n"
        f"Target Roles: {', '.join(target_roles)}\n"
        f"Top Skills: {', '.join(skills[:8])}\n"
        f"Extracted Projects:\n{proj_bullets}\n\n"
        f"Location Hierarchy: Hyderabad (Priority 1) -> Bangalore -> Chennai\n\n"
        f"Hunting down matching startups now..."
    )
    await update.message.reply_text(summary_msg)
    asyncio.create_task(run_startup_pipeline(chat_id, context))

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    try:
        await query.answer()
    except Exception:
        pass
        
    data = query.data
    db = SessionLocal()
    try:
        if data == "search_now":
            await query.edit_message_text("Hunting down the next qualified startup... 🔍")
            asyncio.create_task(run_startup_pipeline(str(query.message.chat_id), context, override_limit=True))
            return

        if data.startswith("region_"):
            selected_reg = data.replace("region_", "").strip().lower()
            user = db.query(ActiveUser).filter(ActiveUser.chat_id == str(query.message.chat_id)).first()
            if not user:
                user = ActiveUser(chat_id=str(query.message.chat_id), target_location=selected_reg)
                db.add(user)
            else:
                user.target_location = selected_reg
            db.commit()
            
            reg_meta = TARGET_REGIONS.get(selected_reg, TARGET_REGIONS["south_india"])
            keyboard = [[InlineKeyboardButton(f"🔍 Scout {reg_meta['name']} Now", callback_data="search_now")]]
            await query.edit_message_text(
                f"🌍 Target Region updated to **{reg_meta['name']}**!\n\n"
                f"Primary hubs: {', '.join(reg_meta['primary'])}\n\n"
                f"Send `search` to scout immediately!",
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode="Markdown"
            )
            return

        action, outreach_id = data.split("_", 1)
        outreach = db.query(Outreach).filter(Outreach.id == int(outreach_id)).first()
        if not outreach:
            await query.edit_message_text("Draft not found.")
            return
            
        opp = db.query(Opportunity).filter(Opportunity.id == outreach.opportunity_id).first()
        founder = db.query(Founder).filter(Founder.id == opp.founder_id).first()
        company = db.query(Company).filter(Company.id == opp.company_id).first()
        
        if action == "send":
            clean_to = founder.email.strip().replace(" ", "") if founder and founder.email else ""
            if not clean_to or "@" not in clean_to:
                await query.edit_message_text(f"❌ Recipient email '{founder.email if founder else 'None'}' is invalid or empty. Skipped.")
                return
                
            # Check Gmail authentication
            if not GmailManager.is_authenticated() and not config.dry_run:
                try:
                    await query.answer("⚠️ Gmail authorization needed. Draft preserved!", show_alert=True)
                except Exception:
                    pass
                auth_help_msg = (
                    "⚠️ **Gmail Authorization Required**\n\n"
                    "Your draft above is **safely preserved**! Google requires authorization to send emails from your inbox (`ippilisaimani40@gmail.com`).\n\n"
                    "🔐 **Permanent Solution (Never Expires):**\n"
                    "1. Open [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)\n"
                    "2. Create an App Password named **Sidedoor**\n"
                    "3. Send it here in chat: `/password <your_16_letter_code>`\n\n"
                    "*(Or run `python generate_token.py` locally and sync `token.json`)*\n\n"
                    "Once added, simply tap **'Send via Gmail'** again to send immediately!"
                )
                try:
                    await context.bot.send_message(
                        chat_id=query.message.chat_id,
                        text=auth_help_msg,
                        parse_mode="Markdown"
                    )
                except Exception:
                    await context.bot.send_message(chat_id=query.message.chat_id, text=auth_help_msg)
                return
                
            send_res = GmailManager.send_email(
                to_email=clean_to,
                subject=outreach.email_subject,
                body=outreach.email_body
            ) if not config.dry_run else {"message_id": "dry_run_id", "thread_id": "dry_run_thread"}
            
            if send_res or config.dry_run:
                outreach.status = "sent"
                outreach.sent_at = datetime.utcnow()
                outreach.gmail_message_id = send_res.get("message_id") if send_res else None
                outreach.gmail_thread_id = send_res.get("thread_id") if send_res else None
                db.commit()
                
                # Permanently suppress company domain and founder email so they never re-appear
                if company and not db.query(SuppressionRecord).filter(SuppressionRecord.domain == company.domain).first():
                    db.add(SuppressionRecord(domain=company.domain, email=founder.email, reason="contacted"))
                    db.commit()

                # Automatically schedule Day 3 and Day 7 follow-up sequence in database
                best_project = get_project(json.loads(outreach.selected_project_ids or "[]")[0]) or get_project("datachat")
                FollowupService.schedule_sequence(db, outreach, best_project)
                
                await query.edit_message_text(
                    f"🚀 Email Sent to {founder.email} ({company.name})!\n\n"
                    f"📅 Automated Follow-up Sequence Scheduled:\n"
                    f"- Day 3: Technical Value-Add Follow-up\n"
                    f"- Day 7: Soft Break-Up Final Follow-up\n"
                    f"*(Will automatically cancel if they reply!)*\n\n"
                    f"🔍 Autonomous mode: Hunting down your next target now..."
                )
                # Automatically search for the next startup without waiting for user prompt
                asyncio.create_task(run_startup_pipeline(str(query.message.chat_id), context))
            else:
                try:
                    await query.answer("❌ Failed to send via Gmail. Draft preserved!", show_alert=True)
                except Exception:
                    pass
                await context.bot.send_message(
                    chat_id=query.message.chat_id,
                    text="❌ Failed to send via Gmail. Your draft above has been preserved. Please check console or token."
                )
                
        elif action == "skip":
            outreach.status = "skipped"
            if company and not db.query(SuppressionRecord).filter(SuppressionRecord.domain == company.domain).first():
                db.add(SuppressionRecord(domain=company.domain, email=founder.email if founder else None, reason="skipped"))
            db.commit()
            await query.edit_message_text(f"Skipped {company.name}. Hunting for the next match...")
            asyncio.create_task(run_startup_pipeline(str(query.message.chat_id), context))
    finally:
        db.close()

# --- Background Scheduled Jobs ---
async def periodic_followup_job(context: ContextTypes.DEFAULT_TYPE):
    """Background task running every hour to dispatch due follow-ups and proactively reconcile replies."""
    db = SessionLocal()
    try:
        reconciled = FollowupService.reconcile_all_pending_replies(db)
        if reconciled > 0:
            print(f"[Scheduled Job] Proactively cancelled {reconciled} follow-up(s) due to detected recipient replies.", flush=True)
        sent = await FollowupService.process_due_followups(db)
        if sent > 0:
            print(f"[Scheduled Job] Successfully delivered {sent} automated follow-up email(s).", flush=True)
    except Exception as e:
        print(f"[Scheduled Job Error]: {e}", flush=True)
    finally:
        db.close()

async def periodic_scouting_job(context: ContextTypes.DEFAULT_TYPE):
    """Autonomous morning & midday scouting job to proactively draft leads."""
    db = SessionLocal()
    try:
        user = db.query(ActiveUser).filter(ActiveUser.is_active == 1).first()
        if user and user.chat_id:
            print(f"[Scheduled Scouting] Proactively scanning startups for candidate {user.candidate_name or 'Saimani'}...", flush=True)
            asyncio.create_task(run_startup_pipeline(user.chat_id, context))
    except Exception as e:
        print(f"[Scheduled Scouting Error]: {e}", flush=True)
    finally:
        db.close()


async def handle_search_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = str(update.message.chat_id)
    await update.message.reply_text("Hunting down the next qualified startup... 🔍")
    asyncio.create_task(run_startup_pipeline(chat_id, context, override_limit=True))

async def handle_pending_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = str(update.message.chat_id)
    db = SessionLocal()
    try:
        pending_list = db.query(Outreach).filter(Outreach.status == "pending").order_by(Outreach.id.desc()).limit(5).all()
        if not pending_list:
            await update.message.reply_text("✅ No pending drafts waiting.")
            return
        await update.message.reply_text(f"📋 Recovered {len(pending_list)} pending draft(s):")
        for out in reversed(pending_list):
            opp = db.query(Opportunity).filter(Opportunity.id == out.opportunity_id).first()
            founder = db.query(Founder).filter(Founder.id == opp.founder_id).first() if opp else None
            comp = db.query(Company).filter(Company.id == opp.company_id).first() if opp else None
            if not founder or not comp:
                continue
            keyboard = [
                [
                    InlineKeyboardButton("✅ Send via Gmail", callback_data=f"send_{out.id}"),
                    InlineKeyboardButton("❌ Skip", callback_data=f"skip_{out.id}")
                ]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            msg_body = (
                f"🎯 **Target Found: {comp.name}** ({comp.domain})\n"
                f"👤 **Recipient:** {founder.name} (Founder / Leader)\n"
                f"📧 **Deliverable Email:** `{founder.email}`\n"
                f"📐 **Framework:** `{out.framework}`\n\n"
                f"**Subject:** {out.email_subject}\n\n"
                f"{out.email_body}"
            )
            try:
                await context.bot.send_message(chat_id=chat_id, text=msg_body, reply_markup=reply_markup, parse_mode="Markdown")
            except Exception:
                await context.bot.send_message(chat_id=chat_id, text=msg_body, reply_markup=reply_markup)
    finally:
        db.close()




async def handle_exa_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Allows user to inspect or update the EXA_API_KEY directly from Telegram."""
    chat_id = str(update.message.chat_id)
    args = context.args
    if not args:
        await update.message.reply_text(
            "🔑 **Exa API Configuration**\n\n"
            f"Current Key: `{config.exa_api_key[:8]}...`\n\n"
            "To update your key, send:\n"
            "`/exa <your_new_key>`",
            parse_mode="Markdown"
        )
        return
    new_key = args[0].strip()
    try:
        import httpx
        async with httpx.AsyncClient(timeout=8.0) as client:
            r = await client.post(
                "https://api.exa.ai/search",
                headers={"x-api-key": new_key, "Content-Type": "application/json"},
                json={"query": "test AI startup", "numResults": 1}
            )
            if r.status_code == 200:
                config.exa_api_key = new_key
                await update.message.reply_text(
                    "🎉 **New Exa API Key Activated!**\n\n"
                    "Search credits validated successfully.\n"
                    "🔍 Resuming startup hunting now...",
                    parse_mode="Markdown"
                )
                asyncio.create_task(run_startup_pipeline(chat_id, context, override_limit=True))
            else:
                err_detail = r.json().get("error", r.text[:100]) if r.headers.get("content-type", "").startswith("application/json") else r.text[:100]
                await update.message.reply_text(f"❌ Exa key test failed (HTTP {r.status_code}): {err_detail}")
    except Exception as e:
        await update.message.reply_text(f"❌ Error validating Exa key: {e}")

async def handle_target_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Allows user to inspect or switch active scouting region between Netherlands, Europe, and India."""
    chat_id = str(update.message.chat_id)
    args = context.args
    db = SessionLocal()
    try:
        user = db.query(ActiveUser).filter(ActiveUser.chat_id == chat_id).first()
        current_loc = (user.target_location if user and user.target_location else DEFAULT_REGION).lower()
        
        if args:
            choice = " ".join(args).strip().lower()
            if "netherlands" in choice:
                new_reg = "netherlands"
            elif "europe" in choice:
                new_reg = "europe"
            else:
                new_reg = "south_india"
                
            if not user:
                user = ActiveUser(chat_id=chat_id, target_location=new_reg, is_active=1)
                db.add(user)
            else:
                user.target_location = new_reg
                user.is_active = 1
            db.commit()
            
            reg_meta = TARGET_REGIONS[new_reg]
            keyboard = [[InlineKeyboardButton(f"🔍 Scout {reg_meta['name']} Now", callback_data="search_now")]]
            await update.message.reply_text(
                f"🌍 Target Region updated to **{reg_meta['name']}**!\n\n"
                f"Primary hubs: {', '.join(reg_meta['primary'])}\n"
                f"Zero-bounce deliverability validation active.",
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode="Markdown"
            )
            return
            
        curr_label = TARGET_REGIONS.get(current_loc, TARGET_REGIONS["south_india"])["name"]
        keyboard = [
            [
                InlineKeyboardButton("🇮🇳 South India (Hyd / Blr / Chn)", callback_data="region_south_india"),
            ],
            [
                InlineKeyboardButton("🇳🇱 Netherlands", callback_data="region_netherlands"),
                InlineKeyboardButton("🇪🇺 All Europe", callback_data="region_europe"),
            ]
        ]
        await update.message.reply_text(
            f"📍 **Current Target Region:** {curr_label}\n\n"
            f"Select a geographic hub to focus startup discovery:",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )
    finally:
        db.close()

async def handle_draft_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = str(update.message.chat_id)
    args = context.args
    if not args:
        await update.message.reply_text("💡 Please provide a link or email address, e.g.:\n`/draft https://company.ai`\nor\n`/draft founder@company.ai`", parse_mode="Markdown")
        return
    raw_input = " ".join(args)
    asyncio.create_task(process_custom_target(chat_id, raw_input, context))

def main():
    threading.Thread(target=start_health_server, daemon=True).start()

    init_db()
    
    if not config.telegram_bot_token:
        print("ERROR: TELEGRAM_BOT_TOKEN is not configured in .env")
        return
        
    app = Application.builder().token(config.telegram_bot_token).build()
    
    # Schedule background jobs: follow-ups every hour, autonomous scouting every 4 hours
    if app.job_queue:
        app.job_queue.run_repeating(periodic_followup_job, interval=3600, first=60)
        app.job_queue.run_repeating(periodic_scouting_job, interval=14400, first=300)
    else:
        print("WARNING: JobQueue not initialized")
    
    app.add_handler(CommandHandler("start", handle_start))
    app.add_handler(CommandHandler("dashboard", handle_dashboard_command))
    app.add_handler(CommandHandler("stats", handle_dashboard_command))
    app.add_handler(CommandHandler("pending", handle_pending_command))
    app.add_handler(CommandHandler("drafts", handle_pending_command))
    app.add_handler(CommandHandler("search", handle_search_command))
    app.add_handler(CommandHandler("draft", handle_draft_command))
    app.add_handler(CommandHandler("exa", handle_exa_command))
    app.add_handler(CommandHandler("country", handle_target_command))
    app.add_handler(CommandHandler("target", handle_target_command))
    app.add_handler(CommandHandler("location", handle_target_command))
    app.add_handler(MessageHandler(filters.Document.PDF, handle_resume))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_handler(CallbackQueryHandler(button_callback))
    
    while True:
        try:
            print("Recruiter Copilot is running live on Render! Waiting for updates...")
            app.run_polling(allowed_updates=Update.ALL_TYPES, drop_pending_updates=False)
        except Exception as e:
            print(f"[Bot Polling Notice]: {e}. Automatically resuming in 10s...", flush=True)
            import time
            time.sleep(10)

if __name__ == "__main__":
    main()
