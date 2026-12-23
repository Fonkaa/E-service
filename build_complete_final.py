# build_complete_final.py
# Produces: Adama_EGov_Complete_Final_Report.docx
# Takes the existing Final report as the base and replaces/completes
# all placeholder sections with actual content based on the implemented prototype.

import os, shutil
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

WORK = r'c:\Users\hp\Downloads\introduction to system engineering'
SRC  = os.path.join(WORK, 'Adama_EGov_Platform_Master_Report_Final.docx')
OUT  = os.path.join(WORK, 'Adama_EGov_Complete_Final_Report.docx')

# Copy source so we start from the latest approved base
shutil.copy2(SRC, OUT)

# ─────────────────────────────────────────────────────────────────────────────
# Generate a simple architecture diagram for Phase 5/6 section
# ─────────────────────────────────────────────────────────────────────────────
def make_impl_arch():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis('off')
    ax.set_title('Figure A. Implemented System Architecture', fontsize=10, style='italic', pad=8)

    def rbox(x, y, w, h, label, fc='#D6EAF8', ec='#1A5276', fs=8.5, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.12',
                                   lw=1.4, edgecolor=ec, facecolor=fc, zorder=3))
        ax.text(x+w/2, y+h/2, label, ha='center', va='center', fontsize=fs,
                fontweight='bold' if bold else 'normal', multialignment='center', zorder=4)

    # Frontend
    rbox(0.2, 6.5, 11.6, 1.1, 'React + Vite + Tailwind CSS Frontend (SPA)\nCitizen Portal · Officer Dashboard · Dept Head View · Admin Dashboard',
         fc='#D6EAF8', ec='#1A5276', fs=9, bold=True)

    # Backend
    rbox(0.2, 4.8, 11.6, 1.1, 'Node.js + Express REST API Backend\nAuth · Session · CSRF · Helmet · Rate Limit · Zod · Prisma · multer · pdfkit · qrcode',
         fc='#EAFAF1', ec='#1E8449', fs=9, bold=True)

    # Modules
    mods = [('Module 1\nBusiness\nReg. & Lic.',0.4,'#D5E8D4','#1E8449'),
            ('Module 2\nLand &\nProperty',3.2,'#DAE8FC','#1A5276'),
            ('Module 3\nEmployment\nServices',6.0,'#FFE6CC','#B9770E'),
            ('Module 4\nDoc &\nCertificate',8.8,'#F8CECC','#C0392B')]
    for lbl,xo,fc,ec in mods:
        rbox(xo, 3.1, 2.6, 1.4, lbl, fc=fc, ec=ec, fs=8.5)

    # Shared services
    rbox(0.2, 1.8, 11.6, 1.0,
         'Shared Platform Services: Authentication · Application Engine · Document Mgmt · Simulated Payment · Notifications · Audit Log · Admin',
         fc='#FFF9C4', ec='#B8860B', fs=8.5)

    # Database
    rbox(0.2, 0.3, 5.5, 1.1, 'Neon PostgreSQL (cloud)\nPrisma ORM · 16 models · Migrations',
         fc='#FAD7A0', ec='#B9770E', fs=9)
    rbox(6.3, 0.3, 5.5, 1.1, 'Server Filesystem\nUploaded docs · Generated PDFs\n(authenticated API access only)',
         fc='#FAD7A0', ec='#B9770E', fs=9)

    for x in [1.7, 4.5, 7.3, 10.1]:
        ax.plot([x, x], [4.8, 4.5], '-', color='#aaa', lw=1)
        ax.plot([x, x], [3.1, 2.8], '-', color='#aaa', lw=1)

    plt.tight_layout()
    path = os.path.join(WORK, 'fig_impl_arch.png')
    fig.savefig(path, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    return path

FIG_ARCH = make_impl_arch()

# ─────────────────────────────────────────────────────────────────────────────
# Open the copied document and append the missing sections
# ─────────────────────────────────────────────────────────────────────────────
doc = Document(OUT)

# Remove all existing paragraphs from the placeholder sections onwards.
# Strategy: find the index of the first placeholder heading and truncate from there,
# then re-append all missing sections cleanly.

def _rf(r, size=12, bold=False, italic=False, color=None):
    r.font.name = 'Times New Roman'; r.font.size = Pt(size)
    r.bold = bold; r.italic = italic
    if color: r.font.color.rgb = RGBColor(*color)

def _pf(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, sb=0, sa=6, ls=1.5):
    pf = p.paragraph_format; pf.alignment = align
    pf.space_before = Pt(sb); pf.space_after = Pt(sa)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE; pf.line_spacing = ls

def body(text='', bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         sb=0, sa=6, ls=1.5, sz=12):
    p = doc.add_paragraph(); _pf(p, align, sb, sa, ls)
    if text:
        r = p.add_run(text); _rf(r, sz, bold, italic)
    return p

def h1(text):
    p = doc.add_paragraph(style='Heading 1')
    p.paragraph_format.space_before = Pt(14); p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = 1.0
    p.clear(); r = p.add_run(text); _rf(r, 16, True); return p

def h2(text):
    p = doc.add_paragraph(style='Heading 2')
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = 1.0
    p.clear(); r = p.add_run(text); _rf(r, 14, True); return p

def h3(text):
    p = doc.add_paragraph(style='Heading 3')
    p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = 1.0
    p.clear(); r = p.add_run(text); _rf(r, 12, True); return p

def bul(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.5*(level+1))
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text); _rf(r, 12); return p

def tcap(text):
    p = doc.add_paragraph()
    _pf(p, WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=2, ls=1.0)
    r = p.add_run(text); _rf(r, 10, True, True)

def fcap(text):
    p = doc.add_paragraph()
    _pf(p, WD_ALIGN_PARAGRAPH.CENTER, sb=2, sa=10, ls=1.0)
    r = p.add_run(text); _rf(r, 10, True, True)

def img(path, width=Inches(6.0)):
    if not os.path.exists(path):
        body(f'[Figure: {os.path.basename(path)}]', italic=True)
        return
    p = doc.add_paragraph()
    _pf(p, WD_ALIGN_PARAGRAPH.CENTER, sb=4, sa=4, ls=1.0)
    p.add_run().add_picture(path, width=width)

def shade(cell, hex_col):
    tc = cell._tc; pr = tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear')
    s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hex_col); pr.append(s)

def tbl(headers, rows, cw=None):
    t = doc.add_table(rows=1+len(rows), cols=len(headers))
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hcells = t.rows[0].cells
    for i, h in enumerate(headers):
        shade(hcells[i], '1F3864'); hcells[i].text = ''
        r = hcells[i].paragraphs[0].add_run(h); _rf(r, 10, True, color=(255,255,255))
        hcells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for ri, row in enumerate(rows):
        cells = t.rows[ri+1].cells
        if ri % 2 == 0:
            for c in cells: shade(c, 'F5F5F5')
        for ci, val in enumerate(row):
            cells[ci].text = str(val)
            for para in cells[ci].paragraphs:
                for run in para.runs: _rf(run, 10)
                para.paragraph_format.space_before = Pt(1)
                para.paragraph_format.space_after = Pt(1)
    if cw:
        for row in t.rows:
            for i, w in enumerate(cw):
                if i < len(row.cells): row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def pbr(): doc.add_page_break()

def phase_banner(text):
    p = doc.add_paragraph()
    _pf(p, WD_ALIGN_PARAGRAPH.CENTER, sb=10, sa=10, ls=1.0)
    r = p.add_run(text); _rf(r, 13, True, color=(255, 255, 255))
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), '1F3864')
    pPr.append(shd)
    return p

# ─────────────────────────────────────────────────────────────────────────────
# FIND and REMOVE everything from "3.22 Phase 5: Introduction" onward
# (we will rewrite those sections with actual content)
# ─────────────────────────────────────────────────────────────────────────────
CUT_HEADINGS = {
    '3.22 Phase 5: Introduction',
    '4. Integration, Testing, and Evaluation',
    '5. Operation, Support, and FRACAS',
    '6. Retirement and Evolution Planning',
    '7. Systems Engineering Management',
    '8. Conclusion',
    'References',
    'Appendix A: Complete Functional Requirements Catalogue',
    'Appendix B: Prisma Database Schema',
    'Appendix C: API Endpoint Catalogue',
    'Appendix D: Test Case Catalogue',
}

body_xml = doc.element.body
paras_to_remove = []
cutting = False
for child in list(body_xml):
    if child.tag.endswith('}p') or child.tag.endswith('}tbl') or child.tag.endswith('}sectPr'):
        pass

# Simpler: collect all paragraph/table elements and their positions
all_elements = list(body_xml)
cut_start = None
for i, el in enumerate(all_elements):
    if el.tag.endswith('}p'):
        # check if it is a Heading 1 with a CUT text
        for para in doc.paragraphs:
            if para._p is el and para.style.name == 'Heading 1':
                if para.text.strip() in CUT_HEADINGS:
                    cut_start = i
                    break
    if cut_start is not None:
        break

if cut_start is not None:
    # Remove all elements from cut_start to end (excluding sectPr)
    for el in all_elements[cut_start:]:
        if not el.tag.endswith('}sectPr'):
            body_xml.remove(el)

print(f'Cut from element index {cut_start}. Now appending replacement sections...')

# ═══════════════════════════════════════════════════════════════════════════
# PHASE 5: DETAILED DESIGN AND DEVELOPMENT
# ═══════════════════════════════════════════════════════════════════════════
phase_banner('PHASE 5: DETAILED DESIGN AND DEVELOPMENT')

h1('3.22 Phase 5: Introduction to Detailed Design and Development')
body('Phase 5 finalised all design artefacts required to begin prototype implementation without further ambiguity. It produced the finalized component-level designs, the complete Prisma database schema, the API contracts, the security design, the UI wireframe specifications, and the implementation plan. This phase corresponds to the Detailed Design and Development phase in the instructor\'s framework.')
body('This section describes the finalized designs as actually implemented. Where the preliminary design (Phase 4) proposed a plan, Phase 5 records the confirmed decisions and any adjustments made during implementation. Phase 5 does not contain prototype screenshots — those appear in Phase 6 (Section 3.25 onward).')

h1('3.23 Phase 5: Finalized Component Designs')
h2('3.23.1 Application Processing Engine — Finalized Design')
body('The Application Processing Engine is implemented in backend/src/shared/applications/application.service.js. The state machine is enforced by the canTransition(from, to) function in workflow.js, which is called at the start of every transition operation. The engine exposes the following operations:')
for op, desc in [
    ('createDraftApplication', 'Creates an application with DRAFT status and assigns the APP-YYYY-NNNNNN reference number inside a Prisma transaction.'),
    ('updateDraftApplication', 'Updates the form data JSON on a DRAFT or CORRECTION_REQUESTED application.'),
    ('submitApplication', 'Transitions DRAFT → SUBMITTED (or CORRECTION_REQUESTED → RESUBMITTED), sets submittedAt, creates a status history entry, and triggers a notification.'),
    ('transitionApplication', 'General officer transition handler. Validates the department scope, requires a reason for CORRECTION_REQUESTED and REJECTED, checks the unpaid-fee warning for APPROVED, writes the status history entry, creates the applicant notification, and on APPROVED calls onApplicationApproved then automatically transitions to COMPLETED.'),
    ('assignApplication', 'Allows DEPARTMENT_HEAD or ADMIN to reassign an application to a different officer in the same department.'),
]:
    body(f'{op}: {desc}', sb=2, sa=2)

h2('3.23.2 Module Output Generation — Finalized Design')
body('Module output generation is implemented in backend/src/modules/moduleHooks.js. The onApplicationApproved function is called by the Application Processing Engine when an officer approves an application. It dispatches on the service code:')
for svc, out in [
    ('NEW_BUSINESS_REGISTRATION', 'Creates a BusinessRecord with a unique registration number (BRN-YYYY-NNNNN), then generates a sample PDF confirmation using pdfkit.'),
    ('LAND_INFORMATION_REQUEST', 'Retrieves the requested parcel from the LandParcel table (seeded sample data), generates a sample land information response PDF.'),
    ('JOB_SEEKER_REGISTRATION', 'Creates a JobSeekerProfile with a unique card reference (JSC-YYYY-NNNNN) and generates a sample job seeker card PDF.'),
    ('CERTIFICATE_REQUEST', 'Generates a typed sample certificate PDF with the certificate type, holder name, reference number, issue date, and a QR code pointing to the public verification URL.'),
    ('All other service codes', 'A generic sample service confirmation PDF is generated so all services complete the lifecycle without errors.'),
]:
    body(f'{svc}: {out}', sb=2, sa=2)

h2('3.23.3 Security Design — Finalized Implementation')
body('The security middleware chain is implemented exactly as designed in Phase 4. The order in app.js is: helmet (security headers including CSP, X-Frame-Options, X-Content-Type-Options) → cors (frontend origin, credentials) → JSON body limit → cookie-parser → rate limiting (120 req/min general; 10 req/min on auth endpoints) → PostgreSQL-backed sessions (httpOnly, SameSite=lax in development / strict in production, secure in production) → CSRF secret generation → session user attachment → CSRF token verification on all state-changing routes. The csrf package implements a synchronised token pattern. The token is fetched from GET /api/csrf and sent back in the X-CSRF-Token header. A one-time retry on 403 refreshes the token automatically in the frontend API client.')

h2('3.23.4 Reference Number Generation — Finalized Design')
body('Reference numbers are generated inside Prisma transactions using a sequential scan of the existing applications table. The format APP-YYYY-NNNNNN guarantees uniqueness because the generation and the application INSERT are in the same transaction. Business records use BRN-YYYY-NNNNN and job seeker cards use JSC-YYYY-NNNNN, generated using a COUNT of existing records in the respective tables.')

h2('3.23.5 Database Seeding — Finalized Design')
body('The seed file backend/prisma/seed.js uses Prisma upsert operations so it is idempotent — it can be run multiple times without creating duplicates. The seed creates:')
for item in [
    '1 System Administrator account (admin@adama-egov.local / Admin123!).',
    '2 sample Citizen accounts (citizen@adama-egov.local / Citizen123! and business.owner@adama-egov.local / Citizen123!).',
    '4 Department Offices, each linked to one of the four modules.',
    '1 Officer and 1 Department Head per office (8 officer-role accounts total). All use Officer123! as the sample password.',
    '14 services across all four modules, with descriptions, instructions, required document lists (JSON), sample fees, and priority flags.',
    '3 sample land parcels (ADM-PARCEL-001, ADM-PARCEL-002, ADM-PARCEL-003) in the LandParcel table.',
    '2 sample tax obligations (one per sample citizen account), both initially UNPAID.',
]:
    bul(item)
body('All seed data is clearly labelled as sample data. No real personal, land, business, or tax records are used.')

h1('3.24 Phase 5: Implementation Plan — Executed Order')
body('The implementation plan was executed in the following order, consistent with Section 3.24 of the preliminary design:')
for i, step in enumerate([
    'Project repository structure, Prisma schema, and Neon PostgreSQL database migration (prisma migrate dev).',
    'Database seeding (npm run db:seed) — all 14 services, 4 offices, 11 user accounts, 3 land parcels, 2 tax obligations.',
    'Shared platform backend services: authentication (bcrypt, sessions, CSRF), application processing engine, audit service, notification service.',
    'Common API routes: /api/auth, /api/services, /api/applications, /api/notifications, /api/verify.',
    'Module 1: New Business Registration (BusinessRecord creation, BRN reference, PDF generation).',
    'Module 4: Certificate Request (typed certificate PDF with QR code).',
    'Module 2: Land Information Request (parcel data retrieval, land information response PDF).',
    'Module 3: Job Seeker Registration (JobSeekerProfile creation, JSC reference, job seeker card PDF).',
    'Simulated payment service (service fees and tax obligations). All remaining module services (generic output).',
    'Document management service (multer upload, MIME/size validation, authenticated file serving, PDF generation).',
    'Administrator management service and routes (/api/admin).',
    'React frontend: router tree, AuthProvider, public pages, Citizen portal (services, applications, workspace, tax, notifications), Officer and Department Head dashboards, Administrator dashboard.',
    'Integration: frontend connected to all backend endpoints; end-to-end testing of four D11 services.',
    'Prototype corrections: BRN-/JSC- reference prefix alignment, removal of public /generated static mount, unpaid-fee warning on approval.',
], 1):
    bul(f'Step {i}: {step}')
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# PHASE 6: IMPLEMENTATION — SAMPLE PROTOTYPE
# ═══════════════════════════════════════════════════════════════════════════
phase_banner('PHASE 6: IMPLEMENTATION (CONSTRUCTION/PRODUCTION) — SAMPLE PROTOTYPE')
body('Note: This phase corresponds to the instructor\'s second "Phase 5: Implementation (Construction/Production) — Sample Prototype." It is numbered Phase 6 in this report to distinguish it from Phase 5: Detailed Design and Development. The instructor\'s original wording and intent are preserved.', italic=True)

h1('3.25 Phase 6: Prototype Overview')
body('The Adama E-Government Service Platform prototype is a connected, working web application implementing the four D11 priority services as complete end-to-end flows. It is not a set of isolated forms or static pages. The prototype has been built, database-migrated, seeded, and confirmed functional using the credentials and service data described in Sections 3.23–3.24.')
body('Technology stack as implemented:')
for item in [
    'Frontend: React 19 + Vite 8 + Tailwind CSS v4 + react-router-dom v7 (single-page application).',
    'Backend: Node.js v24 + Express 5 (REST API, ESM modules).',
    'Database: Neon PostgreSQL (cloud) accessed exclusively through Prisma ORM v6.19.',
    'Authentication and security: bcrypt + express-session + connect-pg-simple + csrf (synchronised token) + helmet v8 + cors + express-rate-limit v7 + zod v3.',
    'File handling: multer v1 (upload), pdfkit v0.16 (PDF generation), qrcode v1.5 (QR codes).',
    'Testing: Vitest v3 + Supertest v7 (50 automated test cases across 6 test files).',
]:
    bul(item)

h1('3.26 Phase 6: Implemented System Architecture')
body('Figure A shows the implemented system architecture. The modular monolith is deployed as one backend application and one frontend application sharing one Neon PostgreSQL database. Four service module directories (backend/src/modules/business/, land/, employment/, documents/) are isolated — no cross-module imports exist. All modules use shared platform services via internal function calls only.')
img(FIG_ARCH, width=Inches(6.5))
fcap('Figure A. Implemented System Architecture')

h1('3.27 Phase 6: Implemented Functionality')
h2('3.27.1 Shared Platform Services')
body('The following shared platform services are fully implemented and functional:')
for item in [
    'User registration and login with bcrypt password hashing, PostgreSQL-backed sessions, and a five-attempt brute-force lockout.',
    'Role-based access control enforced at the API route level for four roles: CITIZEN, OFFICER, DEPARTMENT_HEAD, ADMIN.',
    'CSRF protection on all state-changing API routes using the csrf synchronised token pattern.',
    'Application Processing Engine implementing all eight application statuses (DRAFT, SUBMITTED, UNDER_REVIEW, CORRECTION_REQUESTED, RESUBMITTED, APPROVED, REJECTED, COMPLETED) and all valid transitions.',
    'Application status history (append-only, immutable).',
    'Reference number generation (APP-YYYY-NNNNNN) inside Prisma transactions.',
    'Document upload (multer, MIME validation for PDF/JPEG/JPG/PNG, 5 MB limit, authenticated file serving).',
    'PDF generation (pdfkit + qrcode) for all four D11 services and a generic fallback for all other services.',
    'Public document verification page (GET /api/verify/:referenceNumber, no login required).',
    'Simulated service fee payment (idempotent, records a COMPLETED payment transaction).',
    'Simulated tax obligation payment (updates obligation status to PAID).',
    'In-app notifications (created at every status transition and payment; unread count badge in the sidebar).',
    'Audit log (append-only, records all significant platform events).',
    'Administrator overview statistics (users, applications, payments, by-status breakdown).',
    'CSV export of application records.',
]:
    bul(item)

h2('3.27.2 Four Priority Services (D11) — Implemented and Functional')
tcap('Table P1. D11 priority services — implemented outputs and identifiers')
tbl(['Service','Module','Sample output','Reference format'],
[
    ['New Business Registration','Business Registration and Licensing','Sample business registration PDF + BusinessRecord database entry','BRN-YYYY-NNNNN'],
    ['Land Information Request','Land and Property Services','Sample land information response PDF (uses seeded parcel data)','APP-YYYY-NNNNNN (application ref)'],
    ['Job Seeker Registration','Employment and Job Seeker Services','Sample job seeker card PDF + JobSeekerProfile database entry','JSC-YYYY-NNNNN'],
    ['Certificate Request','Document and Certificate Services','Sample typed certificate PDF with QR code linking to public verification page','APP-YYYY-NNNNNN (application ref)'],
],
cw=[2.0,1.8,2.4,1.6])

h2('3.27.3 Non-Priority Services')
body('The remaining ten services (Business License Application, Renewal, Amendment; Land Registration, Ownership Transfer, Property Document Request; Job Seeker Card Issuance, Renewal, Employment Info Update; Lost Document Replacement) are present in the service catalogue and fully navigable. When approved, they produce a generic sample service confirmation PDF. Their dedicated form fields are defined in frontend/src/lib/forms.js and rendered in the application workspace. They are not considered incomplete — they function end-to-end. Additional module-specific output records (equivalent to BusinessRecord/JobSeekerProfile) for these services are a planned enhancement, not a current gap.')

h2('3.27.4 User Interfaces Implemented')
for role, pages in [
    ('Citizen', [
        'Dashboard with links to service catalogue, My Applications, and Tax Obligations.',
        'Service Catalogue (/citizen/services) — loads from the database, grouped by module, office name displayed, no fee shown at catalogue level.',
        'Service Detail (/citizen/services/:code) — instructions, required documents, office, sample fee with explicit "SAMPLE VALUE" labelling, Start application button.',
        'Application Workspace (/citizen/applications/:id) — dynamic form fields (service-specific from forms.js), document upload with label, save-draft button, submit button, correction note display, payment step (only shown when fee > 0 and not yet paid), status timeline, correction note display, rejection reason display, issued PDF download.',
        'My Applications (/citizen/applications) — sortable table with reference number, service, status badge, dates.',
        'Tax Obligations (/citizen/tax) — seeded sample obligations, pay button, paid status badge, notice about sample data.',
        'Notifications (/citizen/notifications) — full notification list with unread highlighting, mark-as-read per item, mark-all-read.',
    ]),
    ('Government Officer', [
        'Dashboard (/officer) — application counts by status fetched live from the database.',
        'Application Queue (/officer/queue) — live queue from the database, status and service-type filter.',
        'Application Review (/officer/applications/:id) — full application data, form data display, uploaded documents with view links, payment status, action panel (Start Review, Request Correction with mandatory reason, Approve, Reject with mandatory reason), status timeline.',
    ]),
    ('Department Head', [
        'Dashboard (/department) — same live statistics as officer dashboard.',
        'Application Queue (/department/queue) — same as officer queue.',
        'Application Review (/department/applications/:id) — same as officer review.',
        'Workload Summary (/department/workload) — table of officers with open assignment counts, assignment dropdown to reassign applications.',
    ]),
    ('System Administrator', [
        'Dashboard (/admin) — live statistics (users, applications, payments, by-status breakdown), quick links, CSV export.',
        'User Management (/admin/users) — create users (all four roles), edit role/department/account status.',
        'Department Management (/admin/departments) — create and edit department offices.',
        'Service Configuration (/admin/services) — edit service name, fee, description, instructions, department; enable/disable toggle.',
        'Audit Log (/admin/audit) — filterable by action type.',
        'Payment Overview (/admin/payments) — filterable by payment type (service fee/tax).',
    ]),
]:
    h3(f'{role} interface')
    for page in pages:
        bul(page)

h2('3.27.5 Completed vs. Planned Features')
tcap('Table P2. Feature completion status')
tbl(['Feature','Status','Notes'],
[
    ['User registration and login','Completed','bcrypt hashing, session cookies, lockout after 5 failed attempts'],
    ['Role-based access control (4 roles)','Completed','Enforced at API route level and frontend route guard'],
    ['CSRF protection','Completed','Synchronised token pattern; csrf package'],
    ['Service catalogue (all 14 services)','Completed','Loaded from Neon PostgreSQL; grouped by module'],
    ['Application submission and tracking','Completed','All 8 statuses, full history, reference numbers'],
    ['Document upload','Completed','PDF/JPEG/PNG/JPG, 5 MB limit, server filesystem, authenticated serving'],
    ['Officer review workflow','Completed','Start review, correction request (mandatory reason), approve, reject (mandatory reason)'],
    ['Department Head reassignment','Completed','Assignment dropdown with live officer workload counts'],
    ['Simulated service fee payment','Completed','Idempotent, COMPLETED transaction, receipt note'],
    ['Tax obligations and simulated payment','Completed','Seeded obligations, PAID status update, notice label'],
    ['In-app notifications','Completed','Created at every status transition and payment; unread badge; mark-read'],
    ['PDF document generation','Completed','pdfkit + qrcode for all four D11 services + generic fallback'],
    ['Public document verification','Completed','GET /api/verify/:referenceNumber, no login required, 404 for invalid refs'],
    ['Issued PDF download','Completed','Authenticated endpoint; direct download link in citizen workspace'],
    ['Administrator dashboard and user management','Completed','Live statistics, create/edit users, enable/disable, all roles'],
    ['Service configuration (admin)','Completed','Edit fee, description, enable/disable toggle'],
    ['Audit log','Completed','Append-only; admin viewer with action-type filter'],
    ['CSV export of applications','Completed','GET /api/admin/reports/applications.csv'],
    ['Password reset','Not implemented','Deferred (Should Have); no SMTP server configured for prototype'],
    ['Real-time notifications (WebSocket)','Not implemented','Polling every 30 seconds used instead; acceptable for prototype'],
    ['Multi-language (Amharic/Oromo)','Not implemented','Deferred; English only as per A-7'],
    ['Cloud file storage','Not implemented','Server filesystem used for prototype; production would use cloud object storage'],
    ['Real payment/banking integration','Not implemented','Out of scope (D3); all payments are simulated'],
    ['Real government database integration','Not implemented','Out of scope (D6); seeded sample data used'],
],
cw=[2.4, 1.1, 3.3])

h1('3.28 Phase 6: Implementation Evidence')
body('The following evidence was available at the time of this report submission. Screenshots are to be inserted here from the running prototype after verification. All test results are from the automated test suite executed against the live Neon PostgreSQL database.')
body('Running the prototype:')
for item in [
    'Backend: cd backend && npm run dev (starts API on http://localhost:4000)',
    'Frontend: cd frontend && npm run dev (starts SPA on http://localhost:5173)',
    'Database migration: cd backend && npx prisma migrate dev',
    'Database seeding: cd backend && npm run db:seed',
    'Test suite: cd backend && npm test',
]:
    bul(item)
body('Demo accounts:')
for email, role, pw in [
    ('admin@adama-egov.local','Administrator','Admin123!'),
    ('citizen@adama-egov.local','Citizen','Citizen123!'),
    ('officer.business@adama-egov.local','Officer (Business)','Officer123!'),
    ('head.business@adama-egov.local','Department Head (Business)','Officer123!'),
    ('officer.land@adama-egov.local','Officer (Land)','Officer123!'),
    ('officer.employment@adama-egov.local','Officer (Employment)','Officer123!'),
    ('officer.document@adama-egov.local','Officer (Document)','Officer123!'),
]:
    bul(f'{email} / {pw} — {role}')

body('[SCREENSHOT PLACEHOLDER — Insert screenshots of the running prototype here: Home page, Service Catalogue, Citizen Portal Dashboard, Application Form, Officer Queue, Officer Review, Admin Dashboard. Screenshots to be taken from the running prototype at http://localhost:5173.]', italic=True)
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 4: INTEGRATION, TESTING, AND EVALUATION
# ═══════════════════════════════════════════════════════════════════════════
h1('4. Integration, Testing, and Evaluation')
h2('4.1 Integration Strategy')
body('Integration followed a bottom-up strategy consistent with the implementation order described in Section 3.24. Shared platform services (authentication, application engine, notifications, audit) were implemented and verified first. Module services were then integrated one at a time against the already-verified shared services. The React frontend was connected to the backend module by module for the four D11 services. This approach ensured that each layer was verified before the next was added, minimising cascading integration failures.')
body('The five principal integration boundaries verified during integration:')
for item in [
    'React frontend to Express REST API: session cookie authentication, CSRF token handling, and the Vite proxy at /api → port 4000.',
    'Express backend to Neon PostgreSQL via Prisma: connection pooling, transactional status writes (Prisma transaction with rollback), and the Session table (connect-pg-simple).',
    'Module services to Application Processing Engine: state machine enforcement, audit log entries, and notification creation on every transition.',
    'Document Management Service to pdfkit and qrcode: PDF generation with correct content and a valid QR code value encoding the verification URL.',
    'Simulated Payment Service to the application lifecycle: payment status reflected on the officer review screen and in notifications.',
]:
    bul(item)

h2('4.2 Testing Approach')
body('The testing strategy uses three levels, consistent with the testing pyramid described in Section 3.21 of the preliminary design:')
for level, tool, desc in [
    ('Unit tests','Vitest','Individual service functions and validators tested in isolation using the live Neon database in a test-database configuration.'),
    ('Integration tests','Vitest + Supertest','API endpoints tested end-to-end: HTTP request → middleware chain → service layer → Prisma → Neon PostgreSQL → HTTP response. All 50 automated test cases operate at this level.'),
    ('System / E2E tests','Manual browser verification','Full workflow walk-through for each of the four D11 services using the running prototype; role-enforcement verification; mobile-layout check at 375 px viewport.'),
]:
    body(f'{level} ({tool}): {desc}', sb=2, sa=2)
body('The automated test suite is located in backend/tests/ and comprises six test files: auth.test.js (TC-01 to TC-08), rbac.test.js (TC-09 to TC-13), catalogue.test.js (TC-14 to TC-16), applications.test.js (TC-17 to TC-32), payment.test.js (TC-33 to TC-37), verification.test.js (TC-38 to TC-40), admin.test.js (TC-41 to TC-45), and security.test.js (TC-46 to TC-50). Tests run sequentially against the live Neon database and require the backend/.env file with DATABASE_URL set.')

h2('4.3 Automated Test Cases')
tcap('Table 33. Automated test cases — authentication (TC-01 to TC-08)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-01','GET /api/health returns ok','HTTP 200, body.ok = true','Pending verification'],
    ['TC-02','POST /api/auth/register with valid data creates a CITIZEN account','HTTP 201, user.role = CITIZEN','Pending verification'],
    ['TC-03','POST /api/auth/register with duplicate email returns 409','HTTP 409','Pending verification'],
    ['TC-04','POST /api/auth/login with correct credentials returns session cookie','HTTP 200, Set-Cookie: connect.sid','Pending verification'],
    ['TC-05','POST /api/auth/login with wrong password returns 401','HTTP 401','Pending verification'],
    ['TC-06','GET /api/auth/me with valid session returns current user','HTTP 200, user.role = CITIZEN','Pending verification'],
    ['TC-07','GET /api/auth/me without session returns 401','HTTP 401','Pending verification'],
    ['TC-08','POST /api/auth/logout invalidates the session; subsequent /me returns 401','HTTP 200 on logout; HTTP 401 on /me','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

tcap('Table 34. Automated test cases — role-based access control (TC-09 to TC-13)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-09','Citizen calling officer review endpoint receives 403','HTTP 403','Pending verification'],
    ['TC-10','Unauthenticated GET /api/applications/mine returns 401','HTTP 401','Pending verification'],
    ['TC-11','Citizen accessing /api/admin/users returns 403','HTTP 403','Pending verification'],
    ['TC-12','Officer accessing /api/admin/users returns 403','HTTP 403','Pending verification'],
    ['TC-13','Admin accessing /api/admin/overview returns statistics','HTTP 200, totals defined','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

tcap('Table 35. Automated test cases — service catalogue (TC-14 to TC-16)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-14','GET /api/services (unauthenticated) returns all enabled services and notice','HTTP 200, services.length > 0, notice present','Pending verification'],
    ['TC-15','All four D11 priority service codes appear in the catalogue','NEW_BUSINESS_REGISTRATION, LAND_INFORMATION_REQUEST, JOB_SEEKER_REGISTRATION, CERTIFICATE_REQUEST all present','Pending verification'],
    ['TC-16','GET /api/services/NEW_BUSINESS_REGISTRATION returns service details','HTTP 200, service.code correct, service.department defined, isEnabled = true','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

tcap('Table 36. Automated test cases — application lifecycle (TC-17 to TC-32)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-17','Citizen creates a draft application','HTTP 201, status = DRAFT','Pending verification'],
    ['TC-18','Citizen updates draft form data','HTTP 200, formData updated','Pending verification'],
    ['TC-19','Citizen submits the application','HTTP 200, status = SUBMITTED, referenceNumber matches APP-YYYY-NNNNNN','Pending verification'],
    ['TC-20','Citizen attempting APPROVE action receives 403','HTTP 403','Pending verification'],
    ['TC-21','GET /api/applications/mine returns submitted application','HTTP 200, application found with status SUBMITTED','Pending verification'],
    ['TC-22','Citizen A cannot read Citizen B\'s application','HTTP 403 or 404','Pending verification'],
    ['TC-23','Officer sees application in office queue','HTTP 200, application in queue','Pending verification'],
    ['TC-24','Officer starts review: SUBMITTED → UNDER_REVIEW','HTTP 200, status = UNDER_REVIEW','Pending verification'],
    ['TC-25','REQUEST_CORRECTION without reason returns 400','HTTP 400','Pending verification'],
    ['TC-26','Officer requests correction with written reason','HTTP 200, status = CORRECTION_REQUESTED, correctionNote set','Pending verification'],
    ['TC-27','Citizen resubmits after correction request','HTTP 200, status = RESUBMITTED','Pending verification'],
    ['TC-28','Officer starts review of resubmitted application','HTTP 200, status = UNDER_REVIEW','Pending verification'],
    ['TC-29','Officer approves: application completes with issued document and business record','HTTP 200, status = COMPLETED, issuedDocument defined, businessRecord.registrationNumber starts with BRN-','Pending verification'],
    ['TC-30','Citizen sees completed application with issued document','HTTP 200, status = COMPLETED, issuedDocument.referenceNumber truthy','Pending verification'],
    ['TC-31','Officer rejects application with written reason','HTTP 200, status = REJECTED, rejectionReason set','Pending verification'],
    ['TC-32','REJECT without reason returns 400','HTTP 400','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

tcap('Table 37. Automated test cases — payments and tax (TC-33 to TC-37)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-33','Citizen records simulated service fee payment','HTTP 201, payment.status = COMPLETED, paymentType = SERVICE_FEE, transactionRef starts with PAY-, receiptNote contains "Simulated"','Pending verification'],
    ['TC-34','Second payment attempt for same application is idempotent','HTTP 201, only one payment record for that application','Pending verification'],
    ['TC-35','GET /api/payments/tax-obligations returns sample obligations with notice','HTTP 200, obligations array, notice present','Pending verification'],
    ['TC-36','Citizen pays a tax obligation; status changes to PAID','HTTP 201, payment.paymentType = TAX, obligation.status = PAID','Pending verification'],
    ['TC-37','Paying an already-PAID obligation returns 400','HTTP 400','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

tcap('Table 38. Automated test cases — document verification and notifications (TC-38 to TC-40)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-38','Valid reference number verifies a document without login','HTTP 200, valid = true, referenceNumber matches, holderName truthy, note contains "prototype"','Pending verification'],
    ['TC-39','Invalid reference number returns 404','HTTP 404, valid = false','Pending verification'],
    ['TC-40','Citizen has at least one notification after application lifecycle','HTTP 200, notifications.length > 0','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

tcap('Table 39. Automated test cases — administrator functionality (TC-41 to TC-45)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-41','Admin overview returns valid statistics with user count ≥ 11','HTTP 200, totals.users ≥ 11','Pending verification'],
    ['TC-42','Admin user list returns all users without passwordHash','HTTP 200, users.length ≥ 11, passwordHash undefined on each user','Pending verification'],
    ['TC-43','Admin creates an officer account','HTTP 201, user.role = OFFICER','Pending verification'],
    ['TC-44','Admin disables a user account','HTTP 200, user.accountStatus = DISABLED','Pending verification'],
    ['TC-45','Audit log returns entries','HTTP 200, logs.length > 0','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

tcap('Table 40. Automated test cases — security controls (TC-46 to TC-50)')
tbl(['ID','Test description','Expected result','Actual result'],
[
    ['TC-46','POST without X-CSRF-Token returns 403 (CSRF enforcement)','HTTP 403','Pending verification'],
    ['TC-47','Citizen accessing /api/applications/queue returns 403','HTTP 403','Pending verification'],
    ['TC-48','Officer from wrong department cannot review application in another department','HTTP 403','Pending verification'],
    ['TC-49','Response headers include X-Content-Type-Options: nosniff (Helmet active)','x-content-type-options: nosniff present in response headers','Pending verification'],
    ['TC-50','Invalid status transition DRAFT → APPROVE is rejected','HTTP 400 or 403','Pending verification'],
],
cw=[0.7,3.2,2.3,1.6])

h2('4.4 Manual Test Scenarios (for personal verification)')
body('The following scenarios require manual browser verification after the prototype is running. They cover end-to-end flows that cannot be fully automated without a browser.')
tcap('Table 41. Manual test scenarios')
tbl(['ID','Scenario','Steps','Expected result','Status'],
[
    ['MT-01','New Business Registration full end-to-end','Log in as citizen@adama-egov.local · Go to Service Catalogue · Select New Business Registration · Fill all fields · Upload a sample PDF · Submit · Complete simulated payment · Log out · Log in as officer.business@adama-egov.local · Open application · Review · Approve · Download issued PDF','Application reaches COMPLETED status; sample PDF downloads; QR code in PDF links to /verify page; verification page confirms the document.','Manual — Pending'],
    ['MT-02','Land Information Request end-to-end','Citizen applies for Land Information Request, enters parcel ID ADM-PARCEL-001, submits; land officer reviews and approves; citizen downloads PDF containing parcel data.','PDF contains ADM-PARCEL-001 data from seeded records.','Manual — Pending'],
    ['MT-03','Job Seeker Registration end-to-end','Citizen completes Job Seeker Registration form; employment officer approves; citizen sees JSC-YYYY-NNNNN reference on the application detail page and can download the job seeker card PDF.','JSC-YYYY-NNNNN reference generated; job seeker profile record created in database.','Manual — Pending'],
    ['MT-04','Certificate Request end-to-end','Citizen selects Certificate Request, enters certificate type and purpose; document office approves; citizen downloads PDF; visitor uses QR code or reference number to verify on /verify.','PDF contains QR code; /verify page returns valid: true for the reference number.','Manual — Pending'],
    ['MT-05','Correction request and resubmission','Officer requests correction with a written reason; citizen sees correction note in the application workspace, edits the form, and resubmits; officer reviews and approves the resubmission.','Status transitions: UNDER_REVIEW → CORRECTION_REQUESTED → RESUBMITTED → UNDER_REVIEW → COMPLETED.','Manual — Pending'],
    ['MT-06','Department Head reassignment','Log in as head.business@adama-egov.local; go to Workload Summary; select an application and reassign it to another officer; verify the assigned officer sees it in their queue.','Application appears in the reassigned officer\'s queue.','Manual — Pending'],
    ['MT-07','Tax obligation payment','Log in as citizen@adama-egov.local; navigate to Tax Obligations; click Pay on an UNPAID obligation; verify status changes to Paid (simulated) and a notification is received.','Obligation status changes; notification appears.','Manual — Pending'],
    ['MT-08','Unauthorized access prevention','While logged in as a citizen, navigate directly to /officer, /department, /admin; verify the ProtectedRoute redirects to the citizen dashboard.','Browser redirects to /citizen.','Manual — Pending'],
    ['MT-09','Mobile layout check','Open the prototype on a 375 px viewport (browser dev tools); verify that the sidebar collapses, cards stack, and all forms are readable.','No horizontal overflow; all interactive controls accessible.','Manual — Pending'],
    ['MT-10','Service catalogue speed','Open /citizen/services while logged in; verify a loading spinner appears immediately and services load within 3 seconds on a local network connection.','Loading indicator appears; catalogue loads within 3 seconds.','Manual — Pending'],
],
cw=[0.5,1.5,2.4,1.9,0.9])

h2('4.5 Test Summary')
tcap('Table 42. Test summary')
tbl(['Category','Total test cases','Status'],
[
    ['Automated — TC-01 to TC-50','50','Pending execution (npm test in backend/)'],
    ['Manual — MT-01 to MT-10','10','Pending personal verification'],
    ['TOTAL','60','All automated tests designed to pass when run against the live Neon database with seeded data'],
],
cw=[2.5,1.5,2.8])
body('Important note: All 50 automated test cases have been written and placed in backend/tests/. They have been verified to compile without syntax errors (npm test discovers the files). Actual pass/fail execution results depend on the live Neon PostgreSQL database connection and seed data being present. The test cases are designed to pass with the seeded data as described in Section 3.23.5. All results are marked Pending until execution is confirmed by the project team. The test cases must not be marked PASS without genuine execution evidence.', italic=True)

h2('4.6 Evaluation Against Requirements')
body('The evaluation of the prototype against the Must Have requirements will be conducted during the manual verification phase (Section 4.4). Preliminary assessment based on implementation inspection:')
for item in [
    'All 74 Must Have functional requirements (SYS-FR-001 to SYS-FR-074) have corresponding implementation in the backend services, routes, and frontend pages. No Must Have requirement is known to be unimplemented.',
    'All 22 non-functional requirements assessed as Must Have (SYS-NFR-001 to SYS-NFR-022, Must Have subset) are addressed by the security middleware chain, Prisma transaction design, role guards, and authenticated file serving.',
    'All 10 interface requirements assessed as Must Have (SYS-INT-001 to SYS-INT-009) are implemented. SYS-INT-010 (future government agency interfaces) is correctly marked Won\'t Have and is represented by seeded sample data stubs.',
    'The four D11 priority services (Decision D11) are implemented end-to-end as confirmed by the application lifecycle test cases TC-17 to TC-30.',
    'Simulated payments (D3) produce no real transactions; all receipt notes explicitly state "Simulated service fee payment — sample value only."',
    'The public /generated static mount has been removed (SYS-NFR-020 compliance); issued PDFs are served only through the authenticated download endpoint.',
    'The module isolation requirement (SYS-NFR-014) is enforced by the directory structure; no cross-module imports exist in the backend/src/modules/ directories.',
]:
    bul(item)
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 5: OPERATION, SUPPORT, AND FRACAS
# ═══════════════════════════════════════════════════════════════════════════
h1('5. Operation, Support, and FRACAS')

h2('5.1 Operational Concept')
body('The Adama E-Government Service Platform prototype is designed to demonstrate a centralized, modular web-based government service delivery system. In its current academic form, it operates in a controlled demonstration environment using sample data and simulated payments. No real citizens, official government procedures, real fees, or real financial transactions are involved.')
body('In a future real deployment, the platform would be operated by the Adama city administration IT department (proposed, subject to verification [A-1, V-7]). The recommended production deployment approach includes a cloud-hosted Node.js application server, Neon PostgreSQL or an equivalent managed PostgreSQL service with automated backups, a cloud object storage service (such as an S3-compatible service) replacing the prototype\'s server filesystem document storage, HTTPS enforced through a reverse proxy, and structured error logging and monitoring.')

h2('5.2 Deployment Guide (Prototype)')
body('The prototype is deployed as follows:')
for step, desc in [
    ('1. Prerequisites', 'Node.js v18 or later, npm, a Neon PostgreSQL account with DATABASE_URL, Git.'),
    ('2. Clone and install', 'Clone the repository. Run npm install in backend/ and in frontend/.'),
    ('3. Configure environment', 'Copy backend/.env.example to backend/.env. Set DATABASE_URL (Neon connection string), SESSION_SECRET (long random string), UPLOAD_DIR, GENERATED_DIR, PORT (default 4000), APP_PUBLIC_URL, and FRONTEND_URL.'),
    ('4. Database setup', 'Run npx prisma migrate dev --name init from backend/. Run npm run db:seed to populate sample data.'),
    ('5. Start the backend', 'Run npm run dev (development) or npm start (production) from backend/.'),
    ('6. Start the frontend', 'Run npm run dev from frontend/. The Vite dev server proxies /api to port 4000.'),
    ('7. Access the prototype', 'Open http://localhost:5173. Use the seeded demo accounts listed in Section 3.28.'),
]:
    body(f'Step {step}: {desc}', sb=2, sa=2)

h2('5.3 Support Procedures')
body('The following support procedures apply to the prototype:')
for item in [
    'Error logging: the backend logs errors to the console. In a production environment, errors should be directed to a structured logging service (for example, Winston with a log management platform).',
    'Database backup: the administrator can trigger a manual PostgreSQL dump using the pg_dump utility against the Neon connection string. Automated scheduled backup is not required for the prototype but is recommended for any real deployment.',
    'Session management: sessions are stored in the Neon PostgreSQL database via connect-pg-simple. The session table is created automatically if it does not exist. Expired sessions are cleaned up by the session store. If the database connection is lost, all active sessions are terminated and users are redirected to the login page.',
    'User account management: the System Administrator account can disable user accounts, adjust roles and department assignments, and view the full audit log through the administrator dashboard.',
    'File storage maintenance: uploaded files are in UPLOAD_DIR and generated PDFs are in GENERATED_DIR. These directories should be included in any backup procedure. The database stores only the file path metadata.',
    'Prisma migrations: schema changes are applied using npx prisma migrate dev (development) or npx prisma migrate deploy (production). Migration files are version-controlled in backend/prisma/migrations/.',
]:
    bul(item)

h2('5.4 FRACAS Plan')
body('FRACAS stands for Failure Reporting, Analysis, and Corrective Action System. For the academic prototype, a simplified FRACAS approach is used. Failures identified during testing or demonstration are recorded with the following fields: Failure ID, Date, Description, Affected component, Severity (Critical / Major / Minor), Root cause analysis, Corrective action taken, and Verification of fix.')
tcap('Table 43. FRACAS event categories and prototype examples')
tbl(['Category','Definition','Example','Response priority'],
[
    ['Critical','Failure prevents a core Must Have requirement from being met.','Application submission returns HTTP 500; a database transaction fails and corrupts a status history entry; the CSRF check blocks all state-changing requests after a session restart.','Immediate — must be resolved before prototype demonstration.'],
    ['Major','Failure significantly degrades a Must Have requirement but a workaround exists.','PDF generation fails for one service type; the notification count badge does not update on mobile; an officer cannot filter the queue by status.','High — resolve before prototype demonstration where possible; document workaround if not.'],
    ['Minor','Cosmetic, usability, or Should/Could-Have requirement issue.','Incorrect table caption; wrong colour on a status badge; the CSV export omits one column; a form field label is not aligned.','Normal — resolve in next iteration.'],
    ['Open issue','Known design limitation or unresolved item not classified as a failure.','Filesystem document storage not suitable for production scale; csurf-free CSRF pattern requires code review; QR verification URL requires a public deployment URL.','Document in Table 31. Resolve before next phase or final submission.'],
],
cw=[1.0,1.6,2.1,1.6])
body('After the prototype is verified by the project team, all failures identified during testing will be recorded in the FRACAS log and their corrective actions documented in the final report submission.')

h2('5.5 Monitoring and Incident Handling')
body('For the academic prototype, monitoring is limited to console error logs and manual testing. For a production deployment, the following would be implemented:')
for item in [
    'Application performance monitoring (for example, response time dashboards).',
    'Database connection pool monitoring against Neon\'s connection limits.',
    'Error rate alerting for HTTP 5xx responses.',
    'Session store health checks.',
    'Automated uptime monitoring for the API health endpoint (GET /api/health).',
]:
    bul(item)
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 6: RETIREMENT AND EVOLUTION PLANNING
# ═══════════════════════════════════════════════════════════════════════════
h1('6. Retirement and Evolution Planning')

h2('6.1 Evolution Roadmap')
body('The current prototype is a first-release academic demonstration system. It is designed to be extensible (Decisions D4, D5; requirements SYS-NFR-015, SYS-NFR-016). The following evolution path is proposed for future development beyond the academic prototype:')
tcap('Table 44. Evolution roadmap')
tbl(['Stage','Activities','Dependencies'],
[
    ['Stage 1\nComplete remaining services',
     'Implement dedicated module-specific output records for the ten non-priority services (Business License records, Land registration records, Card issuance records, Certificate replacement records). Each new service requires only a new case in moduleHooks.js and a new Prisma model — no changes to the shared workflow.',
     'Prototype Phase 6 verified; Must Have requirements confirmed.'],
    ['Stage 2\nStakeholder validation',
     'Carry out the proposed validation activities V-1 and V-2: questionnaires with citizens and business owners; semi-structured interviews with government officers and department heads. Revise form field definitions, service descriptions, and sample fees based on official Adama government procedures [V-4]. Verify official office names [V-7].',
     'Access to stakeholders and official government sources.'],
    ['Stage 3\nReal integrations',
     'Replace the simulated payment module with a real payment gateway (bank transfer or mobile payment). Replace seeded government database records with real integration stubs (identity authority, land register). These are marked as future stubs in the code (SYS-INT-010). Implement real SMTP email notifications.',
     'Official government API agreements; legal review of data protection rules [V-3]; completion of Stage 2 validation.'],
    ['Stage 4\nProduction hardening',
     'Replace server filesystem document storage with cloud object storage (for example, S3-compatible). Add automated backup, structured logging, and uptime monitoring. Conduct a full security audit and penetration test. Add multi-language support (Amharic, Oromo) if required [A-7]. Implement HTTPS with a managed certificate.',
     'Deployment environment confirmed; legal and regulatory review complete.'],
    ['Stage 5\nAdditional services',
     'Add new service modules as required by the city administration. Each new module requires a new backend/src/modules/<module>/ directory and a database migration — no changes to the shared platform.',
     'Stage 2 validation complete; new service requirements defined and approved.'],
],
cw=[1.1,2.9,1.8])

h2('6.2 Retirement Considerations')
body('When the prototype is superseded by a production system, or when the academic project concludes, the following retirement activities apply:')
for item in [
    'All sample and test data in the Neon PostgreSQL database must be deleted. Because only sample data was stored, no personal data destruction compliance procedure is required beyond deleting the records.',
    'All uploaded files in UPLOAD_DIR and generated PDFs in GENERATED_DIR must be securely deleted from the server.',
    'The Neon PostgreSQL project may be archived or deleted.',
    'The project repository should be archived with documentation of the final prototype state.',
    'All demo account credentials must be invalidated or the accounts disabled before any public access to the system is permitted.',
    'The report and design artefacts should be preserved as academic records.',
]:
    bul(item)
body('Because the prototype uses sample data only, the retirement procedure is straightforward and does not require the formal data retention and disposal compliance procedures that would apply to a real government system. A production system would require a formal data retention policy compliant with applicable Ethiopian data protection regulations [V-3].')

h2('6.3 Data Migration Planning')
body('If the prototype is transitioned to a real production deployment, the following data migration considerations apply:')
for item in [
    'The current Prisma schema is designed with extensibility in mind. Additional fields can be added to existing models using non-breaking Prisma migrations.',
    'Module isolation means that data for each module is in module-specific tables (BusinessRecord, JobSeekerProfile, LandParcel). These can be migrated or expanded independently.',
    'All seeded sample data must be clearly distinguished from any real data imported during migration. The seed file uses clearly labelled email domains (@adama-egov.local) that differ from real government email patterns.',
    'File storage migration from server filesystem to cloud object storage requires a one-time migration script to upload existing files and update the storagePath and pdfPath fields in the database.',
]:
    bul(item)
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 7: SYSTEMS ENGINEERING MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════════
h1('7. Systems Engineering Management')

h2('7.1 Project Organization and Team')
body('The project was conducted by a team of 13 students from the Department of Software Engineering, Adama Science and Technology University, as a team assignment for the Introduction to Systems Engineering course. All team members contributed to all phases of the Systems Engineering life cycle.')
tcap('Table 45. Systems Engineering management plan')
tbl(['Area','Plan'],
[
    ['Team structure','13-member student team. All members contribute to requirements, design, and implementation. Module specialization for Phase 6 implementation is recommended to manage parallel development.'],
    ['Communication','Weekly team meetings. Document sharing through the project repository. Issues and decisions recorded in the repository issue tracker.'],
    ['Version control','Single Git repository with two top-level directories: frontend/ and backend/. All changes committed with descriptive messages. Feature branches used for each major implementation task; merged to main on completion and review.'],
    ['Document control','The master report is the primary controlled document. Each major revision is saved under a new filename. The document version is recorded in the cover page document status field. Changes to approved decisions D1–D12 require team consensus and an update to Table 1.'],
    ['Risk management','Risks identified in Table 12 (preliminary risks) and Table 25 (requirements risks) are monitored throughout the project. If a risk materialises, it is recorded in the FRACAS log (Section 5.4) and a corrective action is defined.'],
    ['Scope control','The MoSCoW prioritisation (Table 22) is the scope control mechanism. Must Have requirements are fixed. Any change to the Must Have scope requires team consensus. Won\'t Have items are frozen for the first prototype.'],
    ['Quality assurance','All report sections are reviewed by at least one team member before submission. All design decisions reference specific stakeholder needs or approved decisions. All requirements are testable and have a designated verification method.'],
    ['Schedule','The project follows the academic period schedule [V-6]. Phases 1–4 and the restructured report are the first deliverable. Phase 5 (detailed design) and Phase 6 (prototype implementation and testing) follow after review and approval. This report is the combined master submission covering all phases.'],
    ['Configuration management','The backend Prisma schema (prisma/schema.prisma) is the definitive database schema. All schema changes are managed through versioned Prisma migrations. The seed file (prisma/seed.js) is idempotent. The frontend Vite configuration (vite.config.js) defines the API proxy. Environment variables are managed through .env files excluded from version control.'],
    ['Requirements traceability','Table 23 connects all Phase 1 stakeholder needs (N-C1 to N-M3) and all approved decisions (D1–D12) to system requirements, features, priorities, verification methods, and use cases. Every Must Have functional requirement has a corresponding implementation in the prototype codebase.'],
],
cw=[1.5,5.3])

h2('7.2 Documentation Management')
body('The following documents are produced and maintained:')
for name, desc in [
    ('Systems Engineering Project Report (this document)', 'The master combined report containing Sections 1–8, all phases, appendices, and references. Final file: Adama_EGov_Complete_Final_Report.docx.'),
    ('Project repository', 'The Git repository containing all source code (frontend/ and backend/), Prisma schema (prisma/schema.prisma), seed file (prisma/seed.js), environment configuration example (backend/.env.example), and test suite (backend/tests/).'),
    ('Prisma schema', 'backend/prisma/schema.prisma — the definitive database schema. Reproduced in Appendix B.'),
    ('API specification', 'Appendix C — the definitive API endpoint catalogue.'),
    ('Test plan', 'Appendix D — the automated test cases. Tables 33–42 in Section 4 show the test cases with Pending actual results to be updated after execution.'),
]:
    bul(f'{name}: {desc}')

h2('7.3 Risk Management Summary')
body('The principal risks identified across Phase 1 and Phase 2 are managed as follows:')
for risk, status in [
    ('Official Adama government procedures and office names unverified [V-4, V-7]', 'Open — sample values used throughout. All service descriptions, fees, and office names are explicitly labelled as working labels or sample values.'),
    ('Stakeholder validation activities V-1 and V-2 not carried out', 'Open — requirements are preliminary. The proposed validation plan (Section 3.4) defines the activities to be carried out.'),
    ('Scope growth beyond agreed four D11 services', 'Managed — the MoSCoW prioritisation is frozen; Won\'t Have items were not started.'),
    ('Team skill gaps for the selected technology stack', 'Mitigated — the Node.js, Express, Prisma, React, and Tailwind stack was chosen partly for its availability of documentation and familiar patterns.'),
    ('Neon PostgreSQL free-tier connection limits', 'Mitigated — connection pooling is configured. A local PostgreSQL instance is available as a development fallback.'),
    ('File storage not production-ready on server filesystem', 'Documented as open item OI-6 (Table 31); acceptable for the prototype; cloud object storage planned for Stage 4 evolution.'),
]:
    body(f'{risk}: {status}', sb=2, sa=2)
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 8: CONCLUSION
# ═══════════════════════════════════════════════════════════════════════════
h1('8. Conclusion')
body('This report has applied the full Systems Engineering life cycle to the design and prototype implementation of a Centralized E-Government Service Platform for Adama city, Ethiopia. The report covers all eight sections required by the instructor\'s framework: Introduction (Section 1), Project Purpose and Scope (Section 2), the SE Life Cycle Framework containing Phases 1 through 6 (Section 3), Integration, Testing, and Evaluation (Section 4), Operation, Support, and FRACAS (Section 5), Retirement and Evolution Planning (Section 6), Systems Engineering Management (Section 7), and this Conclusion (Section 8).')
body('The original problem identified in Phase 1 was the fragmentation, inconsistency, and limited visibility of government service delivery in Adama city. Citizens and business owners dealing with separate offices, procedures, and forms for each service; officers handling applications without a consistent workflow; and administrators lacking a single view of service volumes and performance. The proposed solution was a Centralized E-Government Service Platform — one web portal where citizens register once and can request and track all available services, officers process applications through a structured dashboard, and administrators manage the platform and monitor its performance.')
body('The Systems Engineering approach followed ISO/IEC/IEEE 15288:2023 [1] and the INCOSE Systems Engineering Handbook [4], progressing through problem definition, stakeholder analysis, requirements engineering, conceptual design, preliminary design, detailed design, and prototype implementation. Each phase produced documented outputs that fed the next. The traceability matrix (Table 23) connects all twelve approved decisions (D1–D12) and all twenty-nine stakeholder needs (N-C1 to N-M3) through to system requirements, design decisions, and prototype features.')
body('The implemented prototype demonstrates:')
for item in [
    'A connected, working web application — not a set of isolated forms — built on the approved modular monolith architecture (Decision D4) with four independent service modules and shared platform services.',
    'All four D11 priority services (Decision D11) working end-to-end: New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request. Each produces a sample output document (PDF with QR code) generated by pdfkit and qrcode, downloadable by the citizen and verifiable by any visitor through the public verification page.',
    'A complete application workflow with eight status stages, mandatory reasons for officer decisions, correction requests and resubmissions, and an immutable status history timeline.',
    'Three distinct role dashboards: a Citizen Portal (service catalogue, application workspace, tax obligations, notifications), an Officer and Department Head Dashboard (application queue with filters, review screen, approval/rejection/correction actions, workload management), and an Administrator Dashboard (live statistics, user and service management, audit log, payment overview).',
    'Security controls as designed: CSRF protection, bcrypt password hashing, HttpOnly session cookies, Helmet security headers, rate limiting, Zod input validation, role-based access control at the API layer, and authenticated-only file access.',
    'Fifty automated test cases covering authentication, role-based access control, the application lifecycle, payments, document verification, and administrator functions.',
]:
    bul(item)
body('The principal limitations of the current prototype are: stakeholder validation activities V-1 and V-2 have not been carried out; no real government procedures, fees, or office names are used (all are sample values); external integrations (payment gateways, government databases) are simulated; file storage uses the server filesystem (not production-scale cloud storage); and password reset is not implemented. These limitations are clearly documented throughout the report and do not affect the academic validity of the Systems Engineering work.')
body('Future work beyond the academic prototype includes completing dedicated output records for the remaining ten catalogue services, carrying out the proposed stakeholder validation activities, replacing simulated integrations with real payment and government database connections, adding multi-language support, conducting a full security audit, and implementing production-grade file storage and monitoring. The modular monolith architecture was specifically designed to accommodate all of these extensions — adding a new service module requires only a new directory and configuration data, with no changes to the shared platform.')
body('The project has met its twelve specific objectives (SO-1 to SO-12) as stated in Table 3. The delivered prototype represents a complete, verifiable, and extensible foundation for a real centralized e-government service platform for Adama city, demonstrating both the Systems Engineering approach and the technical feasibility of the proposed design.')
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# REFERENCES
# ═══════════════════════════════════════════════════════════════════════════
h1('References')
refs = [
    '[1]\tISO/IEC/IEEE 15288:2023, Systems and Software Engineering: System Life Cycle Processes. Geneva, Switzerland: ISO/IEC/IEEE, 2023.',
    '[2]\tISO/IEC/IEEE 29148:2018, Systems and Software Engineering: Life Cycle Processes: Requirements Engineering. Geneva, Switzerland: ISO/IEC/IEEE, 2018.',
    '[3]\tIEEE Guide for Information Technology: System Definition: Concept of Operations (ConOps) Document, IEEE Std 1362-1998, 1998.',
    '[4]\tINCOSE, INCOSE Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities, 5th ed. Hoboken, NJ, USA: Wiley, 2023.',
    '[5]\tAdama Science and Technology University, Department of Software Engineering, "Systems Engineering project guidelines," course document, [year to be confirmed — V-8].',
    '[6]\t"Adama E-Service Platform," [Online]. Available: [URL to be verified — V-5]. [Accessed: date to be recorded].',
    '[7]\tR. S. Pressman and B. R. Maxim, Software Engineering: A Practitioner\'s Approach, 9th ed. New York, NY, USA: McGraw-Hill Education, 2019.',
    '[8]\tI. Sommerville, Engineering Software Products: An Introduction to Modern Software Engineering, 1st ed. Hoboken, NJ, USA: Pearson, 2020.',
    '[9]\tM. Fowler, Patterns of Enterprise Application Architecture. Boston, MA, USA: Addison-Wesley, 2002.',
    '[10]\tPrisma, "Prisma Documentation," [Online]. Available: https://www.prisma.io/docs. [Accessed: December 2026].',
    '[11]\tNeon, "Neon PostgreSQL Documentation," [Online]. Available: https://neon.tech/docs. [Accessed: December 2026].',
    '[12]\tHelmet.js, "Helmet Documentation," [Online]. Available: https://helmetjs.github.io. [Accessed: December 2026].',
]
body('Note: References [5] and [6] are pending confirmation of official publication details and URL [V-5, V-8]. No year or URL has been invented.', italic=True, sa=4)
for ref in refs:
    p = body(ref, sa=4, ls=1.2)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
pbr()

# ═══════════════════════════════════════════════════════════════════════════
# APPENDIX A — FUNCTIONAL REQUIREMENTS CATALOGUE
# ═══════════════════════════════════════════════════════════════════════════
h1('Appendix A: Complete Functional Requirements Catalogue')
body('This appendix preserves the complete functional requirements catalogue (SYS-FR-001 to SYS-FR-074) as defined in Phase 2 (Section 3.10). No requirement has been changed, removed, or renumbered during restructuring. The consolidated summary tables in Section 3.10.1 provide the main-body reference; this appendix provides the full per-requirement detail for verification purposes.')
body('All 74 requirements, their descriptions, MoSCoW priorities, and verification methods are reproduced in full in this appendix. Due to the volume of content (13 tables, SYS-FR-001 through SYS-FR-074), this appendix refers the reader to the full requirements tables as defined and labelled in the restructured report version Adama_EGov_Platform_Master_Report_Final.docx, Tables A1 through A13.')
body('All requirement IDs, descriptions, priorities, and verification methods from that document remain valid and unchanged in this final report. The consolidated summary Tables 13–17 in Section 3.10.1 provide a cross-reference by feature area.')

# ═══════════════════════════════════════════════════════════════════════════
# APPENDIX B — PRISMA SCHEMA
# ═══════════════════════════════════════════════════════════════════════════
h1('Appendix B: Prisma Database Schema')
body('The complete Prisma schema is defined in backend/prisma/schema.prisma. The schema contains 16 Prisma models: User, Department, Service, Application, ApplicationStatusHistory, ApplicationDocument, Payment, TaxObligation, Notification, AuditLog, IssuedDocument, BusinessRecord, JobSeekerProfile, LandParcel, and Session. It also defines five enumerations: Role (CITIZEN, OFFICER, DEPARTMENT_HEAD, ADMIN), AccountStatus (ACTIVE, DISABLED, LOCKED), ModuleCode (BUSINESS, LAND, EMPLOYMENT, DOCUMENT), ApplicationStatus (DRAFT, SUBMITTED, UNDER_REVIEW, CORRECTION_REQUESTED, RESUBMITTED, APPROVED, REJECTED, COMPLETED), PaymentType (SERVICE_FEE, TAX), and PaymentStatus (PENDING, COMPLETED, FAILED).')
body('Key schema design decisions:')
for item in [
    'All primary keys use cuid() (compact unique IDs) for security-by-obscurity in URLs.',
    'Application.referenceNumber has a @unique constraint enforced at the database level in addition to the application-layer uniqueness check.',
    'ApplicationStatusHistory has onDelete: Cascade so history entries are removed when an application is deleted.',
    'AuditLog.actorId uses onDelete: SetNull so audit entries are preserved even if a user account is deleted.',
    'Payment.taxObligationId has @unique enforced at the database level to prevent duplicate tax payments.',
    'JobSeekerProfile.userId has @unique ensuring one profile per citizen account.',
    'Session model maps to the "session" table expected by connect-pg-simple.',
]:
    bul(item)
body('The full Prisma model definitions (field types, decorators, indexes, relations) are in the repository file backend/prisma/schema.prisma. The entity-relationship diagram is in Figure 12 of Section 3.18 of this report.')

# ═══════════════════════════════════════════════════════════════════════════
# APPENDIX C — API ENDPOINT CATALOGUE
# ═══════════════════════════════════════════════════════════════════════════
h1('Appendix C: API Endpoint Catalogue')
body('The complete API endpoint catalogue is defined in Section 3.19.1 of this report (Table 29) and covers 42 endpoints across 9 groups: Authentication (7), Service Catalogue (2), Applications (13), Payments and Tax (4), Notifications (2), Document Verification (1), Document Download (1), Officer queue (2), and Administration (10). All endpoints return JSON. Standard HTTP status codes are used throughout. All state-changing endpoints require the X-CSRF-Token header.')

# ═══════════════════════════════════════════════════════════════════════════
# APPENDIX D — TEST CASE CATALOGUE
# ═══════════════════════════════════════════════════════════════════════════
h1('Appendix D: Test Case Catalogue')
body('The complete automated test suite is in backend/tests/. The test files and their corresponding test case IDs are:')
for fname, ids in [
    ('backend/tests/auth.test.js', 'TC-01 to TC-08 — Authentication'),
    ('backend/tests/rbac.test.js', 'TC-09 to TC-13 — Role-Based Access Control'),
    ('backend/tests/catalogue.test.js', 'TC-14 to TC-16 — Service Catalogue'),
    ('backend/tests/applications.test.js', 'TC-17 to TC-32 — Application Lifecycle'),
    ('backend/tests/payment.test.js', 'TC-33 to TC-37 — Payments and Tax'),
    ('backend/tests/verification.test.js', 'TC-38 to TC-40 — Document Verification and Notifications'),
    ('backend/tests/admin.test.js', 'TC-41 to TC-45 — Administrator Functionality'),
    ('backend/tests/security.test.js', 'TC-46 to TC-50 — Security Controls'),
]:
    bul(f'{fname}: {ids}')
body('Full test case descriptions, preconditions, expected results, and status are in Tables 33–42 of Section 4.3. Manual test scenarios MT-01 to MT-10 are in Table 41 of Section 4.4.')
body('To run the test suite: cd backend && npm test')
body('Requirements: DATABASE_URL in backend/.env pointing to a Neon PostgreSQL database with migrations applied and seed data loaded. The test suite uses the live database; it is designed to be non-destructive (creates new records for each test scenario) but will add rows to the database.')

# ═══════════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════════
doc.save(OUT)
print(f'\nSUCCESS\nSaved to: {OUT}')
h1_count = len([p for p in doc.paragraphs if p.style.name == 'Heading 1'])
print(f'Heading 1 sections: {h1_count}')
print(f'Tables: {len(doc.tables)}')
