# build_restructured.py
# Output: Adama_EGov_Platform_Restructured_Master_Report.docx
# Follows instructor's official framework:
#   1. Introduction
#   2. Project Purpose and Scope
#   3. Systems Engineering Life Cycle Framework (Phases 1-6)
#   4. Integration, Testing, and Evaluation
#   5. Operation, Support, and FRACAS
#   6. Retirement and Evolution Planning
#   7. Systems Engineering Management
#   8. Conclusion
#   Appendices A-D
#
# Corrections applied:
#   - Duplicate tables removed
#   - 13 FR tables consolidated to 5 (IDs/priorities/descriptions preserved)
#   - Developer-detail tables moved to appendices
#   - Alternative diagrams consolidated
#   - Section renumbering throughout

import os, shutil
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

WORK = r'c:\Users\hp\Downloads\introduction to system engineering'
OUT  = os.path.join(WORK, 'Adama_EGov_Platform_Master_Report_Final.docx')

# ─────────────────────────────────────────────────────────────────────────────
# REUSE EXISTING DIAGRAMS (already generated)
# ─────────────────────────────────────────────────────────────────────────────
FIG1  = os.path.join(WORK, 'p4_fig1.png')   # Stakeholder grid
FIG2  = os.path.join(WORK, 'p4_fig2.png')   # Context diagram
FIG3  = os.path.join(WORK, 'p4_fig3.png')   # Use case diagram
FIG4  = os.path.join(WORK, 'p4_fig4.png')   # State-transition
FIG5  = os.path.join(WORK, 'p4_fig5.png')   # Activity/workflow
FIG8  = os.path.join(WORK, 'p4_fig8.png')   # Alt 3 selected architecture
FIG9  = os.path.join(WORK, 'p4_fig9.png')   # High-level architecture
FIG10 = os.path.join(WORK, 'p4_fig10.png')  # Subsystem decomposition
FIG11 = os.path.join(WORK, 'p4_fig11.png')  # Conceptual ERD
FIG12 = os.path.join(WORK, 'p4_fig12.png')  # Role-based interaction
FIG13 = os.path.join(WORK, 'p4_fig13.png')  # Interface diagram
FIG16 = os.path.join(WORK, 'p4_fig16.png')  # Detailed DB ERD (appendix)
FIG17 = os.path.join(WORK, 'p4_fig17.png')  # Security chain
FIG18 = os.path.join(WORK, 'p4_fig18.png')  # UI wireframes
FIG19 = os.path.join(WORK, 'p4_fig19.png')  # Test pyramid

# Generate the alternative comparison combined figure (replaces figs 6+7+8 individually)
def make_fig_alts():
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    fig.suptitle('Figure 7. Three Alternative System Concepts', fontsize=10, style='italic')
    titles = ['Alternative 1\nIndependent Departmental Systems',
              'Alternative 2\nCentralized Tight Monolith',
              'Alternative 3\nCentralized Modular Monolith (SELECTED)']
    colors = ['#FADBD8', '#FAD7A0', '#D5F5E3']
    ecs    = ['#C0392B', '#B9770E', '#1E8449']
    for i, (ax, title, fc, ec) in enumerate(zip(axes, titles, colors, ecs)):
        ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis('off')
        ax.add_patch(FancyBboxPatch((0.5,0.5),9,8.5,boxstyle='round,pad=0.2',
                                   lw=2,edgecolor=ec,facecolor=fc))
        ax.text(5,8.8,title,ha='center',va='top',fontsize=8.5,fontweight='bold',
                multialignment='center',color='#222')
        if i==0:
            for j,lbl in enumerate(['Dept A\nSystem','Dept B\nSystem','Dept C\nSystem','Dept D\nSystem']):
                ax.add_patch(FancyBboxPatch((0.7+j*2.3,2.5),2.0,3.5,boxstyle='round,pad=0.1',
                                           lw=1.2,edgecolor='#555',facecolor='white'))
                ax.text(1.7+j*2.3,4.25,lbl,ha='center',va='center',fontsize=7.5,multialignment='center')
            ax.text(5,1.5,'Each citizen must register separately\non each system.',
                    ha='center',fontsize=7.5,color='#C0392B',style='italic',multialignment='center')
        elif i==1:
            ax.add_patch(FancyBboxPatch((1.5,2.0),7.0,5.5,boxstyle='round,pad=0.1',
                                       lw=1.5,edgecolor='#B9770E',facecolor='white'))
            ax.text(5,5.5,'ALL MODULES\ntightly coupled\nin one codebase',
                    ha='center',va='center',fontsize=9,multialignment='center',color='#333')
            ax.text(5,1.5,'Changes in one module\nmay break all others.',
                    ha='center',fontsize=7.5,color='#B9770E',style='italic',multialignment='center')
        else:
            ax.add_patch(FancyBboxPatch((0.7,2.0),8.6,4.0,boxstyle='round,pad=0.1',
                                       lw=1.5,edgecolor='#1E8449',facecolor='white'))
            for j,lbl in enumerate(['Mod 1','Mod 2','Mod 3','Mod 4']):
                ax.add_patch(FancyBboxPatch((0.9+j*2.1,2.2),1.9,1.4,boxstyle='round,pad=0.1',
                                           lw=1,edgecolor='#555',facecolor='#EAF4FB'))
                ax.text(1.85+j*2.1,2.9,lbl,ha='center',va='center',fontsize=7.5)
            ax.add_patch(FancyBboxPatch((1.5,3.8),7.0,1.9,boxstyle='round,pad=0.1',
                                       lw=1,edgecolor='#B8860B',facecolor='#FFF9C4'))
            ax.text(5,4.75,'Shared Services',ha='center',va='center',fontsize=8,color='#555')
            ax.text(5,1.5,'One platform, isolated modules,\nshared services.',
                    ha='center',fontsize=7.5,color='#1E8449',style='italic',multialignment='center')
    plt.tight_layout()
    path = os.path.join(WORK,'fig_alts_combined.png')
    fig.savefig(path,dpi=160,bbox_inches='tight',facecolor='white')
    plt.close(fig)
    return path

FIG_ALTS = make_fig_alts()
print('Diagrams ready.')

# ─────────────────────────────────────────────────────────────────────────────
# DOCUMENT HELPERS
# ─────────────────────────────────────────────────────────────────────────────
doc = Document()
for sec in doc.sections:
    sec.page_width=Cm(21.0); sec.page_height=Cm(29.7)
    sec.top_margin=Cm(2.54); sec.bottom_margin=Cm(2.54)
    sec.left_margin=Cm(2.54); sec.right_margin=Cm(2.54)
    hdr=sec.header; hp=hdr.paragraphs[0]
    hp.text='Adama City E-Government Service Platform  —  Systems Engineering Project Report'
    hp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    for run in hp.runs:
        run.font.name='Times New Roman'; run.font.size=Pt(9)
        run.italic=True; run.font.color.rgb=RGBColor(80,80,80)
    ftr=sec.footer; fp=ftr.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    fr=fp.add_run(); fr.font.name='Times New Roman'; fr.font.size=Pt(9)
    for tag,txt in [('begin',''),('instrText',' PAGE '),('end','')]:
        if tag=='instrText':
            el=OxmlElement('w:instrText'); el.text=txt; fr._r.append(el)
        else:
            el=OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'),tag); fr._r.append(el)

def _rf(r,size=12,bold=False,italic=False,color=None):
    r.font.name='Times New Roman'; r.font.size=Pt(size)
    r.bold=bold; r.italic=italic
    if color: r.font.color.rgb=RGBColor(*color)

def _pf(p,align=WD_ALIGN_PARAGRAPH.JUSTIFY,sb=0,sa=6,ls=1.5):
    pf=p.paragraph_format; pf.alignment=align
    pf.space_before=Pt(sb); pf.space_after=Pt(sa)
    pf.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; pf.line_spacing=ls

def body(text='',bold=False,italic=False,align=WD_ALIGN_PARAGRAPH.JUSTIFY,sb=0,sa=6,ls=1.5,sz=12):
    p=doc.add_paragraph(); _pf(p,align,sb,sa,ls)
    if text:
        r=p.add_run(text); _rf(r,sz,bold,italic)
    return p

def h1(text):
    p=doc.add_paragraph(style='Heading 1')
    p.paragraph_format.space_before=Pt(14); p.paragraph_format.space_after=Pt(6)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    p.clear(); r=p.add_run(text); _rf(r,16,True); return p

def h2(text):
    p=doc.add_paragraph(style='Heading 2')
    p.paragraph_format.space_before=Pt(10); p.paragraph_format.space_after=Pt(4)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    p.clear(); r=p.add_run(text); _rf(r,14,True); return p

def h3(text):
    p=doc.add_paragraph(style='Heading 3')
    p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(3)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    p.clear(); r=p.add_run(text); _rf(r,12,True); return p

def bul(text,level=0):
    p=doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent=Inches(0.5*(level+1)); p.paragraph_format.space_after=Pt(3)
    r=p.add_run(text); _rf(r,12); return p

def nbul(text,level=0):
    p=doc.add_paragraph(style='List Number')
    p.paragraph_format.left_indent=Inches(0.5*(level+1)); p.paragraph_format.space_after=Pt(3)
    r=p.add_run(text); _rf(r,12); return p

def tcap(text):
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=2,ls=1.0)
    r=p.add_run(text); _rf(r,10,True,True)

def fcap(text):
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=2,sa=10,ls=1.0)
    r=p.add_run(text); _rf(r,10,True,True)

def img(path,width=Inches(6.0)):
    if not os.path.exists(path):
        body(f'[Diagram: {os.path.basename(path)} — file not found]',italic=True)
        return
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=4,sa=4,ls=1.0)
    p.add_run().add_picture(path,width=width)

def shade(cell,hex_col):
    tc=cell._tc; pr=tc.get_or_add_tcPr()
    s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear')
    s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),hex_col); pr.append(s)

def tbl(headers,rows,cw=None):
    t=doc.add_table(rows=1+len(rows),cols=len(headers))
    t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    hcells=t.rows[0].cells
    for i,h in enumerate(headers):
        shade(hcells[i],'1F3864'); hcells[i].text=''
        r=hcells[i].paragraphs[0].add_run(h); _rf(r,10,True,color=(255,255,255))
        hcells[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
    for ri,row in enumerate(rows):
        cells=t.rows[ri+1].cells
        if ri%2==0:
            for c in cells: shade(c,'F5F5F5')
        for ci,val in enumerate(row):
            cells[ci].text=str(val)
            for para in cells[ci].paragraphs:
                for run in para.runs: _rf(run,10)
                para.paragraph_format.space_before=Pt(1); para.paragraph_format.space_after=Pt(1)
    if cw:
        for row in t.rows:
            for i,w in enumerate(cw):
                if i<len(row.cells): row.cells[i].width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(2)
    return t

def pbr(): doc.add_page_break()

def add_field(p, instr, sz=11):
    r=p.add_run(); _rf(r,sz)
    b=OxmlElement('w:fldChar'); b.set(qn('w:fldCharType'),'begin'); b.set(qn('w:dirty'),'true')
    r._r.append(b)
    it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=instr; r._r.append(it)
    s=OxmlElement('w:fldChar'); s.set(qn('w:fldCharType'),'separate'); r._r.append(s)
    t=OxmlElement('w:t'); t.text=' (update fields in Word) '; r._r.append(t)
    e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),'end'); r._r.append(e)

def phase_banner(text):
    p=doc.add_paragraph()
    _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=10,sa=10,ls=1.0)
    r=p.add_run(text); _rf(r,13,True,color=(255,255,255))
    # shade the paragraph run background via XML
    pPr=p._p.get_or_add_pPr()
    shd=OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto')
    shd.set(qn('w:fill'),'1F3864'); pPr.append(shd)
    return p

# ─────────────────────────────────────────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────────────────────────────────────────
for txt,sz,bd,sa in [
    ('ADAMA SCIENCE AND TECHNOLOGY UNIVERSITY',14,True,4),
    ('Department of Software Engineering',12,False,2),
    ('Introduction to Systems Engineering',12,False,10),
    ('','12',False,16),
    ('SYSTEMS ENGINEERING PROJECT REPORT',14,True,8),
    ('Design of a Centralized E-Government Service\nPlatform for Adama City, Ethiopia',16,True,16),
]:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=sa,ls=1.0)
    if txt: r=p.add_run(txt); _rf(r,int(str(sz)),bd)

team=[('1','Baran Abdeta Atomsa','UGR/30224/15'),('2','Belete Alemu Bezabih','UGR/26433/14'),
      ('3','Bemnet Abebe Anjejo','UGR/34012/16'),('4','Bonsa Bedaso Tufa','UGR/26103/14'),
      ('5','Cherinet Derbie Mamo','UGR/34158/16'),('6','Dagim Mekonin Ashenafi','UGR/30362/15'),
      ('7','Elham Seid Ahmed','UGR/34286/16'),('8','Eyuel Ashenafi Zeleke','UGR/34382/16'),
      ('9','Feven Korso Edao','UGR/34409/16'),('10','Firezer Gelan Delansisa','UGR/26828/14'),
      ('11','Foziya Jemal Abebaw','UGR/34468/16'),('12','Gemechis Adugna Gemeda','UGR/25945/14'),
      ('13','Hailegebriel Bekalu Bula','UGR/34534/16')]
tt=doc.add_table(rows=1+len(team),cols=3); tt.style='Table Grid'; tt.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,h in enumerate(['No.','Student Name','ID Number']):
    shade(tt.rows[0].cells[i],'1F3864'); tt.rows[0].cells[i].text=''
    r=tt.rows[0].cells[i].paragraphs[0].add_run(h); _rf(r,11,True,color=(255,255,255))
    tt.rows[0].cells[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
for ri,(no,name,sid) in enumerate(team):
    for ci,val in enumerate([no,name,sid]):
        tt.rows[ri+1].cells[ci].text=val
        tt.rows[ri+1].cells[ci].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER if ci!=1 else WD_ALIGN_PARAGRAPH.LEFT
for w,wi in zip([0.5,3.5,1.5],[0,1,2]):
    for row in tt.rows: row.cells[wi].width=Inches(w)
doc.add_paragraph()
for lbl,val in [('Instructor:','[Name of Instructor to be added]'),
                ('Date:','December 2026'),
                ('Document status:','Draft — restructured submission, pending formal academic review and approval')]:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=4,sa=4,ls=1.0)
    r1=p.add_run(f'{lbl} '); _rf(r1,12,True)
    r2=p.add_run(val); _rf(r2,12)
pbr()

# ─────────────────────────────────────────────────────────────────────────────
# TABLE OF CONTENTS (manual — update field numbers in Word after opening)
# ─────────────────────────────────────────────────────────────────────────────
body('TABLE OF CONTENTS',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=4,sz=14,ls=1.0)
body('The table of contents below is generated automatically from the report headings. Page numbers are populated by Microsoft Word: right-click the table and choose "Update Field" (or press Ctrl+A then F9) after the document opens.',italic=True,sa=8,ls=1.0,sz=10)
p_toc=doc.add_paragraph(); _pf(p_toc,WD_ALIGN_PARAGRAPH.LEFT,sb=0,sa=6,ls=1.15)
add_field(p_toc,' TOC \\o "1-3" \\h \\z \\u ')
pbr()

# LIST OF FIGURES
body('LIST OF FIGURES',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,sz=14,ls=1.0)
for f in [
    'Figure 1. Stakeholder Influence and Interest Grid (working estimates)',
    'Figure 2. Operational Context Diagram (simulated external systems shown dashed)',
    'Figure 3. System Use Case Diagram',
    'Figure 4. Application State-Transition Diagram',
    'Figure 5. Application Workflow Activity Diagram (swimlane)',
    'Figure 6. High-Level System Architecture – Adama E-Gov Service Platform',
    'Figure 7. Three Alternative System Concepts (comparison)',
    'Figure 8. Subsystem Decomposition Diagram',
    'Figure 9. Conceptual Entity-Relationship Diagram',
    'Figure 10. Role-Based Interaction Model',
    'Figure 11. Conceptual Interface and Integration Diagram',
    'Figure 12. Detailed Database Entity-Relationship Diagram (Prisma Schema)',
    'Figure 13. Security Middleware Chain (Request Processing Order)',
    'Figure 14. User Interface Wireframe Layouts (Citizen Portal, Officer Dashboard, Admin Dashboard)',
    'Figure 15. Testing Strategy — Test Pyramid',
]:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.LEFT,sb=1,sa=2,ls=1.0)
    r=p.add_run(f); _rf(r,11)
pbr()

# LIST OF TABLES
body('LIST OF TABLES',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,sz=14,ls=1.0)
for t in [
    'Table 1. Approved project decisions (D1–D12)',
    'Table 2. Problem areas (hypotheses to be validated)',
    'Table 3. Specific objectives',
    'Table 4. Proposed stakeholder offices (to be verified)',
    'Table 5. Stakeholder analysis (working estimates)',
    'Table 6. Stakeholder concerns',
    'Table 7. Proposed validation activities',
    'Table 8. Stakeholder needs register (N-C1 to N-M3)',
    'Table 9. Assumptions register (A-1 to A-14)',
    'Table 10. Items requiring verification (V-1 to V-9)',
    'Table 11. Project and system constraints',
    'Table 12. Preliminary risks',
    'Table 13. Functional requirements — Authentication, Service Catalogue, and Application Management',
    'Table 14. Functional requirements — Four service modules',
    'Table 15. Functional requirements — Document upload and management',
    'Table 16. Functional requirements — Payment, notifications, and dashboards',
    'Table 17. Functional requirements — Document generation and verification',
    'Table 18. Non-functional requirements',
    'Table 19. Interface requirements (summary)',
    'Table 20. Data entities and requirements (summary)',
    'Table 21. Application status transitions',
    'Table 22. MoSCoW prioritization of system requirements',
    'Table 23. Requirements traceability matrix (D1–D12 and N-C1 to N-M3)',
    'Table 24. Verification and validation plan',
    'Table 25. Requirements risks and open issues',
    'Table 26. Design objectives and evaluation criteria (with weighted alternative evaluation)',
    'Table 27. Subsystem identification and responsibilities (summary)',
    'Table 28. Preliminary design — component responsibilities summary',
    'Table 29. API endpoint groups summary',
    'Table 30. Security controls design',
    'Table 31. Phase 5 and Phase 6 open items',
    'Table 32. Integration and testing summary',
    'Table 33. FRACAS event categories',
    'Table 34. Evolution roadmap',
    'Table 35. Systems Engineering management plan',
]:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.LEFT,sb=1,sa=2,ls=1.0)
    r=p.add_run(t); _rf(r,11)
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 1 — INTRODUCTION
# ═════════════════════════════════════════════════════════════════════════════
h1('1. Introduction')
h2('1.1 Background')
body('Governments in many countries are moving public services from paper-based, counter-based processes to online systems. This is commonly called electronic government (e-government). The general aim is to make services easier to reach, faster to process, more transparent, and less dependent on repeated physical visits.')
body('The city of Adama already operates an E-Service Platform [6]. In this project that platform is used only as a reference for understanding which government services exist and what information they typically require. This project does not copy or redesign that platform. Its purpose is to design a new, centralized, modular platform from a systems engineering perspective and to build a working prototype demonstrating the design.')
body('The proposed platform brings services from four government areas into one web application:')
for i in ['Business Registration and Licensing.','Land and Property Services.',
           'Employment and Job Seeker Services.','Document and Certificate Services.']:
    bul(i)
body('It also provides shared services for all modules: user authentication, application management, document management, notifications, simulated payment processing, a basic tax inquiry and simulated tax payment feature, and administrative management.')
h2('1.2 Project Context')
body('This work is a project of the course Introduction to Systems Engineering in the Department of Software Engineering, Adama Science and Technology University. It follows the mandatory Systems Engineering life cycle framework of the course guidelines [5], which is consistent with the general life cycle approach of ISO/IEC/IEEE 15288 [1] and the INCOSE Systems Engineering Handbook [4].')
body('The report covers all phases of the Systems Engineering life cycle as required by the instructor\'s framework: from problem definition through requirements, conceptual design, preliminary design, detailed design and development, and implementation of a sample prototype, to integration and testing, operation and support, retirement and evolution planning, and SE management.')

h2('1.3 Approved Decisions (D1–D12)')
body('The project team approved the following decisions at the beginning of the project. All phases of this report are consistent with these decisions.')
tcap('Table 1. Approved project decisions (D1–D12)')
tbl(['No.','Decision'],[
    ['D1','Keep the four proposed main modules: Business Registration and Licensing; Land and Property Services; Employment and Job Seeker Services; Document and Certificate Services.'],
    ['D2','Include basic tax inquiry and simulated tax payment as a shared payment feature, not as a fifth module.'],
    ['D3','Use simulated payments instead of real banking integration.'],
    ['D4','Use a modular monolith architecture.'],
    ['D5','Implement at least one complete working service from each of the four modules first.'],
    ['D6','Keep external government and banking integrations simulated.'],
    ['D7','Build a web application for citizens, government officers, and administrators.'],
    ['D8','Use IEEE citation style unless the university specifies another style.'],
    ['D9','Include a proposed interview and questionnaire plan to validate stakeholder information. These are planned activities, not completed ones.'],
    ['D10','Keep the existing stakeholder list and add proposed offices as stakeholder groups, with official names marked for verification.'],
    ['D11','First prototype services: New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request.'],
    ['D12','Include a simple, high-level Concept of Operations (ConOps) in Phase 1. Detailed use cases and technical design are left for later phases.'],
],cw=[0.5,6.3])

h2('1.4 Report Conventions')
body('This report uses the following labels to maintain academic honesty:')
for i in ['[A-n] is an assumption made by the project team that must be confirmed or corrected.',
           '[V-n] is an item requiring verification with an official source, the instructor, or stakeholders.',
           'Proposed marks an item that the project team suggests but that has not been confirmed.',
           'Sample values are not official government values.',
           'Planned marks a prototype activity or test that has been designed but not yet executed.']:
    bul(i)
body('The report does not claim that stakeholder validation activities, testing, or prototype demonstrations have been completed unless evidence is provided. All such activities are marked as planned.')
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 2 — PROJECT PURPOSE AND SCOPE
# ═════════════════════════════════════════════════════════════════════════════
h1('2. Project Purpose and Scope')
h2('2.1 Problem Statement and Problem Areas')
body('Citizens and business owners who need city services — registering a business, obtaining or renewing a license, handling land matters, registering as a job seeker, or requesting certificates — may need to deal with different offices, procedures, and forms for each service. Without a consistent and centralized workflow, officers\' work can become repetitive and hard to monitor. There is therefore a need for one centralized, secure, and easy-to-use web platform.')
body('The underlying root causes are: fragmentation (services delivered through separate processes or systems); limited standardization (workflows, statuses, and forms not uniform across services); limited visibility (applicants and managers cannot easily see progress or workload); and heavy manual effort (checking, recording, and communicating are largely manual).')
tcap('Table 2. Problem areas (hypotheses to be validated)')
tbl(['Area','Possible problem','Who is affected'],[
    ['Access','Users may need to visit offices physically for information or submission.','Citizens, businesses'],
    ['Information','Requirements, fees, and steps may be unclear or scattered.','Citizens, businesses'],
    ['Consistency','Different services may use different processes and formats.','All users'],
    ['Document handling','Paper documents may be lost, duplicated, or hard to check.','Citizens, officers'],
    ['Tracking','Applicants may not easily know the status of their application.','Citizens, businesses'],
    ['Communication','Requests for corrections or decisions may not reach applicants promptly.','Citizens, officers'],
    ['Payment','Paying fees or taxes may require separate steps or visits.','Citizens, businesses'],
    ['Workload','Officers may spend time on manual checking and record keeping.','Officers'],
    ['Oversight','Managers may find it difficult to monitor workload and performance.','Administrators, managers'],
    ['Verification','It may be difficult to confirm quickly whether an issued document is genuine.','Citizens, third parties'],
],cw=[1.3,3.5,2.0])

h2('2.2 General Objective')
body('To design and develop a prototype of a centralized, secure, and user-friendly web-based E-Government Service Platform for Adama city that allows citizens and businesses to request and track government services online, and allows government officers and administrators to process and manage those services efficiently.')

h2('2.3 Specific Objectives')
tcap('Table 3. Specific objectives')
tbl(['ID','Specific objective'],[
    ['SO-1','Identify and analyse stakeholders and document their needs, concerns, and expectations.'],
    ['SO-2','Define a clear system scope, boundary, assumptions, and constraints.'],
    ['SO-3','Describe a high-level concept of operations showing how each user group uses the platform.'],
    ['SO-4','Specify functional and non-functional requirements in Requirements Engineering.'],
    ['SO-5','Design a centralized modular monolith architecture with shared services and four service modules.'],
    ['SO-6','Design secure authentication and role-based access for citizens, officers, and administrators.'],
    ['SO-7','Design a generic application workflow supporting submission, review, correction, approval, rejection, and tracking.'],
    ['SO-8','Design and implement document upload, notifications, and simulated payment, including tax inquiry as a shared feature.'],
    ['SO-9','Implement at least one complete working service from each module in the first prototype.'],
    ['SO-10','Provide an officer dashboard and an administrative dashboard.'],
    ['SO-11','Test and evaluate the prototype against the defined requirements.'],
    ['SO-12','Plan operation, support, failure reporting (FRACAS), and future evolution of the system.'],
],cw=[0.6,6.2])

h2('2.4 System Scope and Boundaries')
body('The system of interest is the Adama E-Government Service Platform prototype: a centralized web application built as a modular monolith. It consists of shared platform services and four independent service modules. The first working prototype implements one complete end-to-end service from each module, as listed in Decision D11. The remaining services within each module appear in the service catalogue and are planned for progressive implementation.')
body('In scope: shared services (authentication, application management, document management, notifications, simulated payment, tax inquiry, audit and administration); all four modules with their full service lists; three user roles (Citizen/Business Owner/Job Seeker, Government Officer/Department Head, System Administrator); and the working prototype of the four D11 services.')
body('Out of scope for the prototype: real payment gateway or banking integration; real connection to government databases; legally binding digital signatures; native mobile applications and offline operation; real SMS delivery; a full tax administration module; and official legal review of the system. All external integrations are simulated.')
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 3 — SE LIFE CYCLE FRAMEWORK
# ═════════════════════════════════════════════════════════════════════════════
h1('3. Systems Engineering Life Cycle Framework')
h2('3.1 Overview of the SE Life Cycle Approach')
body('This project follows the Systems Engineering life cycle defined by the course guidelines [5], which is consistent with ISO/IEC/IEEE 15288:2023 [1] and the INCOSE Systems Engineering Handbook [4]. The life cycle used is a sequential-with-feedback model covering six phases from problem definition through prototype implementation, followed by integration, testing, operation, retirement, and SE management.')
body('Each phase produces documented outputs that feed the next phase. All phases are subject to review and approval before the subsequent phase begins. The phases and their principal concerns are:')
for phase,concern in [
    ('Phase 1: Problem Definition and Stakeholder Analysis','Define the problem, identify stakeholders, establish needs and high-level ConOps.'),
    ('Phase 2: Requirements Engineering','Derive testable functional, non-functional, interface, and data requirements from stakeholder needs.'),
    ('Phase 3: Conceptual Design','Develop and evaluate alternative system concepts; select the preferred concept.'),
    ('Phase 4: Preliminary Design','Define the detailed architecture, database schema, API contracts, security design, wireframes, and testing plan.'),
    ('Phase 5: Detailed Design and Development','Finalize all design artefacts; complete component-level design; prepare the implementation plan.'),
    ('Phase 6: Implementation','Build the sample prototype; demonstrate the four D11 services; collect initial evidence.'),
]:
    bul(f'{phase}: {concern}')

h2('3.2 Note on Phase Numbering')
body('The instructor\'s framework lists "Phase 5" twice: once for Detailed Design and Development, and once for Implementation (Construction/Production) — Sample Prototype. To maintain clarity and consistent numbering throughout this report, these two activities are separated as Phase 5 and Phase 6 respectively. This renaming does not change the instructor\'s intended scope for either activity. The term "Phase 6: Implementation" in this report corresponds directly to the instructor\'s second "Phase 5: Implementation (Construction/Production) — Sample Prototype." The original wording is preserved in the phase headings.')

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 1
# ─────────────────────────────────────────────────────────────────────────────
phase_banner('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS')

h1('3.3 Phase 1: Stakeholder Identification and Analysis')
body('Phase 1 established the stakeholder landscape for the platform. Stakeholders are identified from the project description and general knowledge of public service platforms. Their actual interests remain subject to the proposed validation activities described below. [V-2]')
h2('3.3.1 Proposed Stakeholder Offices')
tcap('Table 4. Proposed stakeholder offices (to be verified)')
tbl(['Proposed office','Assumed relation to the platform','Status'],[ 
    ['Business Registration and Licensing Office','Handles Module 1 applications.','Name to be verified [V-7]'],
    ['Land Administration Office','Handles Module 2 applications.','Name to be verified [V-7]'],
    ['Employment and Job Seeker Services Office','Handles Module 3 applications.','Name to be verified [V-7]'],
    ['Document and Certificate Issuing Office','Handles Module 4 applications.','Name to be verified [V-7]'],
    ['City Administration IT Department','Operates and maintains a deployed platform.','Name to be verified [V-7]'],
    ['Finance or Revenue Office','Relevant to fee collection and the tax inquiry feature.','Name to be verified [V-7]'],
],cw=[2.1,2.8,1.9])
h2('3.3.2 Stakeholder Analysis')
body('Table 5 presents a working estimate of stakeholder influence and interest, used for planning engagement. The placement of each stakeholder on the influence-interest grid (Figure 1) follows these estimates.')
tcap('Table 5. Stakeholder analysis (working estimates)')
tbl(['Stakeholder','Role','Interest','Influence','Engagement approach'],[
    ['Citizens','Request services, upload documents, pay, track','High','Medium','Questionnaire; usability testing'],
    ['Business owners','Request business services, renew licenses','High','Medium','Interview or questionnaire'],
    ['Job seekers','Register, obtain and renew cards','High','Low–Medium','Questionnaire; usability testing'],
    ['Government officers','Review and decide on applications','High','High','Interviews; design review'],
    ['System administrators','Manage users, services, settings','High','High','Consult on management and security'],
    ['Department heads','Oversee workload and decisions','High','High','Interviews on approval and reporting'],
    ['Proposed service offices (four)','Own the service areas of the four modules','High','High','Verify names and roles; interviews'],
    ['City administration management','Policy, approval, oversight','Medium','High','Keep informed; align with official goals'],
    ['IT Department (proposed)','Operate and maintain','Medium','Medium','Interview on deployment and support'],
    ['Finance or Revenue Office (proposed)','Fees and tax-related records','Medium','High','Verify role; consult on payment needs'],
    ['Banks and payment providers','Would process real payments in future','Low','Medium','Define a simulated interface'],
    ['Data protection regulators','Set privacy and security rules','Medium','High','Verify applicable rules [V-3]'],
    ['Project team and instructor','Design, build, evaluate','High','High','Regular reviews'],
],cw=[1.5,1.7,0.65,0.75,2.2])
img(FIG1,width=Inches(5.5)); fcap('Figure 1. Stakeholder Influence and Interest Grid (working estimates)')
h2('3.3.3 Stakeholder Concerns')
tcap('Table 6. Stakeholder concerns')
tbl(['Stakeholder','Possible concern'],[
    ['Citizens and businesses','Difficulty of use, loss of documents, privacy of personal data, trust in online payment.'],
    ['Officers and department heads','Extra workload during change, unclear responsibilities, errors in digital records.'],
    ['Administrators and IT support','Security, system reliability, user management effort, maintenance.'],
    ['Finance or Revenue Office (proposed)','Accuracy of payment and tax-related records; separation between sample and real data.'],
    ['Management','Cost, compliance with regulations, accountability.'],
    ['All','Unauthorized access to data, system downtime.'],
],cw=[2.0,4.8])

h1('3.4 Phase 1: Proposed Stakeholder Validation Plan')
body('Status: All activities described are proposed. None has been carried out. No findings in this report result from interviews, questionnaires, or surveys.')
tcap('Table 7. Proposed validation activities')
tbl(['Group','Method','Indicative sample','Main topics','Items validated'],[
    ['Citizens','Short questionnaire','About 20 to 30','Current service difficulties, device access, preferred features','V-1, V-2, A-6'],
    ['Business owners','Short interview or questionnaire','About 5 to 8','Business-related service experience, documents, payment','V-1, V-2'],
    ['Government officers','Semi-structured interview','About 3 to 5 across offices','Review steps, document checking, workload','V-1, V-2, V-4'],
    ['Department heads','Semi-structured interview','One per proposed office','Approvals, reporting needs, responsibilities','V-2, V-4, V-7'],
    ['IT support staff','Short interview','About 1 to 2','Deployment, support, security, backup','V-2, A-1, A-10'],
],cw=[1.1,1.4,1.0,2.1,1.2])

h1('3.5 Phase 1: Stakeholder Needs')
body('All stakeholder needs are stated in plain language and are subject to validation through the proposed activities. They are presented in a consolidated register below.')
tcap('Table 8. Stakeholder needs register (N-C1 to N-M3)')
tbl(['ID','Stakeholder group','Need'],[
    ['N-C1','Citizens / Business Owners / Job Seekers','Create an account and log in securely.'],
    ['N-C2','Citizens / Business Owners / Job Seekers','Find services and see clearly what is required (documents, fees, steps).'],
    ['N-C3','Citizens / Business Owners / Job Seekers','Submit applications and upload documents online.'],
    ['N-C4','Citizens / Business Owners / Job Seekers','Pay applicable fees through a simple process (simulated).'],
    ['N-C5','Citizens / Business Owners / Job Seekers','Check tax obligations and pay taxes (simulated).'],
    ['N-C6','Citizens / Business Owners / Job Seekers','Track the status of each application and see its history.'],
    ['N-C7','Citizens / Business Owners / Job Seekers','Receive notifications about changes, corrections, and decisions.'],
    ['N-C8','Citizens / Business Owners / Job Seekers','Correct and resubmit an application when requested.'],
    ['N-C9','Citizens / Business Owners / Job Seekers','Receive and download issued documents, certificates, licenses, or cards.'],
    ['N-C10','Citizens / Business Owners / Job Seekers','Verify the authenticity of a document issued by the platform.'],
    ['N-C11','Citizens / Business Owners / Job Seekers','Use the system easily on a computer or mobile browser.'],
    ['N-C12','Citizens / Business Owners / Job Seekers','Be confident that personal data are protected.'],
    ['N-O1','Government Officers / Dept. Heads','See a list of applications assigned to or available for their office.'],
    ['N-O2','Government Officers / Dept. Heads','View application data and uploaded documents in one place.'],
    ['N-O3','Government Officers / Dept. Heads','Request corrections with a clear message to the applicant.'],
    ['N-O4','Government Officers / Dept. Heads','Approve or reject an application with a recorded reason.'],
    ['N-O5','Government Officers / Dept. Heads','Issue outputs such as certificates, licenses, or cards.'],
    ['N-O6','Government Officers / Dept. Heads','See the status of payments related to an application.'],
    ['N-O7','Government Officers / Dept. Heads','Track workload; department heads reassign work and see summaries.'],
    ['N-A1','System Administrators','Create and manage user accounts, roles, and offices.'],
    ['N-A2','System Administrators','Configure services, fees, and required document lists without changing code.'],
    ['N-A3','System Administrators','View an audit record of important actions.'],
    ['N-A4','System Administrators','See summary statistics about applications, payments, and processing.'],
    ['N-A5','System Administrators','Operate and maintain the system reliably, including backups.'],
    ['N-I1','IT Support (proposed)','Receive clear documentation for deployment, support, and recovery.'],
    ['N-F1','Finance / Revenue Office (proposed)','View payment records and the status of simulated tax payments.'],
    ['N-M1','City Administration Management','Consistent and transparent service delivery.'],
    ['N-M2','City Administration Management','Overview reports for monitoring service performance.'],
    ['N-M3','City Administration Management','A system that can later be extended with new services and real integrations.'],
],cw=[0.7,2.0,4.1])

h1('3.6 Phase 1: Concept of Operations (High-Level)')
body('The platform is a web application used through a standard browser. Users sign in with a role-specific account. Citizens submit and follow requests, officers process them, and administrators manage the platform. External systems — payment gateways, government databases, and message services — are simulated in the prototype (D3, D6). Figure 2 shows the operational context.')
img(FIG2,width=Inches(6.2)); fcap('Figure 2. Operational Context Diagram (simulated external systems shown dashed)')

h1('3.7 Phase 1: Assumptions and Items to Verify')
body('The following assumptions and verification items govern the entire project. Any requirement or design decision that depends on an unresolved assumption or verification item is explicitly marked in this report.')
tcap('Table 9. Assumptions register (A-1 to A-14)')
tbl(['ID','Assumption','How to confirm'],[
    ['A-1','The city administration has, or could have, technical staff able to operate a web application.','Consult the administration or instructor'],
    ['A-2','Influence and interest levels of stakeholders are reasonable planning estimates.','Validate through stakeholder interviews'],
    ['A-3','The first prototype services (D11) are suitable and will be approved by the instructor.','Instructor approval'],
    ['A-4','Only sample or dummy data will be used in the prototype.','Confirm with the instructor'],
    ['A-5','Service fees, required documents, and approval steps shown are sample values, not official ones.','Replace with official values if available'],
    ['A-6','Citizens have access to a device with a web browser and an internet connection.','Validate through the questionnaire'],
    ['A-7','English is used as the interface language of the prototype.','Confirm the language requirement'],
    ['A-8','The tax inquiry feature uses seeded sample tax records, not real tax data.','Confirm with the instructor'],
    ['A-9','Prototype assumptions: simulated payment is acceptable; 10 concurrent users; local filesystem storage for prototype.','Confirm with the instructor'],
    ['A-10','The team has, or can acquire, the skills needed for the selected technology.','Team skills check'],
    ['A-11','Indicative sample sizes for validation activities are suitable for a student project.','Confirm with the instructor'],
    ['A-12','Proposed offices in Table 4 are working labels; official names and responsibilities may differ.','Verify with official sources [V-7]'],
    ['A-13','IEEE citation style is used unless the university specifies another style.','Confirm with the instructor [V-8]'],
    ['A-14','The ConOps is high-level and may change after validation and in Phase 2.','Review in Phase 2'],
],cw=[0.5,3.7,2.6])
tcap('Table 10. Items requiring verification (V-1 to V-9)')
tbl(['ID','Item to verify','Status'],[
    ['V-1','Actual problems of current service delivery in Adama.','Not started (Section 6)'],
    ['V-2','Real needs and priorities of each stakeholder group.','Not started (Section 6)'],
    ['V-3','Data protection, e-service, and digital signature rules that apply in Ethiopia.','Not started'],
    ['V-4','Official procedures, required documents, and fees of each selected service.','Not started'],
    ['V-5','Whether the existing Adama E-Service Platform may be reviewed for reference.','Not started'],
    ['V-6','Project dates and deliverable schedule.','Not started'],
    ['V-7','Official names and responsibilities of the proposed offices.','Not started'],
    ['V-8','Report template, numbering, and citation style required by the instructor.','Not started'],
    ['V-9','Permission and ethical conditions for interviews and questionnaires.','Not started'],
],cw=[0.5,3.8,2.5])

h1('3.8 Phase 1: Constraints and Risks')
tcap('Table 11. Project and system constraints')
tbl(['Type','Scope','Constraint'],[
    ['Time','Project','The project must be completed within the academic period and deliverables schedule.'],
    ['Resources','Project','The project is carried out by students, with limited team size and budget.'],
    ['Methodology','Project','The Systems Engineering life cycle defined by university guidelines must be followed.'],
    ['Scope','Project','A working prototype only, with at least one complete service per module.'],
    ['Integration','Project','External government and banking integrations cannot be real.'],
    ['Data','Project','No real personal or official data may be used. [A-4]'],
    ['Architecture','System','A modular monolith (D4).'],
    ['Platform','System','A web application accessible through standard browsers.'],
    ['Security','System','Secure authentication and role-based access must be included.'],
    ['Payments','System','Simulated only (D3).'],
    ['Maintainability','System','Services should be added through configuration and modules, not redesign.'],
],cw=[1.2,0.9,4.7])
tcap('Table 12. Preliminary risks')
tbl(['Risk','Possible effect','Response'],[
    ['Scope grows too large','Prototype not completed','Fix scope to one complete service per module first (D5, D11)'],
    ['Official procedure information unavailable','Service logic is inaccurate','Use clearly labelled sample values [A-5]'],
    ['Stakeholders unavailable for interviews','Needs not validated','Use instructor guidance; state the limitation'],
    ['Team skill gaps','Delays','Choose a familiar technology stack; plan skills assessment early'],
    ['Security weaknesses','Data exposure','Apply basic secure design and testing'],
    ['Neon PostgreSQL free-tier limits','Development disruption','Use connection pooling; local PostgreSQL as development fallback if needed'],
    ['Module boundary violations','Reduced maintainability','Establish code review rule: no cross-module direct imports'],
],cw=[1.8,1.8,3.2])

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 2 — REQUIREMENTS ENGINEERING
# ─────────────────────────────────────────────────────────────────────────────
pbr()
phase_banner('PHASE 2: REQUIREMENTS ENGINEERING')

h1('3.9 Phase 2: Introduction to Requirements Engineering')
body('Requirements Engineering transforms stakeholder needs from Phase 1 into a precise, verifiable specification that guides design and implementation [2]. All requirements in this phase are preliminary and subject to revision after stakeholder validation activities V-1 and V-2 have been carried out. Requirements are classified as functional (SYS-FR), non-functional (SYS-NFR), interface (SYS-INT), or data (SYS-DATA), and assigned unique identifiers. Priority uses MoSCoW notation: M = Must Have, S = Should Have, C = Could Have, W = Won\'t Have in the first prototype. Verification method abbreviations: T = Test, D = Demonstration, I = Inspection, A = Analysis.')

h1('3.10 Phase 2: System Requirements')
h2('3.10.1 Functional Requirements')
body('The 74 functional requirements are presented in five consolidated tables below. All requirement IDs, descriptions, priorities, and verification methods are preserved. The full per-requirement detail is reproduced in Appendix A for reference.')

tcap('Table 13. Functional requirements — Authentication, Service Catalogue, and Application Management')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-001','Allow any visitor to register a citizen account (full name, email (unique), password, phone).','M','T'],
    ['SYS-FR-002','Hash passwords using bcrypt. Never store or log plain-text passwords.','M','I, T'],
    ['SYS-FR-003','Authenticate registered users by verifying the submitted password against the stored hash and issuing a secure session cookie.','M','T'],
    ['SYS-FR-004','Enforce role-based access control. Roles: Citizen, Government Officer, Department Head, System Administrator. Each user holds exactly one role.','M','T'],
    ['SYS-FR-005','Allow authenticated users to log out, which invalidates the server-side session immediately.','M','T'],
    ['SYS-FR-006','Allow an authenticated user to view and update their own profile (excluding role and ID).','M','D'],
    ['SYS-FR-007','Allow a user to request a password reset via their registered email address. The reset link shall expire after 60 minutes.','S','T'],
    ['SYS-FR-008','Lock an account after five consecutive failed login attempts; require admin unlock or automatic unlock after 15 minutes.','S','T'],
    ['SYS-FR-009','Allow a System Administrator to create officer and administrator accounts, assign roles and offices, enable and disable accounts.','M','D'],
    ['SYS-FR-010','Display a service catalogue listing all available services grouped by module (name, module, brief description).','M','D'],
    ['SYS-FR-011','Display a service detail page: description, required documents, process summary, and sample fee (labelled as a sample value).','M','D'],
    ['SYS-FR-012','Allow a System Administrator to add, edit, enable, and disable services without modifying source code.','M','D'],
    ['SYS-FR-013','Allow a System Administrator to configure the required document list and sample fee for each service.','M','D'],
    ['SYS-FR-014','Allow an authenticated Citizen to initiate an application for any enabled service.','M','D'],
    ['SYS-FR-015','Allow a Citizen to save an application as a Draft. Draft applications do not enter the officer queue.','M','D'],
    ['SYS-FR-016','Upon submission, assign a unique reference number in the format APP-YYYY-NNNNNN.','M','T'],
    ['SYS-FR-017','Record a full status history for every application (previous status, new status, actor, timestamp, note).','M','T, I'],
    ['SYS-FR-018','Enforce valid status transitions only: Draft→Submitted; Submitted→Under Review; Under Review→Correction Requested | Approved | Rejected; Correction Requested→Resubmitted; Resubmitted→Under Review; Approved→Completed.','M','T'],
    ['SYS-FR-019','Allow a Citizen to view the current status and full status history of all their own applications.','M','D'],
    ['SYS-FR-020','When an Officer sets the status to Correction Requested, require a written correction reason. This reason shall be visible to the Citizen.','M','D, T'],
    ['SYS-FR-021','Allow a Citizen to edit and resubmit an application in Correction Requested status (status becomes Resubmitted).','M','D'],
    ['SYS-FR-022','Allow an Officer assigned to the relevant module to view applications in Submitted, Under Review, or Resubmitted status for their office.','M','D'],
    ['SYS-FR-023','Allow an Officer to move an application from Submitted or Resubmitted to Under Review.','M','D'],
    ['SYS-FR-024','Allow an Officer to Approve or Reject an application in Under Review status (rejection requires a written reason).','M','D'],
    ['SYS-FR-025','Allow a Department Head to perform all Officer actions and additionally reassign applications between officers in the same office.','S','D'],
    ['SYS-FR-026','Block a Citizen from approving, rejecting, or changing the status of an application beyond Draft, Submitted, and Resubmitted. Enforced at the API layer.','M','T'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table 14. Functional requirements — Four service modules')
tbl(['ID','Module','Description','Priority','Verification'],[
    # Business
    ['SYS-FR-027','Business','New Business Registration form: business name, type, owner full name, owner national ID (sample), address, contact details.','M','D'],
    ['SYS-FR-028','Business','On approval of a New Business Registration, create a sample business record with a sample registration number (BRN-YYYY-NNNNNN) and approval date.','M','D, T'],
    ['SYS-FR-029','Business','Business License Application form linked to an existing approved business registration record.','S','D'],
    ['SYS-FR-030','Business','Business License Renewal form linked to an existing license record showing the current expiry date.','S','D'],
    ['SYS-FR-031','Business','Business License Amendment form for updating specific fields of an existing license record.','C','D'],
    # Land
    ['SYS-FR-032','Land','Land Information Request form: requested parcel identifier (sample value), purpose, requester contact details.','M','D'],
    ['SYS-FR-033','Land','On approval of a Land Information Request, generate a sample land information response document containing seeded parcel data, reference number, and issuing officer.','M','D'],
    ['SYS-FR-034','Land','Land Registration application form for recording a new sample land parcel.','S','D'],
    ['SYS-FR-035','Land','Land Ownership Transfer application form linked to an existing sample parcel record.','S','D'],
    ['SYS-FR-036','Land','Property Document Request form linked to an existing sample parcel record.','C','D'],
    # Employment
    ['SYS-FR-037','Employment','Job Seeker Registration form: full name, DOB, gender, education level, skills, work experience, contact details.','M','D'],
    ['SYS-FR-038','Employment','On approval of a Job Seeker Registration, create a job seeker profile record and generate a sample card reference number (JSC-YYYY-NNNNNN). A downloadable sample profile PDF is additionally generated as a documented design decision supporting this requirement.','M','D, T'],
    ['SYS-FR-039','Employment','Job Seeker Card Issuance form linked to an approved job seeker profile.','S','D'],
    ['SYS-FR-040','Employment','Job Seeker Card Renewal form for a card nearing or past its sample expiry date.','S','D'],
    ['SYS-FR-041','Employment','Allow an officer to record updates to employment information in a job seeker profile.','C','D'],
    # Document/Certificate
    ['SYS-FR-042','Doc. & Cert.','Certificate Request form: select certificate type from a configurable list, state purpose, upload supporting documents.','M','D'],
    ['SYS-FR-043','Doc. & Cert.','On approval of a Certificate Request, generate a sample PDF certificate: certificate type, holder name, reference number, issue date, issuing officer, QR code encoding a verification URL.','M','D, T'],
    ['SYS-FR-044','Doc. & Cert.','Document verification page (public, no login required): enter reference number or scan QR code; system confirms whether the document exists.','S','D'],
    ['SYS-FR-045','Doc. & Cert.','Lost Document Replacement application form referencing the original document reference number and providing a reason.','S','D'],
],cw=[0.9,0.85,3.65,0.65,0.75])

tcap('Table 15. Functional requirements — Document upload and management')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-046','Allow a Citizen to upload documents (PDF, JPEG, JPG, PNG; max 5 MB per file) as attachments to an application.','M','T'],
    ['SYS-FR-047','Validate uploaded files for type and size on the server side. Reject non-conforming files with an informative error message.','M','T'],
    ['SYS-FR-048','Associate each uploaded file with a specific application. Display the file list to both the submitting Citizen and the reviewing Officer.','M','D'],
    ['SYS-FR-049','Allow an Officer to view or download uploaded documents during application review.','M','D'],
    ['SYS-FR-050','Allow a Citizen to replace an uploaded document on a Draft or Correction Requested application before resubmission.','M','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table 16. Functional requirements — Payment, notifications, and dashboards')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-051','For services requiring a fee, display a payment step after submission showing the service name and sample fee (labelled as a sample value).','M','D'],
    ['SYS-FR-052','On simulated payment submission, record a payment transaction (transaction ID, application reference, amount, currency ETB sample, timestamp, status COMPLETED). No real payment gateway shall be called (D3).','M','T, I'],
    ['SYS-FR-053','Generate a sample payment receipt viewable and downloadable by the Citizen after a successful simulated payment.','M','D'],
    ['SYS-FR-054','An Officer reviewing an application shall be able to see the payment status and transaction ID.','M','D'],
    ['SYS-FR-055','Provide a Tax Obligations page for authenticated Citizens showing sample tax records (seeded data). Clearly state these are sample values not connected to any official tax authority. [A-8]','M','D, I'],
    ['SYS-FR-056','Allow a Citizen to make a simulated tax payment against a sample tax obligation record. Update the obligation status to Paid (simulated).','M','D'],
    ['SYS-FR-057','The Administrator shall have a view of all simulated payment and tax payment records, filterable by date and type. A dedicated Finance or Revenue Office role is proposed only for a future real deployment [A-12, V-7] and is not part of the four-role prototype permission model.','S','D'],
    ['SYS-FR-058','Create an in-app notification for the application owner at each status transition: Submitted, Under Review, Correction Requested, Approved, Rejected, Completed.','M','T'],
    ['SYS-FR-059','Display unread notification count on citizen and officer dashboards. Allow users to mark notifications as read.','M','D'],
    ['SYS-FR-060','Create a notification for the citizen when a simulated payment is recorded.','M','T'],
    ['SYS-FR-061','If email notification is enabled, send a plain-text email at each status transition listed in SYS-FR-058. Email is optional or simulated.','S','D'],
    ['SYS-FR-062','Officer dashboard: list applications in Submitted, Under Review, and Resubmitted status for the officer\'s office, ordered by submission date ascending.','M','D'],
    ['SYS-FR-063','Officer dashboard: allow filtering by status and by service type.','M','D'],
    ['SYS-FR-064','Officer dashboard: open a single application and view applicant name, service name, reference number, submission date, status, status history, uploaded documents, form data, and payment status.','M','D'],
    ['SYS-FR-065','Officer dashboard: display a count of applications in each status for the officer\'s office.','S','D'],
    ['SYS-FR-066','Administrator dashboard: create, edit, enable, and disable user accounts; assign roles and offices.','M','D'],
    ['SYS-FR-067','Administrator dashboard: create and edit offices; assign officers to offices.','M','D'],
    ['SYS-FR-068','Administrator dashboard: add, edit, enable, and disable services; configure required document lists and sample fees.','M','D'],
    ['SYS-FR-069','Maintain an audit log (actor ID, action type, target entity type and ID, timestamp, IP address). The administrator shall be able to view and search the audit log.','M','D, I'],
    ['SYS-FR-070','Administrator dashboard: show summary statistics (applications by status, by module, by date range; total simulated payments; registered users).','S','D'],
    ['SYS-FR-071','Allow the administrator to export the audit log and application summary as a CSV file.','C','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table 17. Functional requirements — Document generation and verification')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-072','On approval of an application producing an issued document, generate a PDF (pdfkit) containing relevant data, the platform name, reference number, approval date, and a QR code linking to the verification page.','M','D, T'],
    ['SYS-FR-073','Allow the Citizen to download the generated PDF from the application detail page once the application reaches Completed status.','M','D'],
    ['SYS-FR-074','The verification page shall return a Not Found response for any reference number that does not exist in the system.','M','T'],
],cw=[0.9,4.5,0.65,0.75])

h2('3.10.2 Non-Functional Requirements')
tcap('Table 18. Non-functional requirements')
tbl(['ID','Category','Description','Priority','Verification'],[
    ['SYS-NFR-001','Performance','Return a page response within 3 seconds under a simulated load of up to 10 concurrent users on the development machine. [A-9]','M','T'],
    ['SYS-NFR-002','Performance','File upload of 5 MB PDF shall complete within 10 seconds on a local network. [A-9]','S','T'],
    ['SYS-NFR-003','Security','All HTTP communication shall use HTTPS in any deployed environment.','M','I'],
    ['SYS-NFR-004','Security','Session tokens transmitted only via HttpOnly, SameSite=Strict cookies.','M','I, T'],
    ['SYS-NFR-005','Security','Implement CSRF protection for all state-changing requests using a custom double-submit cookie pattern (a synchronised-token approach); the deprecated csurf package is not used.','M','I, T'],
    ['SYS-NFR-006','Security','Configure Helmet.js to set security-relevant HTTP headers (CSP, X-Frame-Options, X-Content-Type-Options).','M','I'],
    ['SYS-NFR-007','Security','express-rate-limit: max 10 auth endpoint requests per minute per IP.','M','T'],
    ['SYS-NFR-008','Security','All user-supplied input validated and sanitised on the server side using Zod schemas before any database operation.','M','I, T'],
    ['SYS-NFR-009','Usability','A first-time user with basic computer literacy shall complete New Business Registration without assistance in no more than 10 minutes.','S','D'],
    ['SYS-NFR-010','Usability','All pages shall be navigable using a keyboard without a mouse.','S','D'],
    ['SYS-NFR-011','Usability','All form fields shall have visible labels and descriptive error messages.','M','I, D'],
    ['SYS-NFR-012','Reliability','The system shall not lose an application record that has been successfully submitted.','M','T'],
    ['SYS-NFR-013','Availability','The prototype shall be available for demonstration on-demand during the academic evaluation period.','M','D'],
    ['SYS-NFR-014','Maintainability','Each backend module shall be in its own directory and shall not import directly from another module\'s directory.','M','I'],
    ['SYS-NFR-015','Maintainability','Adding a new service shall require only configuration data and a new module directory, not modification of shared workflow code.','S','I, A'],
    ['SYS-NFR-016','Scalability','The modular monolith shall be designed so that modules could be extracted into separate services in future without redesigning the database schema.','C','A'],
    ['SYS-NFR-017','Compatibility','Frontend renders correctly on the latest stable versions of Chrome, Firefox, and Edge. Mobile layout tested on 375 px viewport.','M','D'],
    ['SYS-NFR-018','Data integrity','All database writes involving application status transitions shall be performed in Prisma transactions with rollback on failure.','M','T, I'],
    ['SYS-NFR-019','Privacy','A citizen\'s personal data and applications shall not be visible to any other citizen. Officers see applicant data only for their office.','M','T'],
    ['SYS-NFR-020','Privacy','Uploaded document files shall be stored in a server-side directory not accessible via a guessable public URL. Authenticated API access only.','M','I, T'],
    ['SYS-NFR-021','Backup','The administrator shall be able to trigger a database dump to a local file. No automated scheduled backup is required for the prototype.','C','D'],
    ['SYS-NFR-022','Accessibility','All images and icons that convey meaning shall have descriptive alt text. Color shall not be the only means of conveying status information.','S','I'],
],cw=[0.95,1.1,3.3,0.6,0.85])

h2('3.10.3 Interface and Data Requirements')
body('Interface requirements (SYS-INT-001 to SYS-INT-010) cover the citizen web interface, officer web interface, administrator web interface, the backend REST API, the Neon PostgreSQL database interface (Prisma ORM), the server filesystem file storage interface, the simulated payment interface, the simulated notification interface, the document generation interface, and future government agency integration stubs. A key design constraint in SYS-INT-006 is that the Neon PostgreSQL database stores only relational data and file metadata (paths, names, types, sizes); uploaded document files and generated PDFs are stored on the server filesystem and served exclusively through authenticated API endpoints.')
tcap('Table 19. Interface requirements (summary)')
tbl(['ID','Interface','Description','Priority'],[
    ['SYS-INT-001','Citizen web interface','React SPA served over HTTPS with service catalogue, forms, file upload, payment, tracking, notifications.','M'],
    ['SYS-INT-002','Officer web interface','Separate React view for Officer and Department Head roles: application queue, review, action controls.','M'],
    ['SYS-INT-003','Administrator web interface','Separate React view for Administrator role: user management, service configuration, audit log, statistics.','M'],
    ['SYS-INT-004','Backend REST API','All frontend-backend communication uses a RESTful HTTP API returning JSON over HTTPS. Session cookie authentication.','M'],
    ['SYS-INT-005','Database interface (Prisma/Neon)','Backend interacts with Neon PostgreSQL exclusively through Prisma ORM. Schema changes managed through Prisma migrations.','M'],
    ['SYS-INT-006','File storage interface','Uploaded files and generated PDFs stored on the server filesystem (multer). Neon PostgreSQL stores only file path metadata. Files served only through authenticated API endpoints.','M'],
    ['SYS-INT-007','Simulated payment interface','Payment processing handled internally. No external payment gateway API is called.','M'],
    ['SYS-INT-008','Simulated notification interface','In-app notifications stored in the database, retrieved by the frontend on page load or polling.','S'],
    ['SYS-INT-009','Document generation interface','PDF documents generated server-side using pdfkit; QR codes using the qrcode library.','M'],
    ['SYS-INT-010','Future government agency interfaces','Integration with real government databases is out of scope. Seeded sample data is used. Interface points are marked in code as future stubs. [D6]','W'],
],cw=[0.9,1.5,3.5,0.6])
body('Data requirements (SYS-DATA-001 to SYS-DATA-015) define 15 main data entities. The key entities are: users, roles, offices, services, applications, status_history, app_documents, payments, tax_obligations, notifications, audit_logs, issued_documents, business_records, job_seeker_profiles, and land_records (seeded sample data). The full entity attribute list and Prisma schema are in Appendix B.')
tcap('Table 20. Data entities and requirements (summary)')
tbl(['ID','Entity','Key information','Key rule'],[
    ['SYS-DATA-001','users','id, fullName, email (unique), passwordHash, phone, roleId, officeId, isActive, timestamps','Password stored as bcrypt hash only. Email must be unique.'],
    ['SYS-DATA-002–003','roles, offices','id, name, permissions(JSON) / id, name, module, description','One role per user. One office per module.'],
    ['SYS-DATA-004','services','id, name, module, description, requiredDocs(JSON), sampleFee, currency, isActive','Configurable by Administrator without code changes.'],
    ['SYS-DATA-005–006','applications, status_history','id, referenceNumber (APP-YYYY-NNNNNN), applicantId, serviceId, formData(JSON), currentStatus / status transitions','Applications must have a status history. status_history is immutable after creation.'],
    ['SYS-DATA-007','app_documents','id, applicationId, originalName, storedName (filesystem path), mimeType, sizeBytes','Binary files on server filesystem; path stored in Neon PostgreSQL.'],
    ['SYS-DATA-008–009','payments, tax_obligations','Transaction record (simulated) / seeded sample tax data','All simulated. No real financial data stored.'],
    ['SYS-DATA-010–011','notifications, audit_logs','In-app notification records / append-only audit event records','audit_logs is append-only — no updates or deletes permitted.'],
    ['SYS-DATA-012–015','issued_documents, business_records, job_seeker_profiles, land_records','Module-specific output records / seeded sample land data','Created on approval of corresponding application types.'],
],cw=[0.9,1.3,2.5,2.1])

h1('3.11 Phase 2: Use Case Analysis')
body('The platform supports 18 use cases (UC-01 to UC-18) across five actors: Citizen (includes Business Owner and Job Seeker), Government Officer, Department Head, System Administrator, and Visitor (unauthenticated). Figure 3 shows the system use case diagram. The use case descriptions and end-to-end service scenarios are presented in Section 3.11.2.')
img(FIG3,width=Inches(6.6)); fcap('Figure 3. System Use Case Diagram')
body('The 18 use cases are: UC-01 Register Account; UC-02 Log In and Log Out; UC-03 Browse Service Catalogue; UC-04 Submit New Business Registration; UC-05 Submit Land Information Request; UC-06 Register as a Job Seeker; UC-07 Request a Certificate; UC-08 Review Application as an Officer; UC-09 Request Application Correction; UC-10 Approve or Reject an Application; UC-11 Issue Output Document; UC-12 Manage Services (Admin); UC-13 Manage Users (Admin); UC-14 View Audit Log (Admin); UC-15 Track an Application; UC-16 Verify Document (Visitor); UC-17 Make a Simulated Service Payment; UC-18 Check and Pay a Sample Tax Obligation.')

h2('3.11.1 Application Workflow and State Model')
body('Every application follows one common lifecycle regardless of service type. Figure 4 shows the state-transition diagram. Figure 5 shows the swimlane activity diagram for the main submission-to-completion flow.')
img(FIG4,width=Inches(5.6)); fcap('Figure 4. Application State-Transition Diagram')
img(FIG5,width=Inches(6.6)); fcap('Figure 5. Application Workflow Activity Diagram (swimlane)')
tcap('Table 21. Application status transitions')
tbl(['From','To','Actor','Trigger','Invalid if'],[
    ['(none)','Draft','Citizen','Citizen starts application','—'],
    ['Draft','Submitted','Citizen','Citizen clicks Submit; all required fields complete','Missing required fields or documents'],
    ['Submitted','Under Review','Officer (assigned office)','Officer opens application and takes for review','Officer not assigned to application\'s office module'],
    ['Under Review','Correction Requested','Officer','Officer clicks Request Correction and enters reason','Reason field empty'],
    ['Under Review','Approved','Officer','Officer clicks Approve','Application in different status'],
    ['Under Review','Rejected','Officer','Officer clicks Reject and enters reason','Reason field empty'],
    ['Correction Requested','Resubmitted','Citizen','Citizen edits and resubmits','—'],
    ['Resubmitted','Under Review','Officer','Officer takes for review again','—'],
    ['Approved','Completed','System (automatic)','System generates output document successfully','Document generation fails'],
    ['Any','Approved/Rejected','Citizen','—','Citizens are NEVER permitted to approve or reject — blocked at API layer'],
],cw=[1.0,1.1,1.1,1.75,1.85])

h2('3.11.2 End-to-End Service Scenarios (Four Main Prototype Services)')
body('The following scenarios describe the complete flow for each of the four first-prototype services (D11). Each scenario covers citizen actions, system responses, officer actions, successful completion, and important alternative and exception situations. The use-case IDs from Section 3.11 are referenced throughout.')

h3('Scenario 1: New Business Registration (UC-04, UC-08, UC-10, UC-11, UC-17)')
body('Purpose: A business owner registers a new business with the city administration through the platform and receives a sample business registration record.', bold=False)
body('Preconditions: The citizen is authenticated. The New Business Registration service is enabled.')
for step,actor,desc in [
    ('1','Citizen','Navigates to the Service Catalogue and selects New Business Registration. The system displays the service description, the list of required sample documents, the sample fee (labelled as a sample value), and the application form.'),
    ('2','Citizen','Fills in the form: business name, business type, owner full name, owner national ID (sample value), business address, and contact details. The citizen uploads required supporting documents (PDF or image, max 5 MB per file).'),
    ('3','Citizen','Reviews the form and clicks Submit. The system validates that all required fields are complete and all required documents have been uploaded.'),
    ('4','System','Assigns a unique reference number (APP-YYYY-NNNNNN) and sets the application status to Submitted. The citizen sees a confirmation screen with the reference number.'),
    ('5','Citizen','Is directed to the simulated payment step. The system shows the service name and sample fee (labelled as a sample value). The citizen confirms the simulated payment.'),
    ('6','System','Records the payment transaction (status: Completed, no real gateway called), generates a sample receipt, and sends an in-app notification: "Application APP-YYYY-NNNNNN has been submitted."'),
    ('7','Officer','The application appears in the Business Registration Office queue with status Submitted. The officer opens the application and reviews all submitted data, uploaded documents, and payment status. The officer clicks Take for Review. Status changes to Under Review. The citizen receives a notification.'),
    ('8','Officer','Reviews all information and finds it complete and correct. Clicks Approve. The system transitions the application to Approved.'),
    ('9','System','Generates a sample business registration record (BRN-YYYY-NNNNNN), sets the application status to Completed, sends the citizen a notification: "Your application has been approved. Download your record."'),
    ('10','Citizen','Opens the application detail page and downloads the generated PDF business registration record. The PDF contains the business details, registration number, approval date, and a QR code linking to the public verification page.'),
]:
    body(f'Step {step} ({actor}): {desc}', sb=2, sa=2)

body('Alternatives and exceptions:')
for alt in [
    'A1 (Missing required field or document): System highlights the error at step 3 and prevents submission.',
    'A2 (Invalid file type or size): System rejects the upload at step 2 with a descriptive error message.',
    'A3 (Citizen saves draft): Application saved with Draft status at any point before step 3; no reference number is assigned; the citizen can return later.',
    'A4 (Officer requests correction): At step 8, if the officer identifies a problem, the officer clicks Request Correction and enters a written reason. Status changes to Correction Requested. The citizen receives a notification with the correction reason. The citizen edits the application and resubmits (status changes to Resubmitted). The officer reviews again from step 7.',
    'A5 (Officer rejects): At step 8, the officer clicks Reject and enters a written reason. Status changes to Rejected. The citizen receives a notification with the rejection reason. The application lifecycle ends.',
    'A6 (Citizen abandons payment): Application remains in Submitted status. The citizen can return to the payment step later via My Applications.',
]:
    bul(alt)

h3('Scenario 2: Land Information Request (UC-05, UC-08, UC-10, UC-11)')
body('Purpose: A citizen requests information about a sample land parcel and receives a sample land information response document.')
body('Preconditions: The citizen is authenticated. The Land Information Request service is enabled. Sample land parcel data is seeded in the database.')
for step,actor,desc in [
    ('1','Citizen','Selects Land Information Request from the catalogue. The system displays the form and the list of required documents.'),
    ('2','Citizen','Enters the sample parcel identifier, states the purpose of the request, provides contact details, and uploads any required supporting documents.'),
    ('3','Citizen','Submits the application. The system assigns a reference number (APP-YYYY-NNNNNN) and sets status to Submitted. If a sample fee applies, the citizen completes the simulated payment.'),
    ('4','Officer (Land Administration)','The application appears in the Land Administration Office queue. The officer opens the application, reviews the parcel identifier against the seeded sample land records, and verifies the requester\'s information. The officer clicks Take for Review.'),
    ('5','Officer','Reviews the application and verifies the information is complete. Clicks Approve. The system transitions the application to Approved.'),
    ('6','System','Retrieves the sample parcel data from the land_records table. Generates a sample land information response PDF containing the parcel data, the reference number, and the issuing officer\'s name. Sets application status to Completed. Notifies the citizen.'),
    ('7','Citizen','Downloads the generated sample land information PDF. The document contains the parcel details and a QR code for verification.'),
]:
    body(f'Step {step} ({actor}): {desc}', sb=2, sa=2)
body('Alternatives and exceptions:')
for alt in [
    'A1 (Parcel identifier not found in seeded data): The system shows a warning at step 2 that the parcel is not in the sample database. The citizen may still submit; the officer will handle the discrepancy.',
    'A2 (Missing required field): System prevents submission and highlights the error.',
    'A3 (Officer requests correction): Same correction flow as Scenario 1 (A4).',
    'A4 (Officer rejects): Same rejection flow as Scenario 1 (A5).',
]:
    bul(alt)

h3('Scenario 3: Job Seeker Registration (UC-06, UC-08, UC-10, UC-11)')
body('Purpose: A citizen registers a job seeker profile with the Employment Services Office and receives a sample job seeker card reference number.')
body('Preconditions: The citizen is authenticated. The Job Seeker Registration service is enabled.')
for step,actor,desc in [
    ('1','Citizen','Selects Job Seeker Registration from the catalogue. The system displays the registration form.'),
    ('2','Citizen','Fills in personal details (full name, date of birth, gender), education level, skills, work experience summary, and contact details. Uploads required supporting documents (such as a sample ID document or educational certificate).'),
    ('3','Citizen','Submits the application. The system assigns a reference number and sets status to Submitted. No fee applies for job seeker registration (sample value). The citizen receives a Submitted notification.'),
    ('4','Officer (Employment Services)','The application appears in the Employment Services Office queue. The officer opens the application, reviews all submitted information and documents, and clicks Take for Review.'),
    ('5','Officer','Finds the information complete and correct. Clicks Approve. The system transitions the application to Approved.'),
    ('6','System','Creates a job_seeker_profiles record from the application form data. Generates a sample job seeker card reference number (JSC-YYYY-NNNNNN). Sets application status to Completed. Notifies the citizen.'),
    ('7','Citizen','Opens the application detail page and views the sample job seeker card reference number. The citizen can download the generated sample profile PDF.'),
]:
    body(f'Step {step} ({actor}): {desc}', sb=2, sa=2)
body('Alternatives and exceptions:')
for alt in [
    'A1 (Citizen already has an approved job seeker profile): The system warns that a profile already exists. The citizen may still submit; the officer handles any duplication.',
    'A2 (Missing required field): System prevents submission.',
    'A3 (Officer requests correction): Standard correction flow applies.',
]:
    bul(alt)

h3('Scenario 4: Certificate Request (UC-07, UC-08, UC-10, UC-11, UC-16, UC-17)')
body('Purpose: A citizen requests a certificate from the Document and Certificate Services Office and receives a sample PDF certificate with a QR verification code.')
body('Preconditions: The citizen is authenticated. The Certificate Request service is enabled with at least one certificate type configured.')
for step,actor,desc in [
    ('1','Citizen','Selects Certificate Request from the catalogue. The system displays the available certificate types (configurable by the administrator) and the application form.'),
    ('2','Citizen','Selects the certificate type, states the purpose of the request, and uploads any required supporting documents.'),
    ('3','Citizen','Submits the application. The system assigns a reference number. If a sample fee applies, the citizen completes the simulated payment. The citizen receives a Submitted notification.'),
    ('4','Officer (Document and Certificate Issuing Office)','The application appears in the queue. The officer opens it, reviews the certificate type, purpose, and uploaded documents, and clicks Take for Review.'),
    ('5','Officer','Finds the application complete and valid. Clicks Approve.'),
    ('6','System','Generates a sample PDF certificate using pdfkit. The certificate contains: certificate type, holder name, reference number, issue date, issuing office, and a QR code encoding the public verification URL. The PDF is stored on the server filesystem; the path and reference number are stored in the issued_documents table. Sets application status to Completed. Notifies the citizen.'),
    ('7','Citizen','Opens the application detail page and downloads the sample PDF certificate.'),
    ('8','Visitor / Third party','Navigates to the public document verification page. Enters the certificate reference number or scans the QR code. The system looks up the reference number in the issued_documents table and displays: certificate type, holder name, issue date, and issuing office. No personal data beyond the holder\'s name is shown.'),
]:
    body(f'Step {step} ({actor}): {desc}', sb=2, sa=2)
body('Alternatives and exceptions:')
for alt in [
    'A1 (Missing required documents): System prevents submission and lists missing items.',
    'A2 (Payment abandoned): Application remains Submitted; the citizen can return to pay later.',
    'A3 (Officer requests correction): Standard correction flow applies.',
    'A4 (Document generation fails): System logs the error; the application remains in Approved status with a generation-failed flag; the administrator is alerted.',
    'A5 (Invalid reference number on verification page): System returns a Not Found response.',
]:
    bul(alt)

h1('3.12 Phase 2: Requirements Prioritization, Traceability, and V&V')
h2('3.12.1 MoSCoW Prioritization')
body('Every requirement has exactly one priority level.')
tcap('Table 22. MoSCoW prioritization of system requirements')
tbl(['Priority','Requirement IDs','Rationale'],[
    ['Must Have (M)',
     'SYS-FR-001 to 006, 009–024, 026–028, 032–033, 037–038, 042–043, 046–056, 058–060, 062–064, 066–069, 072–074\nSYS-NFR-001, 003–008, 011–014, 017–020\nSYS-INT-001–007, 009\nSYS-DATA-001–015',
     'Core authentication, four first-prototype services end-to-end, common workflow, document upload, simulated payment, in-app notifications, officer and admin dashboards, PDF generation, and security controls.'],
    ['Should Have (S)',
     'SYS-FR-007, 008, 025, 029–030, 034–035, 039–040, 044–045, 057, 061, 065, 070\nSYS-NFR-002, 009, 010, 015, 022\nSYS-INT-008',
     'Password reset, brute-force lockout, department head reassignment, secondary services, document verification, lost document replacement, finance view, email simulation, officer workload counts, and accessibility.'],
    ['Could Have (C)',
     'SYS-FR-031, 036, 041, 071\nSYS-NFR-016, 021',
     'Business license amendment, property document request, employment info update, CSV export, and backup trigger.'],
    ['Won\'t Have (W)\n(first prototype)',
     'SYS-INT-010 and all real external integrations\nReal payment gateway\nReal SMS delivery\nNative mobile app\nFull tax administration module\nMulti-language support',
     'Real government and banking integrations, native mobile apps, offline mode, and a full tax module are outside the academic prototype scope (D3, D6).'],
],cw=[1.1,2.9,2.8])

h2('3.12.2 Requirements Traceability Matrix')
body('The matrix below connects all Phase 1 stakeholder needs (N-C1 to N-M3) and all approved decisions (D1–D12) to system requirements, features, priorities, verification methods, and use cases.')
tcap('Table 23. Requirements traceability matrix (D1–D12 and N-C1 to N-M3)')
tbl(['Stakeholder Need / Decision','Requirement(s)','Feature / Module','Priority','Verification','Use Case'],[
    ['N-C1','SYS-FR-001 to 006, 009','Authentication','M','T, I','UC-01, UC-02'],
    ['N-C2','SYS-FR-010, 011','Service Catalogue','M','D','UC-03'],
    ['N-C3','SYS-FR-014 to 016, 046–050','Application Mgmt, Doc Upload','M','D, T','UC-04 to 07'],
    ['N-C4','SYS-FR-051 to 053','Simulated Payment','M','D, T','UC-17'],
    ['N-C5','SYS-FR-055 to 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['N-C6','SYS-FR-017 to 019','Application Tracking','M','D','UC-15'],
    ['N-C7','SYS-FR-058 to 060','In-App Notifications','M','T, D','UC-08 to 10'],
    ['N-C8','SYS-FR-020 to 021','Correction and Resubmit','M','D, T','UC-09'],
    ['N-C9','SYS-FR-072 to 073','Document Generation','M','D, T','UC-10, UC-11'],
    ['N-C10','SYS-FR-044, 074','Document Verification','S','D, T','UC-16'],
    ['N-C11','SYS-NFR-009, 010, 011, 017','Usability, Compatibility','M/S','D','All citizen UCs'],
    ['N-C12','SYS-NFR-003 to 008, 019, 020','Security and Privacy','M','I, T','All UCs'],
    ['N-O1','SYS-FR-062, 063','Officer Dashboard','M','D','UC-08'],
    ['N-O2','SYS-FR-064','Officer Dashboard Detail','M','D','UC-08'],
    ['N-O3','SYS-FR-020, 058','Correction, Notifications','M','D, T','UC-09'],
    ['N-O4','SYS-FR-023, 024','Application Decision','M','D, T','UC-10'],
    ['N-O5','SYS-FR-072, 043','Document Generation','M','D, T','UC-11'],
    ['N-O6','SYS-FR-054','Payment Status in Review','M','D','UC-08'],
    ['N-O7','SYS-FR-065, 025','Workload and Dept Head','S','D','UC-08, UC-10'],
    ['N-A1','SYS-FR-066, 067, 009','User and Office Mgmt','M','D','UC-13'],
    ['N-A2','SYS-FR-012, 013, 068','Service Configuration','M','D','UC-12'],
    ['N-A3','SYS-FR-069','Audit Log','M','D, I','UC-14'],
    ['N-A4','SYS-FR-070','Summary Statistics','S','D','UC-14'],
    ['N-A5','SYS-NFR-012, 013, 021','Reliability, Availability, Backup','M/C','D, T','—'],
    ['N-I1','SYS-NFR-014, 015','Maintainability','M/S','I, A','—'],
    ['N-F1','SYS-FR-057','Finance View','S','D','—'],
    ['N-M1','SYS-FR-017, 069, SYS-NFR-018','Workflow, Audit, Data Integrity','M','T, I','All'],
    ['N-M2','SYS-FR-070, 071','Reports and Statistics','S/C','D','UC-14'],
    ['N-M3','SYS-NFR-015, 016','Maintainability, Scalability','S/C','A, I','—'],
    ['D1 (four modules)','SYS-FR-027 to 045','All four modules','M','D','UC-04 to 07'],
    ['D2 (tax as shared)','SYS-FR-055, 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['D3 (simulated pay)','SYS-FR-051–053, SYS-INT-007','Simulated Payment','M','I, D','UC-17'],
    ['D4 (modular monolith)','SYS-NFR-014, 015, 016, SYS-INT-004, 005','Architecture','M','I, A','—'],
    ['D5 (one service/module)','SYS-FR-028, 033, 038, 043','Four prototype services','M','D','UC-04 to 07'],
    ['D6 (simulated integrations)','SYS-INT-010, SYS-INT-007, 008','Simulated External Systems','W/S','I, D','—'],
    ['D7 (web application)','SYS-INT-001–003, SYS-NFR-017','Web Application, Compatibility','M','D','All'],
    ['D8 (IEEE citation)','Report formatting standard','Academic conventions','M','I','—'],
    ['D9 (validation plan proposed)','Section 3.4, V-1, V-2','Stakeholder Validation Plan','M','I','—'],
    ['D10 (proposed offices)','Table 4, N-O1 to N-O7','Proposed office names (unverified)','M','I','—'],
    ['D11 (prototype services)','SYS-FR-027, 032, 037, 042','Four prototype services','M','D','UC-04 to 07'],
    ['D12 (high-level ConOps)','Section 3.6, Figures 2, 5','Concept of Operations','M','I','All'],
],cw=[1.1,1.4,1.2,0.65,0.85,1.1])

h2('3.12.3 Verification and Validation Plan')
body('No testing or stakeholder validation has been carried out yet. The plan below describes the intended approach. Planned activities are marked as such.')
tcap('Table 24. Verification and validation plan')
tbl(['Requirement group','Method','Expected evidence','Status'],[
    ['Authentication (SYS-FR-001–009)','Test (T)','Vitest + Supertest tests covering registration, login, role enforcement, session expiry, brute-force lockout, and CSRF protection.','Planned'],
    ['Service Catalogue (SYS-FR-010–013)','Demonstration (D)','Walk-through showing all four modules listed, service details page with sample fee correctly labelled.','Planned'],
    ['Application Management (SYS-FR-014–026)','Test + Demonstration','Automated tests for all valid and invalid status transitions. Live walk-through from Draft to Completed.','Planned'],
    ['Module-specific forms (SYS-FR-027–045)','Demonstration (D)','Each of the four prototype services demonstrated end-to-end.','Planned'],
    ['Document upload (SYS-FR-046–050)','Test (T)','Tests confirming acceptance of valid file types and rejection of invalid types and oversized files.','Planned'],
    ['Payment and Tax (SYS-FR-051–057)','Demonstration (D)','Simulated payment walk-through generating a sample receipt. Tax obligations page with sample data label.','Planned'],
    ['Notifications (SYS-FR-058–061)','Test (T)','Database records confirm notifications are created at each defined transition.','Planned'],
    ['Officer and Admin dashboards (SYS-FR-062–074)','Demonstration (D)','Walk-through of officer queue, filtering, review actions, and admin user management.','Planned'],
    ['Security controls (SYS-NFR-003–008)','Inspection + Test','Code inspection confirming HTTPS, HttpOnly cookies, Helmet headers, rate limiting, Zod validation.','Planned'],
    ['Privacy (SYS-NFR-019, 020)','Test + Inspection','Tests confirm Citizen A cannot retrieve Citizen B\'s data. File path inspection confirms no public URL exposes uploaded files.','Planned'],
    ['Stakeholder validation (V-1, V-2)','Validation','Questionnaire and interview results compared against stakeholder needs if validation activities are carried out.','Proposed — not started'],
],cw=[1.6,1.3,2.9,0.95])
body('Requirements risks and open issues are documented in Table 25. These include unverified official government procedures and office names [V-4, V-7], incomplete stakeholder validation [V-1, V-2], file storage approach for a production environment [RI-7], and CSRF library selection [OI-3].')
tcap('Table 25. Requirements risks and open issues')
tbl(['Item','Type','Description','Response'],[
    ['RI-1','Risk','Official Adama government procedures, documents, and fees are unknown. Requirements reference sample values.','Use sample values clearly labelled. Mark requirements subject to revision after V-4 is resolved.'],
    ['RI-2','Risk','Stakeholder validation activities have not been carried out.','Requirements are preliminary. Plan a requirements review meeting after validation is completed.'],
    ['RI-3','Risk','Official office names [V-7] are unverified. Module-to-office mapping may change.','Use proposed office names as working labels. Update if official names are confirmed.'],
    ['RI-4','Constraint','Ethiopian data protection and e-service regulations have not been reviewed.','Prototype security requirements designed conservatively. Flag for legal review before any real deployment.'],
    ['RI-5','Risk','Scope growth beyond the agreed four first-prototype services may prevent completion.','Apply change control. Won\'t Have items are frozen.'],
    ['RI-6','Open issue','File storage uses the server filesystem. Neon PostgreSQL stores only file metadata. In a real deployment, cloud object storage would replace filesystem storage.','Confirm with instructor. Document clearly in deployment notes.'],
    ['RI-8','Resolved item','The csurf CSRF package is deprecated. The design adopts a custom double-submit cookie pattern (Table 30, SYS-NFR-005). Implementation follows this documented pattern.','Closed at design level; verify during Phase 6 code review.'],
],cw=[0.5,0.7,2.9,2.2])

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 3 — CONCEPTUAL DESIGN
# ─────────────────────────────────────────────────────────────────────────────
pbr()
phase_banner('PHASE 3: CONCEPTUAL DESIGN')

h1('3.13 Phase 3: Introduction to Conceptual Design')
body('Conceptual design transforms the stakeholder needs and system requirements into a feasible system concept [1][4]. It bridges Phase 2 (what the system must do) and Phase 4 (how the system is designed in detail). The approach followed: (1) define design objectives and evaluation criteria; (2) develop three realistic alternative system concepts; (3) evaluate the alternatives using a weighted decision matrix; (4) select and describe the preferred concept; (5) develop the high-level architecture, subsystem identification, conceptual data model, workflow, user interaction model, and interface design; (6) document trade-offs and risks.')

h1('3.14 Phase 3: Design Objectives and Alternative Concepts')
h2('3.14.1 Design Objectives and Evaluation Criteria')
body('Ten design criteria were defined (DC-01 to DC-10), each linked to specific requirements and weighted by importance (1 = low, 3 = high). The criteria cover functional suitability (DC-01), security and privacy (DC-02), usability (DC-03), reliability (DC-04), maintainability (DC-05), scalability and extensibility (DC-06), performance (DC-07), module integration (DC-08), implementation feasibility (DC-09), and compliance with approved decisions D1–D12 (DC-10).')

h2('3.14.2 Three Alternative System Concepts')
body('Three alternatives were developed and compared. Figure 7 shows all three alternatives side by side.')
img(FIG_ALTS, width=Inches(6.6)); fcap('Figure 7. Three Alternative System Concepts (comparison)')
body('Alternative 1 — Independent Departmental Systems: each department operates its own independent web application with its own database, authentication, and forms. Citizens must register separately on each system. This directly contradicts decisions D1 and D4, and was eliminated.')
body('Alternative 2 — Centralized Tightly Coupled Monolith: all services are implemented in one single application with no internal boundaries. All logic is tightly coupled in one codebase. Changes in one module risk breaking others. Adding a new service may require modifying core shared code. This does not satisfy SYS-NFR-014 or SYS-NFR-015.')
body('Alternative 3 — Centralized Modular Monolith Platform: all services are provided through one centralized web application with a clear internal modular structure. Four independent service module directories use shared platform services via internal function calls only. One deployment, one database, consistent citizen experience, module isolation, and full compliance with D1–D12. This is the selected concept.')

h2('3.14.3 Evaluation and Selection')
tcap('Table 26. Design objectives and evaluation criteria (with weighted alternative evaluation)')
tbl(['ID','Criterion','Weight','Alt 1','Alt 2','Alt 3'],[
    ['DC-01','Functional suitability','3','1 (3)','3 (9)','5 (15)'],
    ['DC-02','Security and privacy','3','2 (6)','3 (9)','5 (15)'],
    ['DC-03','Usability','3','1 (3)','4 (12)','5 (15)'],
    ['DC-04','Reliability','3','2 (6)','3 (9)','4 (12)'],
    ['DC-05','Maintainability','3','1 (3)','2 (6)','5 (15)'],
    ['DC-06','Scalability and extensibility','2','1 (2)','2 (4)','4 (8)'],
    ['DC-07','Performance','2','3 (6)','3 (6)','4 (8)'],
    ['DC-08','Module integration','3','1 (3)','3 (9)','5 (15)'],
    ['DC-09','Implementation feasibility','3','2 (6)','3 (9)','5 (15)'],
    ['DC-10','Compliance with D1–D12','3','1 (3)','3 (9)','5 (15)'],
    ['TOTAL','','26','41','82','133'],
],cw=[0.7,1.9,0.65,1.2,1.2,1.2])
body('Scores are shown as raw score (weighted score). Alternative 3 achieves the highest total weighted score (133 versus 82 and 41). The result is consistent with approved decision D4 and all other approved decisions. Alternative 3 is the selected concept.')

h1('3.15 Phase 3: Selected System Concept and Architecture')
body('The selected concept is a Centralized Modular Monolith E-Government Service Platform. It consists of one React frontend application, one Node.js and Express backend application, and one Neon PostgreSQL database accessed through Prisma ORM. The backend is organized into four independent service module directories and a set of shared platform services. The concept addresses all Phase 1 root causes: fragmentation (one platform, one account), limited standardization (common workflow with eight defined statuses), limited visibility (citizen tracking, officer queues, admin statistics), and heavy manual effort (digital submission, review, notifications at each step).')
img(FIG9, width=Inches(6.6)); fcap('Figure 6. High-Level System Architecture – Adama E-Gov Service Platform')
body('The architecture has four layers: (1) Presentation Layer — React SPA built with Vite and styled with Tailwind CSS, with four role-based views (Citizen Portal, Officer Dashboard, Department Head Dashboard, Administrator Dashboard); (2) Application and Business Logic Layer — Node.js and Express backend with Authentication and Authorization, Application Processing Engine, Document Management, Simulated Payment Service, Notification Service, and Audit and Reporting components; (3) Data Layer — Neon PostgreSQL accessed through Prisma ORM, plus the server filesystem for binary files (uploaded documents and generated PDFs, with only metadata stored in the database); (4) Simulated External Services — no real external APIs are called.')

h2('3.15.1 Subsystem Decomposition')
img(FIG10, width=Inches(6.2)); fcap('Figure 8. Subsystem Decomposition Diagram')
tcap('Table 27. Subsystem identification and responsibilities (summary)')
tbl(['ID','Subsystem','Purpose','Key requirements'],[
    ['SS-01','Authentication & Authorization','User identity management and access control.','SYS-FR-001–009, SYS-NFR-003–008'],
    ['SS-02','Application Processing Engine','Common application lifecycle for all four modules.','SYS-FR-014–026, SYS-NFR-018'],
    ['SS-03','Document Management','File upload, storage, PDF generation, QR codes.','SYS-FR-046–050, 072–074, SYS-INT-006, SYS-NFR-020'],
    ['SS-04','Simulated Payment Service','Simulated fee and tax payments.','SYS-FR-051–057, SYS-INT-007'],
    ['SS-05','Notification Service','In-app notifications at each status transition.','SYS-FR-058–061, SYS-INT-008'],
    ['SS-06','Audit and Reporting','Append-only audit trail and summary statistics.','SYS-FR-069, 070'],
    ['SS-07','Administrator Management','User, office, and service configuration.','SYS-FR-012, 013, 066–068'],
    ['SM-01','Business Registration and Licensing Module\n(backend/src/modules/business/)','Business-specific forms and processing logic.','SYS-FR-027–031'],
    ['SM-02','Land and Property Services Module\n(backend/src/modules/land/)','Land-related forms and processing logic.','SYS-FR-032–036'],
    ['SM-03','Employment and Job Seeker Services Module\n(backend/src/modules/employment/)','Employment-related forms and processing logic.','SYS-FR-037–041'],
    ['SM-04','Document and Certificate Services Module\n(backend/src/modules/documents/)','Certificate forms, PDF generation, QR verification.','SYS-FR-042–045, 072–074'],
],cw=[0.6,2.0,2.3,1.9])

h2('3.15.2 Conceptual Data Model')
body('The conceptual data model identifies 15 main entities. Figure 9 shows the entity-relationship diagram. The Neon PostgreSQL database stores relational data and file path metadata. The server filesystem stores binary files. The detailed Prisma schema is in Appendix B.')
img(FIG11, width=Inches(6.6)); fcap('Figure 9. Conceptual Entity-Relationship Diagram')

h2('3.15.3 User Interaction and Interface Model')
body('Figure 10 shows the role-based interaction model. Figure 11 shows the conceptual interface and integration diagram.')
img(FIG12, width=Inches(6.2)); fcap('Figure 10. Role-Based Interaction Model')
img(FIG13, width=Inches(6.2)); fcap('Figure 11. Conceptual Interface and Integration Diagram')
body('Interface boundaries: React frontend communicates with Express backend via REST API (JSON/HTTPS, session cookie authentication); backend interacts with Neon PostgreSQL via Prisma ORM with transactions; shared platform services are called by module services via internal function calls only (no cross-module direct imports); document management stores files on the server filesystem and their paths in the database; and simulated external services use internal modules and seeded data with no real external API calls.')

h2('3.15.4 Design Trade-Offs and Key Risks')
body('The principal trade-offs: centralization versus departmental independence (centralization chosen for consistent citizen experience); shared services versus module independence (balanced by module directory isolation); security versus usability (security controls retained as Must Have); performance versus implementation simplicity (3-second target achievable without a caching layer for the academic prototype); extensibility versus project time (modular structure satisfies SYS-NFR-016 without microservices). Key design risks are managed through module boundary discipline, Neon connection monitoring, and clear documentation of filesystem storage limitations (see also Table 25, RI-6).')

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 4 — PRELIMINARY DESIGN
# ─────────────────────────────────────────────────────────────────────────────
pbr()
phase_banner('PHASE 4: PRELIMINARY DESIGN')

h1('3.16 Phase 4: Introduction to Preliminary Design')
body('Preliminary design translates the selected conceptual architecture into a detailed structural plan. This phase produces the component architecture, database schema, API contracts, security design, UI wireframes, and testing plan that guide Phase 5 (Detailed Design and Development) and Phase 6 (Implementation). The approved technology stack is: React, Vite, Tailwind CSS, React Router (frontend); Node.js, Express, JavaScript (backend); Neon PostgreSQL, Prisma ORM (data); bcrypt, express-session, connect-pg-simple, helmet, cors, zod, multer, express-rate-limit, pdfkit, qrcode (libraries); Vitest, Supertest (testing).')

h1('3.17 Phase 4: Component and Module Architecture')
body('The backend follows a layered structure within each module and shared service: Routes define API endpoints and apply middleware; Controllers handle HTTP request parsing and response formatting; Services contain all business logic and call Prisma for database access; Validators define Zod schemas for request validation. The four module directories (backend/src/modules/business/, backend/src/modules/land/, backend/src/modules/employment/, backend/src/modules/documents/) contain their own routes, controllers, and services. Shared platform services are in backend/src/shared/. No module imports directly from another module\'s directory.')
body('The Application Processing Engine (backend/src/shared/applications/application.service.js) is the central service called by all four module services for lifecycle operations: createApplication, submitApplication, takeForReview, requestCorrection, approveApplication, rejectApplication, and resubmitApplication. All status transitions are enforced by a state machine function that blocks invalid transitions at the API layer.')
tcap('Table 28. Preliminary design — component responsibilities summary')
tbl(['Component','Location','Key responsibilities'],[
    ['Server entry','backend/src/server.js','Creates the HTTP server, starts listening on PORT, handles graceful shutdown.'],
    ['App configuration','backend/src/app.js','Configures all middleware (helmet, cors, rate-limit, session, CSRF, body-parser) and mounts all routers.'],
    ['Prisma singleton','backend/src/lib/prisma.js','Exports a single PrismaClient instance for use across all services. Uses Neon PostgreSQL connection pooling.'],
    ['Auth service','backend/src/shared/auth/auth.service.js','Registration, login, session management, password hashing with bcrypt, password reset.'],
    ['Application service','backend/src/shared/applications/application.service.js','All application lifecycle operations; state machine; reference number generation; notification triggers.'],
    ['Document service','backend/src/shared/documents/document.service.js','File upload (multer), validation, filesystem storage, PDF generation (pdfkit), QR code generation (qrcode).'],
    ['Payment service','backend/src/shared/payments/payment.service.js','Simulated payment recording, receipt generation, tax obligation management.'],
    ['Notification service','backend/src/shared/notifications/notification.service.js','In-app notification creation and retrieval.'],
    ['Audit service','backend/src/shared/audit/audit.service.js','Append-only audit log recording. No delete or update operations.'],
    ['Module services (×4)','backend/src/modules/<module>/','Module-specific form validation and output record creation (business_records, job_seeker_profiles, land information response, certificate PDF).'],
],cw=[1.3,2.0,3.5])

h1('3.18 Phase 4: Database Design')
body('The database is Neon PostgreSQL accessed exclusively through Prisma ORM. The schema file is prisma/schema.prisma. The 15 main Prisma models correspond to the data entities in Table 20. The full Prisma model definitions are in Appendix B. Key design decisions: all status transitions use Prisma transactions with rollback on failure (SYS-NFR-018); the audit_logs table is append-only (no UPDATE or DELETE operations in service code); all application status values use the ApplicationStatus enum (DRAFT, SUBMITTED, UNDER_REVIEW, CORRECTION_REQUESTED, RESUBMITTED, APPROVED, REJECTED, COMPLETED); binary files are stored on the server filesystem with only the file path stored in the Neon PostgreSQL database (SYS-INT-006, SYS-NFR-020).')
body('Figure 12 shows the detailed database ERD (also reproduced in full in Appendix B).')
img(FIG16, width=Inches(6.6)); fcap('Figure 12. Detailed Database Entity-Relationship Diagram (Prisma Schema)')

h1('3.19 Phase 4: API and Security Design')
h2('3.19.1 API Design')
body('All API endpoints return JSON. The API follows RESTful principles with standard HTTP status codes. All endpoints except the public registration, login, and document verification endpoints require authentication via session cookie. Role guards enforce access by role at the route level. The prototype permission model has exactly four roles (Citizen, Government Officer, Department Head, System Administrator); the proposed Finance or Revenue Office view of payment records is provisioned through the Administrator role in the prototype [A-12, V-7] and is not implemented as a fifth role.')
tcap('Table 29. API endpoint groups summary')
tbl(['Group','Method(s)','Endpoints (count)','Auth required','Role'],[
    ['Authentication','/api/auth/...','POST register, POST login, POST logout, GET me, PATCH me, POST forgot-password, POST reset-password (7 endpoints)','Partial (login/register/forgot: No; others: Yes)','Any (authenticated)'],
    ['Service Catalogue','/api/services/...','GET all services, GET service by ID (2 endpoints)','No','Public'],
    ['Applications','/api/applications/...','POST create, GET list, GET by ID, PATCH submit/resubmit/review/request-correction/approve/reject/reassign, POST documents, GET document, GET/download (13 endpoints)','Yes','Citizen, Officer/DeptHead, Admin'],
    ['Payments and Tax','/api/payments/..., /api/tax-obligations/...','POST payment, GET receipt, GET obligations, POST pay obligation (4 endpoints)','Yes','Citizen, Administrator'],
    ['Notifications','/api/notifications/...','GET notifications, PATCH mark-read (2 endpoints)','Yes','Any'],
    ['Document Verification','/api/verify/...','GET by reference number (1 endpoint)','No','Public'],
    ['Document Download','/api/documents/...','GET download (1 endpoint)','Yes','Applicant, Officer, Admin'],
    ['Officer queue','/api/officer/...','GET queue, GET workload (2 endpoints)','Yes','Officer, Dept Head'],
    ['Administration','/api/admin/...','User CRUD, office CRUD, service CRUD, audit log GET/export, statistics GET (10 endpoints)','Yes','Admin'],
],cw=[1.3,1.5,2.3,0.9,1.0])
body('The complete 42-endpoint API catalogue with request/response formats is in Appendix C.')

h2('3.19.2 Security Design')
body('Figure 13 shows the security middleware chain. Every request passes through helmet, cors, express-rate-limit (on auth routes), express-session (session validation), CSRF check (on state-changing routes), authentication guard (is logged in?), role guard (correct role?), and Zod validator (valid input?) before reaching the route handler.')
img(FIG17, width=Inches(6.2)); fcap('Figure 13. Security Middleware Chain (Request Processing Order)')
tcap('Table 30. Security controls design')
tbl(['Control','Library/Mechanism','Key configuration','Requirement'],[
    ['HTTPS in production','Node.js HTTPS server or reverse proxy','cookie: { httpOnly: true, secure: true (production), sameSite: "strict", maxAge: 24h }','SYS-NFR-003'],
    ['Secure session cookies','express-session + connect-pg-simple','Sessions stored in Neon PostgreSQL sessions table.','SYS-NFR-004'],
    ['CSRF protection','Custom double-submit cookie pattern (csurf deprecated)','CSRF token validated from X-CSRF-Token header on all POST/PATCH/DELETE routes.','SYS-NFR-005'],
    ['Security HTTP headers','helmet v7+','app.use(helmet()) with explicit CSP, X-Frame-Options: DENY, X-Content-Type-Options: nosniff.','SYS-NFR-006'],
    ['Rate limiting','express-rate-limit','Auth routes: windowMs: 60000, max: 10. Applied before session middleware.','SYS-NFR-007'],
    ['Input validation','zod','Each route defines a Zod schema. validateRequest(schema) middleware called before any database operation.','SYS-NFR-008'],
    ['Password hashing','bcrypt','bcrypt.hash(password, 12) on registration. bcrypt.compare on login.','SYS-FR-002'],
    ['Role-based access','Custom middleware','requireAuth + requireRole(...roles) applied at route level.','SYS-FR-004'],
    ['File access control','Authenticated API endpoints only','Files served only through /api/documents/:id/download after auth/role check. No public file URL.','SYS-NFR-020'],
    ['Data isolation','Prisma query filtering','Citizen queries include WHERE applicantId = userId. Officer queries include WHERE service.officeId = officerOfficeId.','SYS-NFR-019'],
    ['Audit logging','Custom audit.service.js','logAction called after every significant state change. audit_logs is append-only.','SYS-FR-069'],
],cw=[1.4,1.5,2.5,0.9])

h1('3.20 Phase 4: User Interface Design')
body('Figure 14 shows wireframe layouts for all three dashboard types. All UI is styled with Tailwind CSS. Final visual design and styling are implemented during Phase 6.')
img(FIG18, width=Inches(6.6)); fcap('Figure 14. User Interface Wireframe Layouts (Citizen Portal, Officer Dashboard, Admin Dashboard)')
body('The Citizen Portal provides: service catalogue, application forms with dynamic fields, file upload, simulated payment step, My Applications tracking table, application detail with timeline, and Tax Obligations page. The Officer Dashboard provides: application queue with status badges and filters, application review detail with documents, and an action panel with Take for Review, Request Correction, Approve, and Reject controls. The Department Head Dashboard extends the Officer Dashboard with a workload summary and reassignment capability. The Administrator Dashboard provides: user management, office management, service configuration, audit log search, summary statistics, and CSV export.')

h1('3.21 Phase 4: Testing Design')
body('Figure 15 shows the testing strategy. The testing pyramid shows the target distribution: approximately 60% unit tests (Vitest), 30% integration tests (Vitest + Supertest), and 10% system-level and E2E tests (manual walk-through). All testing activities are planned and not yet executed.')
img(FIG19, width=Inches(5.6)); fcap('Figure 15. Testing Strategy — Test Pyramid')
body('Testing tools: Vitest (unit and integration test runner); Supertest (HTTP integration testing against the Express app without starting a network server); a separate test database configured using a TEST_DATABASE_URL environment variable with Prisma migrations applied before each test run; and manual browser-based testing for E2E and usability tests.')
body('Twenty representative planned test cases are defined (Appendix D). Key areas covered: password hashing (TC-01); registration (TC-02, TC-03); login and session cookies (TC-04, TC-05); role guard enforcement (TC-06); valid and invalid status transitions (TC-07, TC-08); citizen data isolation (TC-09); file upload validation (TC-10, TC-11); simulated payment recording (TC-12); approval and PDF generation (TC-13); transaction rollback on failure (TC-14); rate limiting (TC-15); audit logging (TC-16); document verification (TC-17, TC-18); full workflow walk-through (TC-19); and usability (TC-20).')
tcap('Table 31. Phase 5 and Phase 6 open items')
tbl(['Item','Description','Resolution required before'],[
    ['OI-1','Official Adama government office names [V-7] remain unverified.','Final deployment or official submission.'],
    ['OI-2','Neon PostgreSQL free-tier connection limits may be reached during development.','Start of Phase 6 implementation.'],
    ['OI-3 (resolved by design)','CSRF approach: the deprecated csurf package is rejected. The design adopts the custom double-submit cookie pattern documented in Table 30 and SYS-NFR-005. No further library selection is required.','Closed at design level — verify correct implementation during Phase 6 code review.'],
    ['OI-4','QR code verification URL will not resolve outside localhost environment during development.','Prototype demonstration setup.'],
    ['OI-5','Stakeholder validation activities V-1 and V-2 have not been carried out.','Academic review cycle.'],
    ['OI-6','Instructor name, official course year, and final document template must be confirmed [V-8].','Final academic submission.'],
],cw=[0.5,2.9,2.4])

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 5 — DETAILED DESIGN AND DEVELOPMENT
# ─────────────────────────────────────────────────────────────────────────────
pbr()
phase_banner('PHASE 5: DETAILED DESIGN AND DEVELOPMENT')

h1('3.22 Phase 5: Introduction')
body('Phase 5 finalizes all design artefacts to a level of detail sufficient to begin implementation without further design ambiguity. It corresponds to the Detailed Design and Development phase in the instructor\'s framework. The principal outputs of Phase 5 are: finalized component-level designs for each subsystem and module; the finalized Prisma schema (Appendix B); the complete API specification (Appendix C); the finalized security design; the implementation plan covering the order of module development and integration; and the final test plan (Appendix D).')
body('Phase 5 does not include prototype coding. Implementation is the subject of Phase 6.')
body('Finalized design decisions in this phase — not requiring further confirmation: the modular monolith component architecture; the eight-state application state machine and its valid transitions; the APP/BRN/JSC reference numbering scheme; the complete Prisma schema in Appendix B; the API catalogue in Appendix C; the security design in Table 30, including the custom double-submit cookie CSRF pattern; and the module output set, including the job seeker sample profile PDF as a documented design decision supporting SYS-FR-038.')
body('Items from Phase 5 that remain pending confirmation and are tracked in Table 31: possible Neon PostgreSQL free-tier connection limits during development [OI-2]; QR verification URL reachability outside localhost [OI-4]; the unexecuted stakeholder validation activities V-1 and V-2 [OI-5]; and instructor name, course year, and final document template [OI-6, V-8]. Office names [V-7] and official procedures and fees [V-4] remain unverified assumptions throughout.')

h1('3.23 Phase 5: Finalized Component Designs')
h2('3.23.1 Application Processing Engine — Finalized Design')
body('The Application Processing Engine enforces the state machine at the service layer before any database write. The validateTransition(currentStatus, newStatus, actorRole) function returns an error if the requested transition is not in the valid transition set defined in SYS-FR-018. The function is called at the beginning of each transition operation (submitApplication, takeForReview, requestCorrection, approveApplication, rejectApplication, resubmitApplication). Citizens are blocked from Approve and Reject transitions at this layer, satisfying SYS-FR-026.')
body('All transition operations that change application status are wrapped in a Prisma transaction. The transaction writes: the status update to the applications table; the status_history entry; and the notification trigger call (outside the transaction if the notification system is non-critical). If the transaction fails, the entire operation is rolled back and no partial state change is persisted, satisfying SYS-NFR-018 and SYS-NFR-012.')

h2('3.23.2 Module Output Generation — Finalized Design')
body('Each module service implements an output generation function called by the Application Processing Engine on approval:')
for mod,fn,output in [
    ('Business','createBusinessRecord(applicationId)','Creates a business_records row; generates sample registration number BRN-YYYY-NNNNNN; returns the record.'),
    ('Land','prepareLandInfoResponse(applicationId)','Retrieves seeded parcel data from land_records; generates a sample land information PDF; returns the PDF path.'),
    ('Employment','createJobSeekerProfile(applicationId)','Creates a job_seeker_profiles row; generates the sample card reference JSC-YYYY-NNNNNN; additionally generates a downloadable sample job seeker profile PDF (a documented design decision supporting SYS-FR-038); returns the profile and PDF path.'),
    ('Document and Certificate','generateCertificatePDF(applicationId, certificateType)','Generates sample PDF certificate using pdfkit with holder name, reference number, issue date, issuing office, and QR code value; stores PDF in GENERATED_DOCS_DIR; creates issued_documents row; returns the PDF path.'),
]:
    body(f'{mod} — {fn}: {output}', sb=2, sa=2)

h2('3.23.3 Reference Number Generation — Finalized Design')
body('Reference numbers use the format APP-YYYY-NNNNNN where YYYY is the four-digit year and NNNNNN is a zero-padded sequential number resetting each year. The sequence is maintained in the database to prevent race conditions under concurrent submissions. Business registration records use BRN-YYYY-NNNNNN. Job seeker card references use JSC-YYYY-NNNNNN. All reference number generation is performed within Prisma transactions.')

h2('3.23.4 Seed Data — Finalized Design')
body('The database seed file (backend/prisma/seed.js) populates: one Administrator account; four Officer accounts (one per module office); four offices; four roles (Citizen, Officer, Department Head, Administrator); sample services (at least one enabled per module with sample fee and required document list); sample land_records (3–5 sample land parcels); sample tax_obligations (2–3 per seeded citizen account); and one sample Citizen account for testing. All seed data is clearly labelled as sample data and contains no real personal, business, land, or tax records.')

h1('3.24 Phase 5: Implementation Plan')
body('The implementation order for Phase 6 follows the MoSCoW priority and the dependency structure of the platform. The numbering below is the build order for the implementation team, not the runtime sequence: at runtime, the simulated payment step occurs immediately after application submission within each service workflow, as described in the four scenarios in Section 3.11.2; the build order places shared services first so that every module is implemented against already-verified platform services:')
for step,task in enumerate([
    'Set up the project repository structure: frontend/ and backend/ directories, Prisma schema, environment variable configuration (.env.example), and Neon PostgreSQL connection.',
    'Implement database schema: run prisma migrate dev to create all tables. Run the seed file.',
    'Implement shared platform services: Authentication (SS-01), Application Processing Engine (SS-02), Audit and Reporting (SS-06), Notification Service (SS-05).',
    'Implement the common API routes: auth, applications, notifications, verify (public), documents (download).',
    'Implement Module 1: Business Registration and Licensing (SM-01) — New Business Registration end-to-end (priority D11).',
    'Implement Module 4: Document and Certificate Services (SM-04) — Certificate Request end-to-end (priority D11), including pdfkit and qrcode integration.',
    'Implement Module 2: Land and Property Services (SM-02) — Land Information Request end-to-end (priority D11).',
    'Implement Module 3: Employment and Job Seeker Services (SM-03) — Job Seeker Registration end-to-end (priority D11).',
    'Implement the Simulated Payment Service (SS-04): service fee payment and tax obligation payment.',
    'Implement the Document Management Service (SS-03): file upload (multer), validation, filesystem storage, authenticated download.',
    'Implement the Administrator Management Service (SS-07) and all admin API routes.',
    'Implement the React frontend: routing structure, Citizen Portal, Officer Dashboard, Administrator Dashboard.',
    'Integration: connect frontend to backend for all four D11 services. Test full end-to-end flow manually.',
    'Run the planned test suite (Appendix D). Record results. Update the report with actual test outcomes.',
    'Implement Should Have requirements where time and resources permit.',
],1):
    body(f'{step}. {task}', sb=2, sa=2)

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 6 — IMPLEMENTATION (SAMPLE PROTOTYPE)
# ─────────────────────────────────────────────────────────────────────────────
pbr()
phase_banner('PHASE 6: IMPLEMENTATION (CONSTRUCTION/PRODUCTION) — SAMPLE PROTOTYPE')
body('Note: This phase corresponds to the instructor\'s second "Phase 5: Implementation (Construction/Production) — Sample Prototype." It has been numbered Phase 6 in this report to maintain a clear distinction from Phase 5: Detailed Design and Development. The instructor\'s original wording and intent are preserved.', italic=True)

h1('3.25 Phase 6: Prototype Overview')
body('The sample prototype demonstrates a centralized, modular, web-based E-Government Service Platform for Adama city. It is a connected working system — not a set of separate demonstration forms — built on the approved technology stack and implementing the four D11 services as complete end-to-end flows: citizen submission, simulated payment, officer review and approval, output document generation, and citizen download.')
body('Status: The prototype is planned and designed. The design artefacts — Prisma schema (Appendix B), API specification (Appendix C), test cases (Appendix D), UI wireframes (Section 3.20), and implementation plan (Section 3.24) — are complete. Actual implementation, testing results, and screenshots will be added to this section after the prototype is built and verified. No implementation evidence is claimed here that has not yet been produced.')

h1('3.26 Phase 6: Planned Prototype Structure')
body('The prototype will consist of:')
for item in [
    'One React frontend application (frontend/) with Vite build, Tailwind CSS styling, and react-router-dom routing.',
    'One Node.js and Express backend application (backend/) with the layered router-controller-service architecture described in Phase 4.',
    'One Neon PostgreSQL cloud database with all 15 Prisma models, seeded with sample data.',
    'Four service module directories (backend/src/modules/business/, land/, employment/, documents/) each implementing their D11 service end-to-end.',
    'Seven shared platform service files (authentication, application processing engine, document management, payment, notifications, audit, admin).',
    'Server filesystem directories for uploaded files (UPLOAD_DIR) and generated PDF documents (GENERATED_DOCS_DIR).',
]:
    bul(item)

h1('3.27 Phase 6: Planned Prototype Functionality')
body('The following functionality is planned for the first prototype release. Each item corresponds to Must Have requirements. Items marked [D11] are the four first prototype services.')
for item in [
    'User registration and secure login for all three roles (Citizen, Officer, System Administrator).',
    'Service catalogue displaying all four modules with at least one enabled service per module.',
    '[D11] New Business Registration: complete end-to-end flow from citizen submission through officer review and approval to business registration record generation and PDF download.',
    '[D11] Land Information Request: complete end-to-end flow from citizen submission through officer review and approval to sample land information PDF generation and download.',
    '[D11] Job Seeker Registration: complete end-to-end flow from citizen submission through officer review and approval to job seeker profile record creation, sample card reference issuance, and downloadable sample profile PDF.',
    '[D11] Certificate Request: complete end-to-end flow from citizen submission through officer review and approval to sample PDF certificate generation with QR code, download, and public verification.',
    'Simulated service fee payment with receipt generation.',
    'Tax Obligations page with seeded sample data and simulated payment.',
    'In-app notifications at all defined status transitions.',
    'Correction request and resubmission flow for all four D11 services.',
    'Officer dashboard with application queue, filters, review detail, and action panel.',
    'Administrator dashboard with user management, service configuration, and audit log.',
    'Public document verification page by reference number or QR code.',
]:
    bul(item)

h1('3.28 Phase 6: Implementation Evidence Placeholder')
body('[TO BE COMPLETED AFTER PROTOTYPE IMPLEMENTATION AND VERIFICATION]', italic=True)
body('This section will be updated with the following content once the prototype has been built, run, and verified:')
for item in [
    'Screenshots of the citizen portal, officer dashboard, and administrator dashboard.',
    'Sample output: a generated PDF certificate with QR code and the corresponding verification page result.',
    'Sample output: a generated PDF business registration record.',
    'Sample output: a generated sample land information response document.',
    'Sample output: a generated job seeker profile PDF.',
    'Actual test results for the planned test cases in Appendix D (pass/fail status, any failures and their resolution).',
    'Actual performance measurement results (response time under 10-concurrent-user simulated load).',
    'Any deviations from the planned design and their justification.',
]:
    bul(item)
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 4 — INTEGRATION, TESTING, AND EVALUATION
# ═════════════════════════════════════════════════════════════════════════════
h1('4. Integration, Testing, and Evaluation')
body('This section describes the planned integration, testing, and evaluation activities for the Adama E-Government Service Platform prototype. No results are reported here because the prototype has not yet been implemented and tested. All activities are planned and will be executed during and after Phase 6.')

h2('4.1 Integration Strategy')
body('Integration follows the implementation order defined in Section 3.24. The strategy is bottom-up: shared services are implemented and tested first; module services are integrated one at a time against the shared services; the frontend is connected to the backend module by module for the four D11 services. This minimizes integration failures by ensuring each layer is verified before the next is added.')
body('Integration points that require verification: (1) React frontend to Express REST API (session cookie authentication, CSRF token handling); (2) Express backend to Neon PostgreSQL via Prisma (connection pooling, transaction handling); (3) Module services to Application Processing Engine (state machine transitions, audit logging); (4) Document Management Service to pdfkit and qrcode (PDF generation with correct content and valid QR code value); (5) Simulated Payment Service to application lifecycle (payment status reflected in officer review).')

h2('4.2 Testing Plan Summary')
body('The testing strategy (Figure 15, Section 3.21) uses three levels. Unit tests (Vitest) cover individual service functions and validators in isolation. Integration tests (Vitest + Supertest) cover API endpoints, status transitions, authentication, and database operations against a dedicated test database. System-level tests (manual walk-through) cover the complete end-to-end flow for each of the four D11 services.')
body('The 20 planned test cases (Appendix D) include authentication, registration, role enforcement, status transition validity, data isolation, file upload, payment, PDF generation, transaction rollback, rate limiting, audit logging, document verification, full workflow, and usability. These will be executed during Phase 6 implementation and the results will be recorded.')

h2('4.3 Evaluation Criteria')
body('The prototype will be evaluated against the following criteria:')
tcap('Table 32. Integration and testing summary')
tbl(['Criterion','Measurement approach','Target','Status'],[
    ['All four D11 services complete end-to-end','Manual walk-through for each service','All four services complete without blocking errors','Planned'],
    ['All Must Have functional requirements met','Demonstration and inspection of each SYS-FR-M item','All Must Have items pass','Planned'],
    ['All Must Have non-functional requirements met','Automated tests and inspection','SYS-NFR-001 to 020 (M items) pass','Planned'],
    ['Application status transitions enforced','Automated test: invalid transitions return 400/403','All invalid transitions blocked','Planned'],
    ['Citizen data isolation','Automated test: Citizen A cannot access Citizen B\'s application','403 or 404 returned for unauthorized access','Planned'],
    ['PDF generation and QR verification','Manual test: download PDF, scan QR code, verify','PDF downloads; QR code links to correct verification URL','Planned'],
    ['Security controls in place','Code inspection: Helmet headers, HttpOnly cookies, Zod validation, rate limiting','All controls confirmed present','Planned'],
    ['Response time','Time measurement under 10-concurrent-user simulated load','Under 3 seconds for page requests','Planned'],
    ['Usability','Timed task scenario: first-time user completes New Business Registration','Under 10 minutes without assistance','Planned'],
],cw=[2.0,2.0,1.6,0.8])
body('[Actual test results to be inserted here after prototype verification.]', italic=True)

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 5 — OPERATION, SUPPORT, AND FRACAS
# ═════════════════════════════════════════════════════════════════════════════
h1('5. Operation, Support, and FRACAS')
h2('5.1 Operational Concept')
body('The Adama E-Government Service Platform prototype is designed for demonstration and academic evaluation in a controlled environment. All data used in the prototype is sample data. No real personal, business, land, or tax records are used. The operational environment is a standard web browser on a computer or mobile phone. No special client-side software is required beyond the browser.')
body('In a future real deployment, the platform would be operated by the Adama city administration IT department (proposed, subject to verification [A-1, V-7]). The recommended deployment approach for a production system would use a cloud-hosted Node.js application server, Neon PostgreSQL or an equivalent managed PostgreSQL service, a cloud object storage service (replacing the prototype filesystem storage), HTTPS enforced through a reverse proxy, and automated session and log backup.')

h2('5.2 Deployment Guide (Prototype)')
body('The prototype is deployed as follows:')
for step,desc in [
    ('1. Prerequisites','Node.js (v18 or later), npm, a Neon PostgreSQL account with a project and database URL, Git.'),
    ('2. Clone the repository','Clone the project repository. Install backend dependencies (npm install in backend/). Install frontend dependencies (npm install in frontend/).'),
    ('3. Environment configuration','Copy backend/.env.example to backend/.env. Set DATABASE_URL to the Neon PostgreSQL connection string. Set SESSION_SECRET to a strong random string. Set UPLOAD_DIR and GENERATED_DOCS_DIR to writable server filesystem paths. Set PORT (default 5000).'),
    ('4. Database setup','Run npx prisma migrate dev --name init in the backend/ directory to create all tables. Run npx prisma db seed to populate sample data.'),
    ('5. Start the backend','Run npm start (or npm run dev for development with hot reload) in the backend/ directory.'),
    ('6. Start the frontend','Run npm run dev in the frontend/ directory. The frontend development server proxies API requests to the backend.'),
    ('7. Access the prototype','Open http://localhost:5173 in a web browser. Use the seeded administrator account (admin@example.com) and the seeded citizen account (citizen@example.com) with their sample passwords.'),
]:
    body(f'Step {step}: {desc}', sb=2, sa=2)

h2('5.3 Support Procedures')
body('The following support procedures apply to the prototype:')
for item in [
    'Error logging: the backend logs errors to the console in development. In a production environment, errors should be directed to a structured logging service.',
    'Database backup: the administrator can trigger a manual PostgreSQL dump using the pg_dump utility. For the prototype, automated scheduled backup is not required [SYS-NFR-021].',
    'Session management: sessions are stored in the Neon PostgreSQL database via connect-pg-simple. Expired sessions are automatically cleaned up by the session store.',
    'User account management: the System Administrator account can disable user accounts, reset passwords, and reassign roles through the administrator dashboard.',
    'File storage maintenance: uploaded files and generated PDFs are stored in the UPLOAD_DIR and GENERATED_DOCS_DIR directories. These directories should be included in any backup procedure.',
]:
    bul(item)

h2('5.4 FRACAS Plan')
body('FRACAS stands for Failure Reporting, Analysis, and Corrective Action System. For the academic prototype, a simplified FRACAS approach is used. Any failure identified during testing or demonstration is recorded with the following information: failure ID, date, description, affected component, severity (Critical = prevents core functionality; Major = significantly degrades functionality; Minor = cosmetic or low-impact), root cause analysis, and corrective action taken.')
tcap('Table 33. FRACAS event categories')
tbl(['Category','Definition','Example','Response priority'],[
    ['Critical','Failure prevents a core Must Have requirement from being met.','Application submission returns a 500 error; status transition not enforced; PDF generation fails for all applications.','Immediate — must be resolved before prototype demonstration.'],
    ['Major','Failure significantly degrades a Must Have requirement.','Notifications not delivered for one transition type; payment receipt not generated; role guard missing on one endpoint.','High — resolve before prototype demonstration where possible.'],
    ['Minor','Cosmetic, usability, or Could Have/Should Have requirement issue.','Incorrect table caption; wrong colour on status badge; CSV export fails.','Normal — resolve in next iteration.'],
    ['Open issue','Known design limitation or unresolved item.','CSRF library not yet selected; filesystem storage not suitable for production; office names unverified.','Document in Table 31. Resolve before next phase or final submission.'],
],cw=[1.0,1.6,2.1,1.6])
body('After the prototype is implemented, all failures identified during testing (Appendix D) will be recorded in the FRACAS log and their corrective actions documented. This section will be updated with the actual FRACAS log after Phase 6 testing is complete.')

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 6 — RETIREMENT AND EVOLUTION PLANNING
# ═════════════════════════════════════════════════════════════════════════════
h1('6. Retirement and Evolution Planning')
h2('6.1 Evolution Roadmap')
body('The current prototype is a first-release academic demonstration. It is designed from the outset to be extensible (decisions D4, D5; requirements SYS-NFR-015, SYS-NFR-016). The following evolution path is proposed for future development beyond the academic prototype:')
tcap('Table 34. Evolution roadmap')
tbl(['Stage','Activities','Dependencies'],[
    ['Stage 1: Complete remaining module services',
     'Implement the Should Have and Could Have services within each module: Business License Application, Renewal, and Amendment; Land Registration, Ownership Transfer, Property Document Request; Job Seeker Card Issuance and Renewal; Document Verification and Lost Document Replacement.',
     'Phase 6 prototype complete; Must Have requirements verified.'],
    ['Stage 2: Stakeholder validation and requirement revision',
     'Carry out the proposed validation activities (V-1, V-2): questionnaires with citizens and business owners; semi-structured interviews with government officers and department heads. Revise requirements and form designs based on findings. Verify official Adama government procedures, fees, and office names (V-4, V-7).',
     'Access to stakeholders and official sources.'],
    ['Stage 3: Real integration stubs',
     'Replace the simulated payment module with a real payment gateway integration (bank transfer or mobile payment). Replace seeded government database records with real integration stubs (identity authority, land records). These are marked as future stubs in the code (SYS-INT-010).',
     'Official government API or integration agreements; legal review of data protection rules [V-3].'],
    ['Stage 4: Production hardening',
     'Replace server filesystem storage with cloud object storage. Add automated backup and monitoring. Implement real email and SMS notifications. Add multi-language support (Amharic, Oromo) if required [A-7]. Conduct full security audit and penetration testing.',
     'Deployment environment confirmed; legal and regulatory review complete.'],
    ['Stage 5: Additional modules and services',
     'Add new service modules as required by the city administration. Each new module requires only a new directory and configuration data (SYS-NFR-015). No shared workflow code needs to be changed.',
     'Stage 2 validation complete; new service requirements defined.'],
],cw=[1.3,2.8,1.7])

h2('6.2 Retirement Considerations')
body('When the prototype is superseded by a production system or when the academic project ends, the following retirement activities apply:')
for item in [
    'All sample and test data in the Neon PostgreSQL database must be deleted. No real personal data was stored, so no data destruction procedure for personal data is required beyond deleting the sample records.',
    'All uploaded files and generated PDF documents in the server filesystem directories must be deleted.',
    'The Neon PostgreSQL project may be archived or deleted.',
    'The project repository should be archived with documentation of the final prototype state.',
    'The report and design artefacts should be preserved as academic records.',
    'If the system is later transitioned to a real production deployment, a formal data migration plan must be developed to transfer any real data from the production system to the new platform.',
]:
    bul(item)
body('Because the prototype uses sample data only, the retirement procedure is straightforward. A production system would require a formal data retention and disposal policy compliant with applicable Ethiopian data protection regulations [V-3].')

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 7 — SYSTEMS ENGINEERING MANAGEMENT
# ═════════════════════════════════════════════════════════════════════════════
h1('7. Systems Engineering Management')
h2('7.1 Team Organization')
body('The project team consists of 13 students from the Department of Software Engineering, Adama Science and Technology University. The project is conducted as a team assignment for the Introduction to Systems Engineering course. All team members contribute to all phases of the Systems Engineering life cycle.')
tcap('Table 35. Systems Engineering management plan')
tbl(['Area','Plan'],[
    ['Team structure','13-member student team. All members contribute to requirements, design, and implementation. Specialization by module for Phase 6 implementation is recommended.'],
    ['Communication','Weekly team meetings. Document sharing through the project repository. Issues and decisions recorded in the project repository issue tracker.'],
    ['Version control','Single Git repository with two top-level directories: frontend/ and backend/. All changes committed with descriptive messages. Feature branches used for each major implementation task; merged to main on completion and review.'],
    ['Document control','The master report is the primary controlled document. Each major revision is saved under a new filename. The document version is recorded in the cover page document status field. Changes to approved decisions (D1–D12) require team consensus and an update to Table 1.'],
    ['Risk management','Risks identified in Table 12 (preliminary risks) and Table 25 (requirements risks) are monitored throughout the project. If a risk materializes, it is recorded in the FRACAS log (Section 5.4) and a corrective action is defined.'],
    ['Scope control','The MoSCoW prioritization (Table 22) is the scope control mechanism. Must Have requirements are fixed. Any change to the Must Have scope requires team consensus and an explanation in the report. Won\'t Have items are frozen for the first prototype.'],
    ['Quality assurance','All report sections are reviewed by at least one team member before submission. All design decisions reference specific stakeholder needs or approved decisions. All requirements are testable and have a designated verification method.'],
    ['Schedule','The project follows the academic period schedule [V-6]. Phases 1–4 and the restructured report are the first deliverable. Phases 5–6 (implementation and testing) follow after review and approval. The remaining sections (Integration, Testing, Operation, Retirement, SE Management, Conclusion) are updated progressively.'],
],cw=[1.5,5.3])

h2('7.2 Documentation Management')
body('The following documents are produced and maintained throughout the project:')
for doc_name,desc in [
    ('Systems Engineering Project Report (this document)','The master combined report containing all phases, sections, and appendices. Saved as Adama_EGov_Platform_Restructured_Master_Report.docx. Previous versions are preserved under their original filenames.'),
    ('Project repository','The Git repository containing all source code (frontend/ and backend/), Prisma schema (prisma/schema.prisma), seed file (prisma/seed.js), environment configuration example (backend/.env.example), and README files for setup instructions.'),
    ('Prisma schema','backend/prisma/schema.prisma — the definitive database schema. Reproduced in Appendix B.'),
    ('API specification','Appendix C — the definitive API endpoint catalogue.'),
    ('Test plan','Appendix D — the planned test cases. Updated with actual results after Phase 6 testing.'),
]:
    bul(f'{doc_name}: {desc}')

# ═════════════════════════════════════════════════════════════════════════════
# SECTION 8 — CONCLUSION
# ═════════════════════════════════════════════════════════════════════════════
h1('8. Conclusion')
body('This report has applied the Systems Engineering life cycle to the design of a Centralized E-Government Service Platform for Adama city, Ethiopia. The report covers all eight sections of the instructor\'s framework: Introduction, Project Purpose and Scope, the SE Life Cycle Framework (Phases 1–6), Integration and Testing, Operation and FRACAS, Retirement and Evolution Planning, SE Management, and this Conclusion.')
body('Phase 1 established the stakeholder landscape, defined the problem in qualitative terms, proposed a validation plan, documented the stakeholder needs register (N-C1 to N-M3), outlined the high-level concept of operations, and set out the system scope, assumptions (A-1 to A-14), verification items (V-1 to V-9), constraints, and risks. All twelve approved decisions (D1–D12) were confirmed and applied throughout the report.')
body('Phase 2 derived 74 functional requirements (SYS-FR-001 to SYS-FR-074), 22 non-functional requirements (SYS-NFR-001 to SYS-NFR-022), 10 interface requirements (SYS-INT-001 to SYS-INT-010), and 15 data requirements (SYS-DATA-001 to SYS-DATA-015). The requirements are presented with identifiers, descriptions, MoSCoW priorities, and verification methods. The traceability matrix connects all requirements to stakeholder needs and approved decisions. Eighteen use cases describe the platform\'s functionality. Four detailed end-to-end service scenarios (Sections 3.11.2) describe the complete flow for each of the four first-prototype services.')
body('Phase 3 evaluated three alternative system concepts against ten design criteria in a weighted decision matrix. The Centralized Modular Monolith Platform (Alternative 3) was selected with a total weighted score of 133 versus 82 and 41 for the other alternatives. The selected concept is fully consistent with approved decision D4 and all other approved decisions.')
body('Phase 4 produced the preliminary design: component architecture, Prisma database schema (Appendix B), API specification (Appendix C), security design, UI wireframes, and testing plan (Appendix D). The database design uses Neon PostgreSQL with Prisma ORM. File storage uses the server filesystem with only metadata stored in the database, served through authenticated API endpoints only.')
body('Phase 5 finalized all design artefacts: the Application Processing Engine design, module output generation functions, reference number generation, seed data specification, and the implementation plan in a defined order that ensures progressive integration of the four D11 services.')
body('Phase 6 describes the planned sample prototype. The design artefacts are complete. Actual prototype implementation, test results, and screenshots will be added to Section 3.28 and Appendix D after the prototype is built and verified. The prototype will demonstrate a connected working system implementing the four D11 services — New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request — not four isolated forms.')
body('The principal limitations of the current work are: stakeholder validation activities V-1 and V-2 have not been carried out; no real government procedures, fees, or office names are used; external integrations are simulated; and the prototype implementation has not yet been executed. These limitations are clearly documented throughout the report and do not affect the academic validity of the design work.')
body('Future work beyond the academic prototype includes completing the remaining module services (Should Have and Could Have requirements), carrying out the proposed stakeholder validation activities, replacing simulated integrations with real payment and government database connections, adding multi-language support, and conducting full security and performance testing for a production deployment.')
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# REFERENCES
# ═════════════════════════════════════════════════════════════════════════════
h1('References')
refs=[
    '[1]\tISO/IEC/IEEE 15288:2023, Systems and Software Engineering: System Life Cycle Processes. Geneva, Switzerland: ISO/IEC/IEEE, 2023.',
    '[2]\tISO/IEC/IEEE 29148:2018, Systems and Software Engineering: Life Cycle Processes: Requirements Engineering. Geneva, Switzerland: ISO/IEC/IEEE, 2018.',
    '[3]\tIEEE Guide for Information Technology: System Definition: Concept of Operations (ConOps) Document, IEEE Std 1362-1998, 1998.',
    '[4]\tINCOSE, INCOSE Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities, 5th ed. Hoboken, NJ, USA: Wiley, 2023.',
    '[5]\tAdama Science and Technology University, Department of Software Engineering, "Systems Engineering project guidelines," course document, [year to be confirmed].',
    '[6]\t"Adama E-Service Platform," [Online]. Available: [URL to be verified]. [Accessed: December 2026].',
    '[7]\tR. S. Pressman and B. R. Maxim, Software Engineering: A Practitioner\'s Approach, 9th ed. New York, NY, USA: McGraw-Hill Education, 2019.',
    '[8]\tI. Sommerville, Engineering Software Products: An Introduction to Modern Software Engineering, 1st ed. Hoboken, NJ, USA: Pearson, 2020.',
    '[9]\tM. Fowler, Patterns of Enterprise Application Architecture. Boston, MA, USA: Addison-Wesley, 2002.',
    '[10]\tPrisma, "Prisma Documentation," [Online]. Available: https://www.prisma.io/docs. [Accessed: December 2026].',
    '[11]\tNeon, "Neon PostgreSQL Documentation," [Online]. Available: https://neon.tech/docs. [Accessed: December 2026].',
]
for ref in refs:
    p=body(ref,sa=4,ls=1.2)
    p.paragraph_format.left_indent=Inches(0.5)
    p.paragraph_format.first_line_indent=Inches(-0.5)
body('Note on references [5] and [6]: the course guideline document [5] is pending confirmation of its official year and publication details from the instructor, and the Adama E-Service Platform entry [6] is pending verification of its URL and access date. No year or URL has been invented; both entries are marked for confirmation before final submission [V-5, V-8].',italic=True,sa=6,ls=1.2,sz=10)
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# APPENDIX A — COMPLETE FUNCTIONAL REQUIREMENTS CATALOGUE
# ═════════════════════════════════════════════════════════════════════════════
h1('Appendix A: Complete Functional Requirements Catalogue')
body('This appendix reproduces the complete functional requirements catalogue (SYS-FR-001 to SYS-FR-074) with full descriptions, priorities, and verification methods. The consolidated summary tables appear in Section 3.10.1. No requirement has been changed or omitted in the restructuring.')

tcap('Table A1. Authentication and account management (SYS-FR-001 to 009)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-001','Allow any visitor to register a citizen account by providing full name, email address (unique), password, and phone number.','M','T'],
    ['SYS-FR-002','Hash passwords using bcrypt before storing them. Plain-text passwords shall never be stored or logged.','M','I, T'],
    ['SYS-FR-003','Authenticate registered users by verifying the submitted password against the stored hash and issuing a secure session cookie upon success.','M','T'],
    ['SYS-FR-004','Enforce role-based access control. Roles: Citizen, Government Officer, Department Head, System Administrator. A user holds exactly one role.','M','T'],
    ['SYS-FR-005','Allow authenticated users to log out, which invalidates the server-side session immediately.','M','T'],
    ['SYS-FR-006','Allow an authenticated user to view and update their own profile information excluding their role and ID.','M','D'],
    ['SYS-FR-007','Allow a user to request a password reset via their registered email address. The reset link shall expire after 60 minutes.','S','T'],
    ['SYS-FR-008','Lock an account after five consecutive failed login attempts; require administrator unlock or automatic unlock after 15 minutes.','S','T'],
    ['SYS-FR-009','Allow a System Administrator to create officer and administrator accounts, assign roles, assign offices, and enable or disable accounts.','M','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A2. Service catalogue (SYS-FR-010 to 013)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-010','Display a service catalogue listing all available services grouped by module (name, responsible module, brief description).','M','D'],
    ['SYS-FR-011','Display a service detail page for each service: description, list of required documents, step-by-step process summary, and sample fee labelled as a sample value.','M','D'],
    ['SYS-FR-012','Allow a System Administrator to add, edit, enable, and disable services through the administrative interface without modifying source code.','M','D'],
    ['SYS-FR-013','Allow a System Administrator to configure the required document list and sample fee for each service.','M','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A3. Application management (SYS-FR-014 to 026)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-014','Allow an authenticated Citizen to initiate an application for any enabled service from the service catalogue.','M','D'],
    ['SYS-FR-015','Allow a Citizen to save an application as a Draft before submitting it. Draft applications shall not enter the officer queue.','M','D'],
    ['SYS-FR-016','Upon submission, assign a unique reference number in the format APP-YYYY-NNNNNN.','M','T'],
    ['SYS-FR-017','Record a full status history for every application: previous status, new status, actor user ID, timestamp, and optional note.','M','T, I'],
    ['SYS-FR-018','Enforce valid status transitions only: Draft→Submitted; Submitted→Under Review; Under Review→Correction Requested, Approved, or Rejected; Correction Requested→Resubmitted; Resubmitted→Under Review; Approved→Completed. No other transitions permitted.','M','T'],
    ['SYS-FR-019','Allow a Citizen to view the current status and full status history of all their own applications.','M','D'],
    ['SYS-FR-020','When an Officer sets status to Correction Requested, require a written correction reason, visible to the Citizen on the application detail page.','M','D, T'],
    ['SYS-FR-021','Allow a Citizen to edit and resubmit an application in Correction Requested status. Status changes to Resubmitted on submission.','M','D'],
    ['SYS-FR-022','Allow a Government Officer assigned to the relevant module to view applications in Submitted, Under Review, or Resubmitted status for their office.','M','D'],
    ['SYS-FR-023','Allow a Government Officer to move an application from Submitted or Resubmitted to Under Review.','M','D'],
    ['SYS-FR-024','Allow a Government Officer to Approve or Reject an application in Under Review status. A rejection requires a written reason.','M','D'],
    ['SYS-FR-025','Allow a Department Head to perform all Officer actions and additionally reassign an application to a different officer in the same office.','S','D'],
    ['SYS-FR-026','Block a Citizen from approving, rejecting, or changing application status beyond Draft, Submitted, and Resubmitted. Enforced at the API layer.','M','T'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A4. Business Registration and Licensing module (SYS-FR-027 to 031)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-027','New Business Registration form: business name, business type, owner full name, owner national ID (sample value), business address, contact details.','M','D'],
    ['SYS-FR-028','On approval of a New Business Registration, create a sample business record with application data, sample registration number (BRN-YYYY-NNNNNN), and approval date.','M','D, T'],
    ['SYS-FR-029','Business License Application form linked to an existing approved business registration record.','S','D'],
    ['SYS-FR-030','Business License Renewal form linked to an existing license record showing the current expiry date.','S','D'],
    ['SYS-FR-031','Business License Amendment form for updating specific fields of an existing license record.','C','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A5. Land and Property Services module (SYS-FR-032 to 036)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-032','Land Information Request form: requested parcel identifier (sample value), purpose of request, requester contact details.','M','D'],
    ['SYS-FR-033','On approval of a Land Information Request, generate a sample land information response document containing seeded parcel data, reference number, and issuing officer.','M','D'],
    ['SYS-FR-034','Land Registration application form for recording a new sample land parcel.','S','D'],
    ['SYS-FR-035','Land Ownership Transfer application form linked to an existing sample parcel record.','S','D'],
    ['SYS-FR-036','Property Document Request form linked to an existing sample parcel record.','C','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A6. Employment and Job Seeker Services module (SYS-FR-037 to 041)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-037','Job Seeker Registration form: full name, date of birth, gender, education level, skills, work experience summary, contact details.','M','D'],
    ['SYS-FR-038','On approval of a Job Seeker Registration, create a job seeker profile record and generate a sample card reference number (JSC-YYYY-NNNNNN). A downloadable sample profile PDF is additionally generated as a documented design decision supporting this requirement.','M','D, T'],
    ['SYS-FR-039','Job Seeker Card Issuance form linked to an approved job seeker profile.','S','D'],
    ['SYS-FR-040','Job Seeker Card Renewal form for a card nearing or past its sample expiry date.','S','D'],
    ['SYS-FR-041','Allow an officer to record updates to employment information in a job seeker profile.','C','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A7. Document and Certificate Services module (SYS-FR-042 to 045)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-042','Certificate Request form: select certificate type from a configurable list, state purpose, upload required supporting documents.','M','D'],
    ['SYS-FR-043','On approval of a Certificate Request, generate a sample PDF certificate: certificate type, holder name, reference number, issue date, issuing officer, and QR code encoding a verification URL.','M','D, T'],
    ['SYS-FR-044','Document verification page accessible without login: enter reference number or scan QR code; system confirms whether the document exists in the system.','S','D'],
    ['SYS-FR-045','Lost Document Replacement application form referencing the original document reference number and providing a reason for replacement.','S','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A8. Document upload and management (SYS-FR-046 to 050)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-046','Allow a Citizen to upload documents as attachments to an application. Accepted types: PDF, JPEG, JPG, PNG. Maximum size: 5 MB per file.','M','T'],
    ['SYS-FR-047','Validate uploaded files for type and size on the server side; reject non-conforming files with an informative error message.','M','T'],
    ['SYS-FR-048','Associate each uploaded file with a specific application; display the file list to both the submitting Citizen and the reviewing Officer.','M','D'],
    ['SYS-FR-049','Allow an Officer to view or download uploaded documents during application review.','M','D'],
    ['SYS-FR-050','Allow a Citizen to replace an uploaded document on a Draft or Correction Requested application before resubmission.','M','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A9. Simulated payment and tax (SYS-FR-051 to 057)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-051','For services requiring a fee, display a payment step after submission showing service name and sample fee (labelled as a sample value).','M','D'],
    ['SYS-FR-052','On simulated payment submission, record a payment transaction: transaction ID, application reference, amount, currency (ETB sample), timestamp, status COMPLETED. No real payment gateway is called (D3).','M','T, I'],
    ['SYS-FR-053','Generate a sample payment receipt viewable and downloadable by the Citizen after a successful simulated payment.','M','D'],
    ['SYS-FR-054','An Officer reviewing an application shall be able to see the payment status and transaction ID associated with that application.','M','D'],
    ['SYS-FR-055','Provide a Tax Obligations page for authenticated Citizens showing sample tax records (seeded data). Page shall clearly state these are sample values only.','M','D, I'],
    ['SYS-FR-056','Allow a Citizen to make a simulated tax payment against a sample tax obligation record; update obligation status to Paid (simulated).','M','D'],
    ['SYS-FR-057','The Administrator shall have a view of all simulated payment and tax payment records, filterable by date and type. A dedicated Finance or Revenue Office role is proposed only for a future real deployment [A-12, V-7] and is not part of the four-role prototype permission model.','S','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A10. Notifications (SYS-FR-058 to 061)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-058','Create an in-app notification for the application owner at each status transition: Submitted, Under Review, Correction Requested, Approved, Rejected, Completed.','M','T'],
    ['SYS-FR-059','Display unread notification count on citizen and officer dashboards. Allow users to mark notifications as read.','M','D'],
    ['SYS-FR-060','Create a notification for the citizen when a simulated payment is recorded.','M','T'],
    ['SYS-FR-061','If email notification is enabled, send a plain-text email at each status transition listed in SYS-FR-058. Email is optional or simulated.','S','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A11. Officer dashboard (SYS-FR-062 to 065)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-062','Officer dashboard lists applications for the officer\'s office in Submitted, Under Review, and Resubmitted status, ordered by submission date ascending.','M','D'],
    ['SYS-FR-063','Officer dashboard allows filtering applications by status and by service type.','M','D'],
    ['SYS-FR-064','An officer can open a single application and view applicant name, service name, reference number, submission date, current status, status history, uploaded documents, form data, and payment status.','M','D'],
    ['SYS-FR-065','Officer dashboard displays a count of applications in each status for the officer\'s office.','S','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A12. Administrator dashboard (SYS-FR-066 to 071)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-066','Administrator dashboard allows creation, editing, enabling, and disabling of user accounts and assignment of roles and offices.','M','D'],
    ['SYS-FR-067','Administrator dashboard allows creation and editing of offices and assignment of officers to offices.','M','D'],
    ['SYS-FR-068','Administrator dashboard allows adding, editing, enabling, and disabling of services, and configuration of required document lists and sample fees.','M','D'],
    ['SYS-FR-069','Maintain an audit log recording actor user ID, action type, target entity type and ID, timestamp, and IP address. Administrator can view and search the audit log.','M','D, I'],
    ['SYS-FR-070','Administrator dashboard shows summary statistics: applications by status, by module, by date range; total simulated payments; total registered users.','S','D'],
    ['SYS-FR-071','Allow the administrator to export the audit log and application summary as a CSV file.','C','D'],
],cw=[0.9,4.5,0.65,0.75])

tcap('Table A13. Document generation and verification (SYS-FR-072 to 074)')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-072','On approval of an application producing an issued document, generate a PDF (pdfkit) containing relevant data, platform name, reference number, approval date, and a QR code linking to the verification page.','M','D, T'],
    ['SYS-FR-073','Allow the Citizen to download the generated PDF from the application detail page once the application reaches Completed status.','M','D'],
    ['SYS-FR-074','The verification page shall return a Not Found response for any reference number that does not exist in the system.','M','T'],
],cw=[0.9,4.5,0.65,0.75])
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# APPENDIX B — PRISMA DATABASE SCHEMA
# ═════════════════════════════════════════════════════════════════════════════
h1('Appendix B: Prisma Database Schema')
body('This appendix defines the complete Prisma schema for the Neon PostgreSQL database. The schema file location in the repository is backend/prisma/schema.prisma. The entity-relationship diagram is reproduced in Figure B1.')
img(FIG16, width=Inches(6.6)); fcap('Figure B1. Database Entity-Relationship Diagram (Prisma Schema)')

tcap('Table B1. Prisma model definitions — platform entities')
tbl(['Model','Key fields','Constraints and indexes'],[
    ['users','id Int @id @default(autoincrement()); fullName String; email String @unique; passwordHash String; phone String?; roleId Int; officeId Int?; isActive Boolean @default(true); createdAt DateTime @default(now()); updatedAt DateTime @updatedAt','email @@unique; @@index([roleId]); @@index([officeId]). Relations: role, office?, applications[], notifications[].'],
    ['roles','id Int @id @default(autoincrement()); name String @unique; permissions Json','name @@unique. Relations: users[].'],
    ['offices','id Int @id @default(autoincrement()); name String @unique; module String; description String?','name @@unique. Relations: users[], services[].'],
    ['services','id Int @id @default(autoincrement()); name String @unique; module String; description String; requiredDocs Json; sampleFee Decimal; currency String @default("ETB"); isActive Boolean @default(true); createdAt DateTime @default(now()); updatedAt DateTime @updatedAt','name @@unique; @@index([isActive]). Relations: applications[].'],
    ['applications','id Int @id @default(autoincrement()); referenceNumber String @unique; applicantId Int; serviceId Int; formData Json; currentStatus ApplicationStatus; createdAt DateTime @default(now()); updatedAt DateTime @updatedAt','referenceNumber @@unique; @@index([applicantId]); @@index([serviceId]); @@index([currentStatus]). Relations: applicant, service, statusHistory[], appDocuments[], payment?, issuedDocument?, businessRecord?, jobSeekerProfile?.'],
    ['ApplicationStatus (enum)','DRAFT, SUBMITTED, UNDER_REVIEW, CORRECTION_REQUESTED, RESUBMITTED, APPROVED, REJECTED, COMPLETED','Used in applications.currentStatus and status_history records.'],
],cw=[1.2,3.0,2.6])

tcap('Table B2. Prisma model definitions — application-related entities')
tbl(['Model','Key fields','Constraints and indexes'],[
    ['status_history','id Int @id @default(autoincrement()); applicationId Int; previousStatus ApplicationStatus?; newStatus ApplicationStatus; actorId Int; note String?; createdAt DateTime @default(now())','@@index([applicationId]). Immutable after creation — no UPDATE or DELETE operations in service code.'],
    ['app_documents','id Int @id @default(autoincrement()); applicationId Int; originalName String; storedName String; mimeType String; sizeBytes Int; uploadedAt DateTime @default(now()); uploadedBy Int','@@index([applicationId]). storedName contains the server filesystem path relative to UPLOAD_DIR.'],
    ['payments','id Int @id @default(autoincrement()); applicationId Int?; taxObligationId Int?; payerId Int; amount Decimal; currency String @default("ETB"); type PaymentType; transactionRef String @unique; status PaymentStatus @default(COMPLETED); createdAt DateTime @default(now())','transactionRef @@unique. PaymentType enum: SERVICE_FEE, TAX. PaymentStatus enum: COMPLETED (only value for simulated transactions).'],
    ['tax_obligations','id Int @id @default(autoincrement()); userId Int; type String; description String; amountDue Decimal; currency String @default("ETB"); dueDate DateTime; status TaxObligationStatus @default(UNPAID); relatedPaymentId Int?','TaxObligationStatus enum: UNPAID, PAID_SIMULATED. All records are seeded sample data.'],
    ['notifications','id Int @id @default(autoincrement()); recipientId Int; applicationId Int?; message String; isRead Boolean @default(false); createdAt DateTime @default(now())','@@index([recipientId]); @@index([isRead]).'],
    ['audit_logs','id Int @id @default(autoincrement()); actorId Int; actionType String; targetType String; targetId Int; ipAddress String; createdAt DateTime @default(now())','@@index([actorId]); @@index([actionType]). No UPDATE or DELETE operations permitted on audit_logs.'],
],cw=[1.2,3.0,2.6])

tcap('Table B3. Prisma model definitions — module output entities')
tbl(['Model','Key fields','Constraints and indexes'],[
    ['issued_documents','id Int @id @default(autoincrement()); applicationId Int @unique; documentType String; pdfPath String; referenceNumber String @unique; issueDate DateTime @default(now()); officerId Int; qrCodeValue String','applicationId @@unique (one issued document per application); referenceNumber @@unique. pdfPath is the server filesystem path relative to GENERATED_DOCS_DIR.'],
    ['business_records','id Int @id @default(autoincrement()); applicationId Int @unique; businessName String; businessType String; ownerName String; address String; registrationNumber String @unique; status String @default("ACTIVE"); createdAt DateTime @default(now())','applicationId @@unique; registrationNumber @@unique (BRN-YYYY-NNNNNN).'],
    ['job_seeker_profiles','id Int @id @default(autoincrement()); applicationId Int @unique; userId Int; fullName String; dob DateTime; gender String; education String; skills String; experience String; cardReference String @unique; status String @default("ACTIVE")','applicationId @@unique; cardReference @@unique (JSC-YYYY-NNNNNN).'],
    ['land_records','id Int @id @default(autoincrement()); parcelId String @unique; locationDesc String; area Decimal; ownerName String; recordDate DateTime','parcelId @@unique. Seeded sample data only — no real land records.'],
],cw=[1.2,3.0,2.6])

body('Database seeding (backend/prisma/seed.js) populates: one Administrator account (admin@example.com with a hashed sample password); four Officer accounts (one per module office); four offices; four roles; sample services (at least one enabled service per module with sample fee and required document list); sample land_records (3–5 parcels); sample tax_obligations (2–3 per seeded citizen account); and one sample Citizen account (citizen@example.com). All seed data is clearly labelled as sample data and contains no real personal, business, land, or tax records.')
body('All status transition writes use Prisma transactions with rollback on failure. The audit_logs table is append-only. Binary files (uploaded documents and generated PDFs) are stored on the server filesystem; only their path metadata is stored in the Neon PostgreSQL database.')
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# APPENDIX C — API ENDPOINT CATALOGUE
# ═══════════════════════════════════════════════════════════════════════════
h1('Appendix C: API Endpoint Catalogue')
body('This appendix lists all planned API endpoints. All endpoints return JSON. Standard HTTP status codes: 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 429 Too Many Requests, 500 Internal Server Error. All state-changing endpoints require CSRF token validation.')

tcap('Table C1. Authentication endpoints (/api/auth)')
tbl(['Method','Endpoint','Auth','Roles','Description'],[
    ['POST','/api/auth/register','No','—','Register a new citizen account (fullName, email, password, phone).'],
    ['POST','/api/auth/login','No','—','Log in; sets session cookie.'],
    ['POST','/api/auth/logout','Yes','Any','Invalidate current session.'],
    ['GET','/api/auth/me','Yes','Any','Return current user profile.'],
    ['PATCH','/api/auth/me','Yes','Any','Update own profile (fullName, phone).'],
    ['POST','/api/auth/forgot-password','No','—','Request password reset link by email.'],
    ['POST','/api/auth/reset-password','No','—','Reset password using emailed token.'],
],cw=[0.6,1.8,0.6,0.8,2.8])

tcap('Table C2. Service catalogue and applications (/api/services, /api/applications)')
tbl(['Method','Endpoint','Auth','Roles','Description'],[
    ['GET','/api/services','No','Public','List all enabled services grouped by module.'],
    ['GET','/api/services/:id','No','Public','Get service detail (description, required docs, sample fee).'],
    ['POST','/api/applications','Yes','Citizen','Create a new Draft application (serviceId, formData).'],
    ['GET','/api/applications','Yes','Citizen','List own applications; optional filters (status, serviceId).'],
    ['GET','/api/applications/:id','Yes','Citizen, Officer, Admin','Get single application with status history and documents.'],
    ['PATCH','/api/applications/:id/submit','Yes','Citizen','Submit a Draft application; assigns reference number.'],
    ['PATCH','/api/applications/:id/resubmit','Yes','Citizen','Resubmit a Correction Requested application.'],
    ['POST','/api/applications/:id/documents','Yes','Citizen','Upload a document (multipart/form-data; PDF/JPEG/PNG; max 5 MB).'],
    ['GET','/api/applications/:id/documents/:docId','Yes','Citizen, Officer, Admin','Download or view an uploaded document.'],
    ['PATCH','/api/applications/:id/review','Yes','Officer, Dept Head, Admin','Set application status to Under Review.'],
    ['PATCH','/api/applications/:id/request-correction','Yes','Officer, Dept Head, Admin','Request correction with written reason.'],
    ['PATCH','/api/applications/:id/approve','Yes','Officer, Dept Head, Admin','Approve application; triggers output generation.'],
    ['PATCH','/api/applications/:id/reject','Yes','Officer, Dept Head, Admin','Reject application with written reason.'],
    ['PATCH','/api/applications/:id/reassign','Yes','Dept Head, Admin','Reassign application to a different officer.'],
],cw=[0.6,2.2,0.55,1.2,2.3])

tcap('Table C3. Payments, tax, notifications, verification, and documents')
tbl(['Method','Endpoint','Auth','Roles','Description'],[
    ['POST','/api/payments','Yes','Citizen','Record a simulated service fee payment for an application.'],
    ['GET','/api/payments/:id/receipt','Yes','Citizen','Get payment receipt data.'],
    ['GET','/api/tax-obligations','Yes','Citizen, Administrator','List tax obligations (own obligations for Citizen; all records for Administrator, standing in for the proposed Finance Office view [A-12]).'],
    ['POST','/api/tax-obligations/:id/pay','Yes','Citizen','Record a simulated tax payment; updates obligation status.'],
    ['GET','/api/notifications','Yes','Any','List notifications; optional unreadOnly filter.'],
    ['PATCH','/api/notifications/:id/read','Yes','Any','Mark a notification as read.'],
    ['GET','/api/verify/:referenceNumber','No','Public','Verify a document by reference number (no auth required).'],
    ['GET','/api/documents/:id/download','Yes','Citizen, Officer, Admin','Download a generated PDF document (authenticated access only).'],
    ['GET','/api/officer/queue','Yes','Officer, Dept Head','List applications in this officer\'s office queue; optional filters.'],
    ['GET','/api/officer/workload','Yes','Dept Head','Get workload summary (application counts per officer per status).'],
],cw=[0.6,2.2,0.55,1.2,2.3])

tcap('Table C4. Administration endpoints (/api/admin)')
tbl(['Method','Endpoint','Auth','Roles','Description'],[
    ['GET','/api/admin/users','Yes','Admin','List all users; optional filters (role, isActive).'],
    ['POST','/api/admin/users','Yes','Admin','Create a new user (officer or administrator).'],
    ['PATCH','/api/admin/users/:id','Yes','Admin','Update a user account (role, office, active status, password).'],
    ['GET','/api/admin/offices','Yes','Admin','List all offices.'],
    ['POST','/api/admin/offices','Yes','Admin','Create a new office.'],
    ['POST','/api/admin/services','Yes','Admin','Create a new service (name, module, description, requiredDocs, sampleFee).'],
    ['PATCH','/api/admin/services/:id','Yes','Admin','Update a service (including enable/disable).'],
    ['GET','/api/admin/audit-logs','Yes','Admin','List audit log entries; optional filters (actorId, actionType, date range).'],
    ['GET','/api/admin/statistics','Yes','Admin','Get summary statistics (applications by status and module; payments; users).'],
    ['GET','/api/admin/export/audit-logs','Yes','Admin','Export the audit log as CSV.'],
],cw=[0.6,2.2,0.55,0.8,2.8])
pbr()

# ═════════════════════════════════════════════════════════════════════════════
# APPENDIX D — TEST CASE CATALOGUE
# ═════════════════════════════════════════════════════════════════════════════
h1('Appendix D: Test Case Catalogue')
body('This appendix lists the 20 planned test cases. Testing tools: Vitest (unit and integration test runner); Supertest (HTTP integration testing against the Express app); a dedicated test database (TEST_DATABASE_URL) with Prisma migrations applied before each run; and manual browser-based testing for system-level and usability tests. Status of all test cases: Planned — not yet executed.')

tcap('Table D1. Unit and integration test cases')
tbl(['ID','Category','Description','Expected result','Requirement'],[
    ['TC-01','Unit','bcrypt password hashing returns a valid hash; plain text not present in output.','Hash string starts with $2b$12$.','SYS-FR-002'],
    ['TC-02','Integration','Registration with valid data creates a user.','201 response; users table contains the new record with bcrypt passwordHash.','SYS-FR-001, 002'],
    ['TC-03','Integration','Registration with duplicate email is rejected.','409 response with error message.','SYS-FR-001'],
    ['TC-04','Integration','Login with valid credentials returns a session cookie.','200 response; Set-Cookie header contains session cookie with HttpOnly flag.','SYS-FR-003, SYS-NFR-004'],
    ['TC-05','Integration','Login with invalid credentials is rejected.','401 response.','SYS-FR-003'],
    ['TC-06','Integration','Role guard: Citizen cannot access officer endpoint (application approve).','403 response.','SYS-FR-004, 026'],
    ['TC-07','Integration','Valid status transition: Submitted → Under Review succeeds.','200 response; currentStatus becomes UNDER_REVIEW; status_history entry created.','SYS-FR-023, SYS-NFR-018'],
    ['TC-08','Integration','Invalid status transition: Draft → Under Review is rejected.','400 or 403 response with error message.','SYS-FR-018'],
    ['TC-09','Integration','Citizen data isolation: Citizen A cannot access Citizen B\'s application.','403 or 404 response.','SYS-NFR-019'],
    ['TC-10','Integration','File upload: valid 2 MB PDF accepted.','201 response; app_documents record created; file exists on filesystem.','SYS-FR-046, 047'],
    ['TC-11','Integration','File upload: 6 MB file rejected.','400 response with error message.','SYS-FR-047'],
    ['TC-12','Integration','Simulated payment creates a COMPLETED transaction.','201 response; payments record status COMPLETED; notification record created.','SYS-FR-052, 060'],
    ['TC-13','Integration','Approval of a Certificate Request creates PDF and sets status to COMPLETED.','200 response; issued_documents record created; PDF file exists; currentStatus COMPLETED.','SYS-FR-043, 072'],
    ['TC-14','Integration','Transaction rollback: failed PDF generation leaves application in APPROVED status (not COMPLETED) with no issued_documents record.','Application remains APPROVED; audit_logs contains error entry.','SYS-NFR-018, SYS-FR-072'],
    ['TC-15','Integration','Rate limiting: 11th login attempt within 60 seconds rejected.','429 response on 11th attempt.','SYS-NFR-007'],
    ['TC-16','Integration','Audit logging: status transition creates an audit_logs entry.','audit_logs row with actorId, actionType STATUS_TRANSITION, targetType application.','SYS-FR-069'],
    ['TC-17','Integration','Document verification: valid reference number returns document info.','200 response with certificate type, holder name, issue date, issuing office.','SYS-FR-044, 074'],
    ['TC-18','Integration','Document verification: invalid reference number returns 404.','404 response.','SYS-FR-074'],
],cw=[0.5,0.8,2.4,2.0,1.1])

tcap('Table D2. System-level and usability test cases (manual)')
tbl(['ID','Category','Description','Expected result','Requirement'],[
    ['TC-19','System','Full workflow: New Business Registration from submission to PDF download using seeded accounts.','Application reaches COMPLETED status; PDF downloadable; QR code links to verification page; verification confirms the document.','SYS-FR-027, 028, 072, 073, 074'],
    ['TC-20','Usability','First-time user completes New Business Registration without assistance.','Task completed in under 10 minutes with no blocking errors.','SYS-NFR-009'],
],cw=[0.5,0.8,2.4,2.0,1.1])

body('After the prototype is implemented and tested, this appendix will be updated with the actual test results (pass/fail status per test case) and any failures with their corrective actions recorded in the FRACAS log (Section 5.4).')

# ═════════════════════════════════════════════════════════════════════════════
# SAVE
# ═════════════════════════════════════════════════════════════════════════════
# ═════════════════════════════════════════════════════════════════════════════
# PAGE-NUMBER CROSS-REFERENCE PASS (bookmarks on captions; PAGEREF fields in lists)
# ═════════════════════════════════════════════════════════════════════════════
def finalize_page_fields():
    import re
    anchor=None
    for p in doc.paragraphs:
        if p.style.name=='Heading 1' and p.text.strip().startswith('1. Introduction'):
            anchor=p; break
    if anchor is None: return
    caps=[]; seen=False
    for p in doc.paragraphs:
        if p._p is anchor._p: seen=True; continue
        if not seen: continue
        rs=p.runs
        if rs and rs[0].font.size is not None and rs[0].font.size==Pt(10) \
           and rs[0].bold and rs[0].italic and re.match(r'^(Figure|Table) ', p.text.strip()):
            caps.append(p)
    name_of={}
    for i,p in enumerate(caps):
        nm=f'CapRef{i+1}'
        name_of.setdefault(p.text.strip(), nm)
        bs=OxmlElement('w:bookmarkStart'); bs.set(qn('w:id'),str(i+1)); bs.set(qn('w:name'),nm)
        be=OxmlElement('w:bookmarkEnd');   be.set(qn('w:id'),str(i+1))
        p._p.insert(0,bs); p._p.append(be)
    for p in doc.paragraphs:
        if p._p is anchor._p: break
        t=p.text.strip()
        if t in name_of:
            p.paragraph_format.tab_stops.add_tab_stop(Inches(6.3), WD_TAB_ALIGNMENT.RIGHT)
            r=p.add_run('\t'); _rf(r,11)
            add_field(p, f' PAGEREF {name_of[t]} \\h ')

finalize_page_fields()

doc.save(OUT)
print(f'\nSUCCESS\nSaved: {OUT}')
print('Non-empty paragraphs:', len([p for p in doc.paragraphs if p.text.strip()]))
print('Tables:', len(doc.tables))
