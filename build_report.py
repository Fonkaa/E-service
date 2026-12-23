# build_report.py – Generates the combined Phase 1 + Phase 2 master report
# Run: python build_report.py
# Output: Combined_Phase1_Phase2_Adama_EGov_Platform.docx

from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin   = Cm(3.17)
    section.right_margin  = Cm(2.54)

# ── Style helpers ─────────────────────────────────────────────────────────────
styles = doc.styles

def set_heading_style(style_name, font_size, bold=True, color=None):
    if style_name in [s.name for s in styles]:
        st = styles[style_name]
        st.font.size  = Pt(font_size)
        st.font.bold  = bold
        st.font.name  = 'Times New Roman'
        if color:
            st.font.color.rgb = RGBColor(*color)

set_heading_style('Heading 1', 14, bold=True, color=(0,0,0))
set_heading_style('Heading 2', 12, bold=True, color=(0,0,0))
set_heading_style('Heading 3', 11, bold=True, color=(0,0,0))

normal = styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(12)

def add_paragraph(text='', style='Normal', bold=False, italic=False,
                  align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after  = Pt(space_after)
    p.paragraph_format.alignment    = align
    if text:
        run = p.add_run(text)
        run.bold   = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
    return p

def add_heading(text, level):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.space_before = Pt(12 if level==1 else 6)
    h.paragraph_format.space_after  = Pt(4)
    for run in h.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14 if level==1 else (12 if level==2 else 11))
    return h

def add_bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent   = Inches(0.5 * (level+1))
    p.paragraph_format.space_after   = Pt(3)
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

def add_page_break():
    doc.add_page_break()

# ── Table helper ──────────────────────────────────────────────────────────────
def add_table(headers, rows, col_widths=None):
    num_cols = len(headers)
    table = doc.add_table(rows=1 + len(rows), cols=num_cols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header row
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        hdr_cells[i].paragraphs[0].runs[0].bold = True
        hdr_cells[i].paragraphs[0].runs[0].font.name = 'Times New Roman'
        hdr_cells[i].paragraphs[0].runs[0].font.size = Pt(11)
        hdr_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        tc = hdr_cells[i]._tc
        tcPr = tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), 'D9D9D9')
        tcPr.append(shd)
    # Data rows
    for r_idx, row_data in enumerate(rows):
        cells = table.rows[r_idx+1].cells
        for c_idx, cell_text in enumerate(row_data):
            cells[c_idx].text = str(cell_text)
            cells[c_idx].paragraphs[0].runs[0].font.name = 'Times New Roman'
            cells[c_idx].paragraphs[0].runs[0].font.size = Pt(11)
    # Column widths
    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph()
    return table

def add_caption(text):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    run.bold   = True
    run.italic = True
    run.font.name = 'Times New Roman'
    run.font.size = Pt(11)


# ══════════════════════════════════════════════════════════════════════════════
#  COVER PAGE
# ══════════════════════════════════════════════════════════════════════════════
def build_cover():
    doc.add_paragraph()
    for text in [
        'ADAMA SCIENCE AND TECHNOLOGY UNIVERSITY',
        'Department of Software Engineering',
        'Course: Introduction to Systems Engineering',
    ]:
        p = add_paragraph(text, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
        p.runs[0].bold = True

    doc.add_paragraph()
    t = add_paragraph('PHASE 1 AND PHASE 2 COMBINED REPORT',
                      align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=4)
    t.runs[0].font.size = Pt(14)

    add_paragraph('Problem Definition, Stakeholder Analysis, and Requirements Engineering',
                  align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, space_after=4)
    doc.add_paragraph()

    proj = add_paragraph(
        'Design of a Centralized E-Government Service Platform for Adama City, Ethiopia',
        align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=12)
    proj.runs[0].font.size = Pt(13)

    doc.add_paragraph()
    add_paragraph('Prepared by:', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=4)

    team = [
        ('1',  'Baran Abdeta Atomsa',      'UGR/30224/15'),
        ('2',  'Belete Alemu Bezabih',      'UGR/26433/14'),
        ('3',  'Bemnet Abebe Anjejo',       'UGR/34012/16'),
        ('4',  'Bonsa Bedaso Tufa',         'UGR/26103/14'),
        ('5',  'Cherinet Derbie Mamo',      'UGR/34158/16'),
        ('6',  'Dagim Mekonin Ashenafi',    'UGR/30362/15'),
        ('7',  'Elham Seid Ahmed',          'UGR/34286/16'),
        ('8',  'Eyuel Ashenafi Zeleke',     'UGR/34382/16'),
        ('9',  'Feven Korso Edao',          'UGR/34409/16'),
        ('10', 'Firezer Gelan Delansisa',   'UGR/26828/14'),
        ('11', 'Foziya Jemal Abebaw',       'UGR/34468/16'),
        ('12', 'Gemechis Adugna Gemeda',    'UGR/25945/14'),
        ('13', 'Hailegebriel Bekalu Bula',  'UGR/34534/16'),
    ]
    add_table(['No.', 'Student Name', 'ID Number'], team, col_widths=[0.5, 3.0, 1.8])

    doc.add_paragraph()
    add_paragraph('Instructor: [Name of instructor to be added]',
                  align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    add_paragraph('Date: December 2026',
                  align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    add_paragraph('Document status: Draft 3.0, submitted for review and approval',
                  align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    add_page_break()

build_cover()

# ══════════════════════════════════════════════════════════════════════════════
#  TABLE OF CONTENTS (manual – update field in Word after opening)
# ══════════════════════════════════════════════════════════════════════════════
def build_toc():
    add_heading('Table of Contents', 1)
    add_paragraph(
        'Note: This Table of Contents is manually generated. After opening the document '
        'in Microsoft Word, right-click any entry and choose "Update Field" → '
        '"Update entire table" to refresh all page numbers.',
        italic=True, space_after=8)

    toc_entries = [
        ('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS', ''),
        ('1. Introduction', ''),
        ('  1.1 Background', ''),
        ('  1.2 Project Context', ''),
        ('  1.3 Approved Decisions', ''),
        ('  1.4 Report Conventions', ''),
        ('2. Problem Definition', ''),
        ('  2.1 Approach to Defining the Problem', ''),
        ('  2.2 Problem Statement', ''),
        ('  2.3 Problem Areas', ''),
        ('  2.4 Root-Cause View', ''),
        ('  2.5 Desired Situation', ''),
        ('3. Project Purpose', ''),
        ('4. Objectives', ''),
        ('  4.1 General Objective', ''),
        ('  4.2 Specific Objectives', ''),
        ('5. Stakeholder Identification and Analysis', ''),
        ('6. Proposed Stakeholder Validation Plan', ''),
        ('7. Stakeholder Needs', ''),
        ('8. Concept of Operations (High-Level)', ''),
        ('9. System Scope and Boundaries', ''),
        ('10. Assumptions and Items to Verify', ''),
        ('11. Constraints and Risks', ''),
        ('12. Phase 1 Summary and Link to Phase 2', ''),
        ('PHASE 2: REQUIREMENTS ENGINEERING', ''),
        ('13. Introduction to Requirements Engineering', ''),
        ('14. Stakeholder Requirements', ''),
        ('15. System Requirements', ''),
        ('  15.1 Functional Requirements', ''),
        ('  15.2 Non-Functional Requirements', ''),
        ('16. Interface Requirements', ''),
        ('17. Data Requirements', ''),
        ('18. Use Case Analysis', ''),
        ('19. Application Workflow and State Model', ''),
        ('20. Requirements Prioritization', ''),
        ('21. Requirements Traceability Matrix', ''),
        ('22. Verification and Validation Plan', ''),
        ('23. Requirements Risks, Constraints, and Open Issues', ''),
        ('24. Phase 2 Summary and Outputs', ''),
        ('References', ''),
    ]
    for entry, _ in toc_entries:
        p = doc.add_paragraph(entry, style='Normal')
        p.paragraph_format.space_after  = Pt(2)
        p.paragraph_format.space_before = Pt(0)
        if not entry.startswith(' '):
            p.runs[0].bold = True
        p.runs[0].font.name = 'Times New Roman'
        p.runs[0].font.size = Pt(11)

    add_page_break()

build_toc()


# ══════════════════════════════════════════════════════════════════════════════
#  PHASE 1 HEADER BANNER
# ══════════════════════════════════════════════════════════════════════════════
p = add_paragraph('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',
                  align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=12)
p.runs[0].font.size = Pt(13)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 1 – INTRODUCTION
# ══════════════════════════════════════════════════════════════════════════════
add_heading('1. Introduction', 1)

add_heading('1.1 Background', 2)
add_paragraph(
    'Governments in many countries are moving public services from paper-based, '
    'counter-based processes to online systems. This is commonly called electronic '
    'government (e-government). The general aim is to make services easier to reach, '
    'faster to process, more transparent, and less dependent on repeated physical visits.')
add_paragraph(
    'The city of Adama already has an E-Service Platform [6]. In this project that platform '
    'is used only as a reference for understanding which government services exist and what '
    'information they typically require. This project does not copy or redesign it. Its purpose '
    'is to design a new, centralized, modular platform from a systems engineering perspective '
    'and to build a working prototype.')
add_paragraph('The proposed platform brings services from four areas into one web application:')
for item in [
    'Business Registration and Licensing.',
    'Land and Property Services.',
    'Employment and Job Seeker Services.',
    'Document and Certificate Services.',
]:
    add_bullet(item)
add_paragraph(
    'It also provides shared services for all modules: user authentication, application management, '
    'document management, notifications, payment processing, and a basic tax inquiry and simulated '
    'tax payment feature.')

add_heading('1.2 Project Context', 2)
add_paragraph(
    'This work is a project of the course Introduction to Systems Engineering in the Department of '
    'Software Engineering, Adama Science and Technology University. It follows the mandatory Systems '
    'Engineering life cycle framework of the course guidelines [5], which is consistent with the '
    'general life cycle approach of ISO/IEC/IEEE 15288 [1] and the INCOSE Systems Engineering '
    'Handbook [4]. This combined report covers Phase 1 (Problem Definition and Stakeholder Analysis) '
    'and Phase 2 (Requirements Engineering). Their results form the foundation for the later phases: '
    'Conceptual Design, Preliminary Design, Detailed Design and Development, and Implementation of a '
    'sample prototype.')

add_heading('1.3 Approved Decisions', 2)
add_paragraph(
    'The project team approved the following decisions after reviewing the preliminary development '
    'specification and the first draft of this report. They shape the scope of the entire project.')
add_paragraph('Table 1. Approved project decisions', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['No.', 'Decision'],
    [
        ['D1',  'Keep the four proposed main modules.'],
        ['D2',  'Include basic tax inquiry and simulated tax payment as a shared payment feature, not as a fifth module.'],
        ['D3',  'Use simulated payments instead of real banking integration.'],
        ['D4',  'Use a modular monolith architecture.'],
        ['D5',  'Implement at least one complete working service from each of the four modules first.'],
        ['D6',  'Keep external government and banking integrations simulated.'],
        ['D7',  'Build a web application for citizens, government officers, and administrators.'],
        ['D8',  'Use a standard academic report structure with IEEE citation style, unless the university specifies another style. The format remains open to the instructor\'s template.'],
        ['D9',  'Include a proposed interview and questionnaire plan to validate items V-1 and V-2. These are planned activities, not completed ones.'],
        ['D10', 'Keep the existing stakeholder list and add proposed offices as stakeholder groups, with official names and responsibilities marked for verification.'],
        ['D11', 'Propose the first prototype services: New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request.'],
        ['D12', 'Include a simple, high-level Concept of Operations (ConOps) in Phase 1. Detailed use cases and technical design are left for later phases.'],
    ],
    col_widths=[0.6, 5.7]
)

add_heading('1.4 Report Conventions', 2)
add_paragraph(
    'This report does not state official statistics, government procedures, fees, or legal requirements. '
    'Where such information would normally be needed, the report uses one of the following labels:')
for item in [
    '[A-n] is an assumption made by the project team. It must be confirmed or corrected.',
    '[V-n] is an item requiring verification with an official source, the instructor, or stakeholders.',
    'Proposed marks an item that the project team suggests but that has not been confirmed or carried out.',
    'Sample values and sample data used in the prototype are not official values.',
]:
    add_bullet(item)


# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 2 – PROBLEM DEFINITION
# ══════════════════════════════════════════════════════════════════════════════
add_heading('2. Problem Definition', 1)

add_heading('2.1 Approach to Defining the Problem', 2)
add_paragraph(
    'A problem statement in systems engineering describes the current situation, the gap between that '
    'situation and the desired one, and who is affected. Because no verified statistics or official '
    'process data are available to this report, the problem is described in qualitative terms, based '
    'on commonly recognized challenges of traditional or partially digital public service delivery. '
    'These challenges are treated as hypotheses to be validated through the proposed stakeholder '
    'validation plan in Section 6, observation of the existing platform, and review of official '
    'documents. [V-1]')

add_heading('2.2 Problem Statement', 2)
add_paragraph(
    'Citizens and business owners who need services from the city administration — such as registering '
    'a business, obtaining or renewing a license, handling land and property matters, registering as a '
    'job seeker, or requesting certificates — may need to deal with different offices, procedures, and '
    'forms for each service. Where services are available online, they may be presented in separate or '
    'loosely connected systems. This can make it difficult for users to find the right service, know '
    'which documents are required, submit them correctly, pay fees, and follow the progress of an '
    'application.')
add_paragraph(
    'On the government side, officers may need to review applications, check supporting documents, '
    'request corrections, and record decisions. Without a consistent and centralized workflow, this '
    'work can become repetitive and hard to monitor. Administrators and managers may also lack a '
    'single place to see the status and volume of service requests.')
add_paragraph(
    'There is therefore a need for one centralized, secure, and easy-to-use web platform that gives '
    'citizens and businesses a consistent way to request and track government services, and gives '
    'officers and administrators a consistent way to process, manage, and monitor those services.')

add_heading('2.3 Problem Areas', 2)
add_paragraph(
    'The table below lists problem areas that this project will address. Each is a hypothesis to be validated. [V-1]')
add_paragraph('Table 2. Possible problem areas (hypotheses)', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Area', 'Possible problem', 'Who is affected'],
    [
        ['Access',              'Users may need to visit offices physically for information or submission.',         'Citizens, businesses'],
        ['Information',         'Requirements, fees, and steps may be unclear or scattered.',                       'Citizens, businesses'],
        ['Consistency',         'Different services may use different processes and formats.',                      'All users'],
        ['Document handling',   'Paper or separately stored documents may be lost, duplicated, or hard to check.', 'Citizens, officers'],
        ['Tracking',            'Applicants may not easily know the status of their application.',                 'Citizens, businesses'],
        ['Communication',       'Requests for corrections or decisions may not reach applicants promptly.',        'Citizens, officers'],
        ['Payment',             'Paying fees or taxes may require separate steps or visits.',                      'Citizens, businesses'],
        ['Workload',            'Officers may spend time on manual checking and record keeping.',                   'Officers'],
        ['Oversight',           'Managers may find it difficult to monitor workload and performance.',              'Administrators, managers'],
        ['Verification',        'It may be difficult to confirm quickly whether an issued document is genuine.',   'Citizens, third parties'],
        ['Security and privacy','Personal and business data must be protected.',                                   'All users'],
    ],
    col_widths=[1.5, 3.2, 1.6]
)

add_heading('2.4 Root-Cause View', 2)
add_paragraph(
    'The problem areas can be grouped into four broad causes. They are a working analysis, not '
    'established facts.')
for item in [
    'Fragmentation: services are delivered through separate processes or systems.',
    'Limited standardization: workflows, statuses, and forms are not uniform across services.',
    'Limited visibility: applicants and managers cannot easily see progress or workload.',
    'Heavy manual effort: checking, recording, and communicating are largely manual.',
]:
    add_bullet(item)
add_paragraph(
    'The proposed platform responds to these causes with one shared application workflow, one shared '
    'document and payment service, one notification mechanism, and role-based dashboards for each '
    'user group.')

add_heading('2.5 Desired Situation', 2)
add_paragraph(
    'Citizens and business owners register once, find the service they need, submit an application '
    'with documents from their own device, pay applicable fees in a simulated environment, receive '
    'notifications, and track progress. Officers handle applications through a structured dashboard. '
    'Administrators manage users and services and can see summary information.')


# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 3 – PROJECT PURPOSE
# ══════════════════════════════════════════════════════════════════════════════
add_heading('3. Project Purpose', 1)
add_paragraph(
    'The purpose of this project is to apply the Systems Engineering process to analyse, design, and '
    'prototype a centralized, modular web-based E-Government Service Platform for Adama city. Through '
    'a working sample prototype, the project aims to show how services from different government areas '
    'can be provided through one platform with common authentication, application management, document '
    'management, notification, and payment features.')
add_paragraph(
    'The project also has an academic purpose: to demonstrate a structured systems engineering life '
    'cycle, including problem definition, requirements, design, implementation, testing, and evolution '
    'planning, on a realistic public-sector problem.')

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 4 – OBJECTIVES
# ══════════════════════════════════════════════════════════════════════════════
add_heading('4. Objectives', 1)

add_heading('4.1 General Objective', 2)
add_paragraph(
    'To design and develop a prototype of a centralized, secure, and user-friendly web-based '
    'E-Government Service Platform for Adama city that allows citizens and businesses to request '
    'and track government services online, and allows government officers and administrators to '
    'process and manage those services efficiently.')

add_heading('4.2 Specific Objectives', 2)
add_paragraph('The specific objectives are written so that they can be verified later.')
add_paragraph('Table 3. Specific objectives', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID', 'Specific objective'],
    [
        ['SO-1',  'To identify and analyse the stakeholders of the platform and document their needs, concerns, and expectations.'],
        ['SO-2',  'To define a clear system scope, boundary, assumptions, and constraints for the prototype.'],
        ['SO-3',  'To describe a high-level concept of operations showing how each user group will use the platform.'],
        ['SO-4',  'To specify functional and non-functional requirements in the Requirements Engineering phase.'],
        ['SO-5',  'To design a centralized modular monolith architecture with shared services and four service modules.'],
        ['SO-6',  'To design secure authentication and role-based access for citizens, officers, and administrators.'],
        ['SO-7',  'To design a generic application workflow supporting submission, review, correction, approval, rejection, and tracking.'],
        ['SO-8',  'To design and implement document upload and management, notifications, and simulated payment processing, including basic tax inquiry and simulated tax payment as a shared feature.'],
        ['SO-9',  'To implement at least one complete working service from each module in the first prototype: New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request (proposed).'],
        ['SO-10', 'To provide an officer dashboard and an administrative dashboard.'],
        ['SO-11', 'To test and evaluate the prototype against the defined requirements.'],
        ['SO-12', 'To plan operation, support, failure reporting (FRACAS), and the future evolution and retirement of the system.'],
    ],
    col_widths=[0.7, 5.6]
)


# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 5 – STAKEHOLDER IDENTIFICATION AND ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('5. Stakeholder Identification and Analysis', 1)

add_heading('5.1 Definition and Method', 2)
add_paragraph(
    'A stakeholder is any person, group, or organization that is affected by the system, can affect '
    'it, or has an interest in its success [4]. In this phase, stakeholders are identified from the '
    'project description and general knowledge of how public service platforms operate. Their actual '
    'interests must be validated through the activities proposed in Section 6. [V-2]')

add_heading('5.2 Stakeholder Identification', 2)
add_paragraph('Primary stakeholders (use the system directly)', bold=True, space_after=2)
for item in [
    'Citizens (individuals requesting services).',
    'Business owners (requesting business-related services).',
    'Job seekers (requesting employment-related services).',
    'Government officers (process applications).',
    'System administrators (manage the platform).',
]:
    add_bullet(item)

add_paragraph('Secondary stakeholders (affected by or supporting the system)', bold=True,
              space_after=2, space_before=4)
for item in [
    'Department heads or supervisors in each service area.',
    'Adama city administration management (policy and oversight).',
    'IT and technical support staff of the administration. [A-1]',
    'Banks and payment service providers (future real payment integration; simulated in this project).',
    'Other government agencies that hold related records, such as land, identity, or tax authorities (future integration; simulated in this project).',
]:
    add_bullet(item)

add_paragraph('Other stakeholders', bold=True, space_after=2, space_before=4)
for item in [
    'The project team and the course instructor.',
    'Future developers and maintainers.',
    'Regulators or bodies responsible for data protection and e-service rules. [V-3]',
]:
    add_bullet(item)

add_heading('5.2.1 Proposed Stakeholder Offices', 3)
add_paragraph(
    'The following offices are proposed as stakeholder groups. They are working labels based on the '
    'four modules and the shared features of the platform. Their official names and responsibilities '
    'have not been verified and must be confirmed before they are used as facts in later phases. '
    '[A-12] [V-7]')
add_paragraph('Table 4. Proposed stakeholder offices (to be verified)', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Proposed office', 'Assumed relation to the platform', 'Official name', 'Responsibility'],
    [
        ['Business Registration and Licensing Office',
         'Assumed to handle business-related requests of Module 1; officers of this office would review those applications.',
         'To be verified', 'To be verified'],
        ['Land Administration Office',
         'Assumed to handle land and property requests of Module 2.',
         'To be verified', 'To be verified'],
        ['Employment and Job Seeker Services Office',
         'Assumed to handle job seeker requests of Module 3.',
         'To be verified', 'To be verified'],
        ['Document and Certificate Issuing Office',
         'Assumed to handle certificate and document requests of Module 4.',
         'To be verified', 'To be verified'],
        ['City Administration IT Department or Technical Support Unit',
         'Assumed to operate, support, and maintain a deployed platform.',
         'To be verified', 'To be verified'],
        ['Finance or Revenue Office',
         'Assumed to be relevant to fee collection records and to the tax inquiry and tax payment shared feature.',
         'To be verified', 'To be verified'],
    ],
    col_widths=[1.6, 2.4, 1.0, 1.3]
)

add_heading('5.3 Stakeholder Analysis', 2)
add_paragraph(
    'Influence and interest are qualitative estimates (High, Medium, Low) used for planning. '
    'They are working assumptions. [A-2]')
add_paragraph('Table 5. Stakeholder analysis (working estimates)', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Stakeholder', 'Role in relation to the system', 'Interest', 'Influence', 'Engagement approach'],
    [
        ['Citizens',                           'Request services, upload documents, pay, track',   'High',   'Medium',       'Questionnaire; usability testing'],
        ['Business owners',                    'Request business services, renew licenses',          'High',   'Medium',       'Interview or questionnaire; usability testing'],
        ['Job seekers',                        'Register, obtain and renew cards',                  'High',   'Low to Medium','Questionnaire; usability testing'],
        ['Government officers',                'Review and decide on applications',                 'High',   'High',         'Interviews; involve in design review'],
        ['System administrators',              'Manage users, services, settings',                  'High',   'High',         'Consult on management and security needs'],
        ['Department heads',                   'Oversee workload and decisions',                    'High',   'High',         'Interviews on approval and reporting needs'],
        ['Proposed service offices (four)',    'Own the service areas of the four modules',          'High',   'High',         'Verify names and roles; interviews'],
        ['City administration management',     'Policy, approval, oversight',                       'Medium', 'High',         'Keep informed; align with official goals'],
        ['IT Department / Technical Support',  'Operate and maintain',                              'Medium', 'Medium',       'Interview on deployment and support'],
        ['Finance or Revenue Office',          'Fees and tax-related records',                      'Medium', 'High',         'Verify role; consult on payment and tax inquiry needs'],
        ['Banks and payment providers',        'Would process real payments in future',             'Low',    'Medium',       'Define a simulated interface'],
        ['Other agencies (land, ID, tax)',     'Hold related records',                              'Low',    'Medium',       'Define simulated data sources'],
        ['Data protection regulators',         'Set privacy and security rules',                    'Medium', 'High',         'Verify applicable rules [V-3]'],
        ['Project team and instructor',        'Design, build, evaluate',                           'High',   'High',         'Regular reviews'],
    ],
    col_widths=[1.5, 1.8, 0.7, 0.8, 1.5]
)

add_heading('5.4 Influence and Interest Grid', 2)
add_paragraph(
    'Figure 1 groups the stakeholders by their estimated influence and interest. The placement '
    'follows the working estimates in Table 5 and is not based on measured data.')
# ASCII influence-interest grid
grid_text = (
    'Figure 1. Influence and Interest Grid (working estimates)\n\n'
    '  HIGH  |  Manage closely:              |  Keep satisfied:               |\n'
    'INFLUENCE|  Government Officers          |  City Administration Mgmt      |\n'
    '        |  System Administrators        |  Finance / Revenue Office      |\n'
    '        |  Department Heads             |  Data Protection Regulators    |\n'
    '        |  Proposed Service Offices     |                                |\n'
    '        |  Project Team & Instructor    |                                |\n'
    '  ------+-------------------------------+--------------------------------+\n'
    '   LOW  |  Monitor:                     |  Keep informed:                |\n'
    'INFLUENCE|  Banks & Payment Providers   |  Citizens                      |\n'
    '        |  Other Gov. Agencies          |  Business Owners               |\n'
    '        |                               |  Job Seekers                   |\n'
    '        |                               |  IT Support                    |\n'
    '        +-------------------------------+--------------------------------+\n'
    '                   LOW INTEREST                    HIGH INTEREST'
)
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(4)
p.paragraph_format.space_after  = Pt(8)
run = p.add_run(grid_text)
run.font.name = 'Courier New'
run.font.size = Pt(9)
add_caption('Figure 1. Stakeholder Influence and Interest Grid (working estimates)')

add_heading('5.5 Stakeholder Concerns and Risks', 2)
add_paragraph('Table 6. Possible stakeholder concerns', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Stakeholder', 'Possible concern'],
    [
        ['Citizens and businesses',         'Difficulty of use, loss of documents, privacy of personal data, trust in online payment.'],
        ['Officers and department heads',   'Extra workload during change, unclear responsibilities, errors in digital records.'],
        ['Administrators and IT support',   'Security, system reliability, user management effort, maintenance.'],
        ['Finance or Revenue Office',       'Accuracy of payment and tax-related records, separation between sample and real data.'],
        ['Management',                      'Cost, compliance with regulations, accountability.'],
        ['All',                             'Unauthorized access to data, system downtime.'],
    ],
    col_widths=[2.0, 4.3]
)


# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 6 – PROPOSED STAKEHOLDER VALIDATION PLAN
# ══════════════════════════════════════════════════════════════════════════════
add_heading('6. Proposed Stakeholder Validation Plan', 1)
add_paragraph(
    'Status of this section: The interviews and questionnaires described below are proposed '
    'validation activities. None of them has been carried out. Nothing in this report is a result '
    'of interviews, questionnaires, or surveys. The findings, if the activities are later carried '
    'out, will be recorded separately.', italic=True)

add_heading('6.1 Purpose', 2)
add_paragraph(
    'The plan aims to validate two groups of items: [V-1], the actual problems of current service '
    'delivery in Adama, and [V-2], the real needs and priorities of each stakeholder group. '
    'It is kept simple and suitable for a student project.')

add_heading('6.2 Proposed Participant Groups and Methods', 2)
add_paragraph('Sample sizes are indicative planning assumptions only, not requirements. [A-11]')
add_paragraph('Table 7. Proposed validation activities by participant group', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Group', 'Proposed method', 'Indicative sample', 'Main topics', 'Items validated'],
    [
        ['Citizens',
         'Short questionnaire (paper or online)', 'About 20 to 30',
         'Difficulties with current services, device and internet access, preferred features', 'V-1, V-2, A-6'],
        ['Business owners',
         'Short interview or questionnaire', 'About 5 to 8',
         'Business-related service experience, documents, payment, tracking', 'V-1, V-2'],
        ['Government officers',
         'Semi-structured interview', 'About 3 to 5 across offices, if access is allowed',
         'Review steps, document checking, workload, record keeping', 'V-1, V-2, V-4'],
        ['Department heads',
         'Semi-structured interview', 'One per proposed office, if access is allowed',
         'Approvals, reporting needs, responsibilities of the office', 'V-2, V-4, V-7'],
        ['IT support staff',
         'Short interview', 'About 1 to 2',
         'Deployment, support, security, backup, technical capacity', 'V-2, A-1, A-10'],
    ],
    col_widths=[1.1, 1.3, 1.1, 1.8, 0.95]
)

add_heading('6.3 Sample Questions', 2)
add_paragraph('Citizens and business owners', bold=True, space_after=2)
for q in [
    'Which government services have you needed recently, and how did you request them?',
    'What was the most difficult or time-consuming part of the process?',
    'How do you currently find out which documents or steps are required?',
    'Would you use an online service from home? What device and internet access do you normally have?',
    'Which features would be most useful: online submission, status tracking, notifications, online payment?',
]:
    add_bullet(q)

add_paragraph('Government officers and department heads', bold=True, space_after=2, space_before=4)
for q in [
    'How do you currently receive, check, and record applications?',
    'What are the most common reasons for requesting corrections?',
    'What information would you need on a dashboard to do your work?',
    'What reports do you need about workload or completed applications?',
    'What concerns do you have about working with an online system?',
]:
    add_bullet(q)

add_paragraph('IT support staff', bold=True, space_after=2, space_before=4)
for q in [
    'What technical environment and skills are available to operate a web application?',
    'What are the main security and data protection concerns?',
    'How are data backups and system support usually handled?',
]:
    add_bullet(q)

add_heading('6.4 Ethical and Practical Considerations', 2)
for item in [
    'Participation is voluntary, and participants are informed of the purpose of the study.',
    'Responses are anonymous, and no identification numbers or confidential records are collected.',
    'Permission from the instructor and the relevant offices is needed before contacting staff. [V-9]',
    'Where access is not granted, the team will use the instructor\'s guidance, public information, '
    'and observation of the existing platform instead, and will state this limitation in the report.',
]:
    add_bullet(item)

add_heading('6.5 Proposed Procedure and Status', 2)
for item in [
    'Prepare the questionnaire and interview guide and review them with the instructor.',
    'Obtain permission and arrange participants. [V-9]',
    'Pilot the instruments with a small number of people.',
    'Carry out the activities and record responses without personal identifiers.',
    'Analyse the responses and update the needs and the status of V-1 and V-2.',
]:
    add_bullet(item)

add_paragraph('Table 8. Validation status register (current status)', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Item', 'Description', 'Activity', 'Status'],
    [
        ['V-1', 'Actual problems of current service delivery in Adama',
         'Questionnaires and interviews (proposed)', 'Not started'],
        ['V-2', 'Real needs and priorities of each stakeholder group',
         'Questionnaires and interviews (proposed)', 'Not started'],
    ],
    col_widths=[0.5, 2.3, 2.3, 1.2]
)


# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 7 – STAKEHOLDER NEEDS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('7. Stakeholder Needs', 1)
add_paragraph(
    'Needs are stated at the stakeholder level, in plain language, and are not yet formal '
    'requirements. They will be converted into measurable requirements in Phase 2 [2]. '
    'All needs are subject to validation. [V-2]')

add_heading('7.1 Citizens, Business Owners, and Job Seekers', 2)
add_paragraph('Table 9. Needs of citizens, business owners, and job seekers', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID', 'Need'],
    [
        ['N-C1',  'Create an account and log in securely.'],
        ['N-C2',  'Find services and see clearly what is required (documents, fees, steps).'],
        ['N-C3',  'Submit applications and upload documents online.'],
        ['N-C4',  'Pay applicable fees through a simple process (simulated in the prototype).'],
        ['N-C5',  'Check tax obligations and pay taxes through a simple process (simulated in the prototype).'],
        ['N-C6',  'Track the status of each application and see its history.'],
        ['N-C7',  'Receive notifications about changes, corrections, and decisions.'],
        ['N-C8',  'Correct and resubmit an application when requested.'],
        ['N-C9',  'Receive and download issued documents, certificates, licenses, or cards.'],
        ['N-C10', 'Verify the authenticity of a document issued by the platform.'],
        ['N-C11', 'Use the system easily on a computer or mobile browser.'],
        ['N-C12', 'Be confident that personal data are protected.'],
    ],
    col_widths=[0.7, 5.6]
)

add_heading('7.2 Government Officers and Department Heads', 2)
add_paragraph('Table 10. Needs of officers and department heads', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID', 'Need'],
    [
        ['N-O1', 'See a list of applications assigned to or available for their office.'],
        ['N-O2', 'View application data and uploaded documents in one place.'],
        ['N-O3', 'Request corrections with a clear message to the applicant.'],
        ['N-O4', 'Approve or reject an application with a recorded reason.'],
        ['N-O5', 'Issue outputs such as certificates, licenses, or cards.'],
        ['N-O6', 'See the status of payments related to an application.'],
        ['N-O7', 'Track their own workload; department heads reassign work and see summaries.'],
    ],
    col_widths=[0.7, 5.6]
)

add_heading('7.3 System Administrators, IT Support, and Finance or Revenue Office', 2)
add_paragraph('Table 11. Needs of administrators, IT support, and finance or revenue staff', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID', 'Need'],
    [
        ['N-A1', 'Create and manage user accounts, roles, and offices.'],
        ['N-A2', 'Configure services, fees, and required document lists without changing code.'],
        ['N-A3', 'View an audit record of important actions.'],
        ['N-A4', 'See summary statistics about applications, payments, and processing.'],
        ['N-A5', 'Operate and maintain the system reliably, including backups.'],
        ['N-I1', 'Receive clear documentation for deployment, support, and recovery (IT support, proposed).'],
        ['N-F1', 'View payment records and the status of tax payments, simulated in the prototype (Finance or Revenue Office, proposed).'],
    ],
    col_widths=[0.7, 5.6]
)

add_heading('7.4 City Administration Management', 2)
add_paragraph('Table 12. Needs of city administration management', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID', 'Need'],
    [
        ['N-M1', 'Consistent and transparent service delivery.'],
        ['N-M2', 'Overview reports for monitoring service performance.'],
        ['N-M3', 'A system that can later be extended with new services and real integrations.'],
    ],
    col_widths=[0.7, 5.6]
)

add_heading('7.5 Preliminary Prioritization', 2)
add_paragraph(
    'The MoSCoW method is used as a preliminary guide, to be finalized in Phase 2.')
add_paragraph('Table 13. Preliminary needs prioritization', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Priority', 'Needs'],
    [
        ['Must have',               'N-C1 to N-C9, N-C12, N-O1 to N-O5, N-A1 to N-A3'],
        ['Should have',             'N-C10, N-C11, N-O6, N-O7, N-A4, N-A5, N-F1'],
        ['Could have',              'N-M2 and extended reporting, N-I1'],
        ['Later (future)',          'Real banking and agency integration, additional languages, advanced analytics'],
    ],
    col_widths=[1.5, 4.8]
)


# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 8 – CONCEPT OF OPERATIONS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('8. Concept of Operations (High-Level)', 1)

add_heading('8.1 Purpose of this ConOps', 2)
add_paragraph(
    'A concept of operations describes the proposed system from the point of view of its users and '
    'operators [3]. This section is a simple, high-level ConOps. It explains how citizens, government '
    'officers, and administrators are expected to use the platform. Detailed use cases and technical '
    'design are left for Phase 2 and the design phases. All process steps are proposed and are not '
    'official procedures. [V-4]')

add_heading('8.2 Operational Overview', 2)
add_paragraph(
    'The platform is a web application used through a browser. Users sign in with a role-specific '
    'account. Citizens submit and follow requests, officers process them, and administrators manage '
    'the platform. External systems such as banks, government records, and message services are '
    'simulated in the prototype (D3, D6). Figure 2 shows the operational context.')

ctx_text = (
    'Figure 2. Operational Context Diagram\n\n'
    '  +------------------+       +------------------------------------+\n'
    '  |   CITIZENS /     |<----->|                                    |\n'
    '  |  BUSINESS OWNERS |       |   ADAMA E-GOV SERVICE PLATFORM     |\n'
    '  |  JOB SEEKERS     |       |   (Modular Monolith Web App)       |\n'
    '  +------------------+       |                                    |\n'
    '                             |  +----------+  +----------------+  |\n'
    '  +------------------+       |  | Shared   |  | Module 1:      |  |\n'
    '  | GOVERNMENT       |<----->|  | Services |  | Business Reg.  |  |\n'
    '  | OFFICERS /       |       |  |          |  +----------------+  |\n'
    '  | DEPT HEADS       |       |  |  Auth    |  | Module 2:      |  |\n'
    '  +------------------+       |  |  Apps    |  | Land & Prop.   |  |\n'
    '                             |  |  Docs    |  +----------------+  |\n'
    '  +------------------+       |  |  Notif.  |  | Module 3:      |  |\n'
    '  | SYSTEM           |<----->|  |  Payment |  | Employment     |  |\n'
    '  | ADMINISTRATORS   |       |  |  Tax Inq.|  +----------------+  |\n'
    '  +------------------+       |  |  Audit   |  | Module 4:      |  |\n'
    '                             |  +----------+  | Doc & Cert.    |  |\n'
    '  - - - - - - - - -          |               +----------------+  |\n'
    '  | Simulated:      |        +------------------------------------+\n'
    '  | Payment Gateway |\n'
    '  | Gov. Databases  |\n'
    '  | Email/SMS       |\n'
    '  - - - - - - - - -\n'
    '  (dashed = simulated external systems)'
)
p = doc.add_paragraph()
run = p.add_run(ctx_text)
run.font.name = 'Courier New'
run.font.size = Pt(8)
add_caption('Figure 2. Operational context of the platform (simulated external systems shown dashed)')

add_heading('8.3 Use by Citizens, Business Owners, and Job Seekers', 2)
for item in [
    'Register for an account and log in.',
    'Browse the service catalog and read the description, required documents, and fee of a service (sample values in the prototype).',
    'Fill in the service form, upload documents, and submit.',
    'Pay the applicable fee through the simulated payment service.',
    'Follow the application status and history, and receive notifications.',
    'Correct and resubmit the application if the officer requests a correction.',
    'Receive the result, such as an issued document or confirmation, and view or download it.',
    'Check tax obligations and make a simulated tax payment through the shared payment feature.',
]:
    add_bullet(item)

add_heading('8.4 Use by Government Officers and Department Heads', 2)
for item in [
    'Log in to the officer dashboard of the relevant office.',
    'See the list of applications assigned to or available for that office.',
    'Open an application and review its data, documents, and payment status.',
    'Request a correction, approve, or reject the application, recording a reason.',
    'Issue the output for approved applications.',
    'Department heads additionally reassign applications and view summaries of the workload of their office.',
]:
    add_bullet(item)

add_heading('8.5 Use by System Administrators', 2)
for item in [
    'Log in to the administrative dashboard.',
    'Create and manage user accounts, roles, and offices.',
    'Configure services, fees, and required document lists (sample values).',
    'Review the audit record and summary statistics.',
    'Support routine operation, including backup and recovery (details in later phases).',
]:
    add_bullet(item)

add_heading('8.6 Shared Features', 2)
for item in [
    'Application management: one common process for all services: submission, review, correction, decision, and tracking.',
    'Document management: upload, storage, viewing, and replacement of documents.',
    'Notifications: in-app messages when an application changes status. Email is optional or simulated.',
    'Payments: a simulated payment service that records transactions and receipts for service fees.',
    'Tax inquiry and simulated tax payment: a shared feature (D2) that shows sample tax records to a user and allows a simulated payment. The prototype uses no real tax data and does not implement tax assessment. [A-8]',
]:
    add_bullet(item)

add_heading('8.7 Proposed First Prototype Services', 2)
add_paragraph(
    'The first prototype will implement one complete service from each module. The selection is '
    'proposed and is subject to instructor approval. [A-3] The service descriptions are high-level '
    'and use sample values only.')
add_paragraph('Table 14. Proposed first prototype services', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Module', 'First service', 'High-level intended operation in the prototype', 'Reason for selection'],
    [
        ['1. Business Registration and Licensing', 'New Business Registration',
         'An applicant submits business details and sample documents; an officer reviews and approves or rejects; an approved application creates a sample business record.',
         'Clear start-to-end flow, basis for later licensing services'],
        ['2. Land and Property Services', 'Land Information Request',
         'A user requests information about a sample land record; an officer prepares a response.',
         'Simpler than ownership transfer; no change to records'],
        ['3. Employment and Job Seeker Services', 'Job Seeker Registration',
         'A citizen registers a job seeker profile; an officer reviews and approves it.',
         'Basis for card issuance and renewal'],
        ['4. Document and Certificate Services', 'Certificate Request',
         'A user requests a certificate type; an officer reviews and issues a sample certificate with a reference code.',
         'Shows document output and verification'],
    ],
    col_widths=[1.4, 1.3, 2.3, 1.3]
)

add_heading('8.8 Operational Environment and Limits', 2)
for item in [
    'Users access the platform through a standard web browser on a computer or phone. [A-6]',
    'The prototype is demonstrated in a controlled environment with sample data only. [A-4]',
    'Support, maintenance, failure reporting (FRACAS), and evolution are described in later phases of the life cycle.',
]:
    add_bullet(item)


# ══════════════════════════════════════════════════════════════════════════════
#  SECTIONS 9-12
# ══════════════════════════════════════════════════════════════════════════════
add_heading('9. System Scope and Boundaries', 1)
add_heading('9.1 System of Interest', 2)
add_paragraph('The system of interest is the Adama E-Government Service Platform (prototype), a centralized web application built as a modular monolith. It consists of shared services and four service modules.')

add_heading('9.2 In Scope', 2)
add_paragraph('Shared services', bold=True, space_after=2)
for item in [
    'User registration, authentication, and role-based access.',
    'Application management (a generic submission, review, correction, decision, and tracking workflow).',
    'Document management, including generation of issued documents with a verification reference.',
    'Notifications (in-app; email simulated or optional).',
    'Simulated payment processing for service fees.',
    'Basic tax inquiry and simulated tax payment as a shared feature (D2).',
    'Audit log and administrative functions.',
]:
    add_bullet(item)
add_paragraph('Service modules', bold=True, space_after=2, space_before=4)
add_paragraph('Table 15. Modules, full service list, and first prototype services', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Module', 'Services of the proposed system', 'First prototype service (proposed)'],
    [
        ['1. Business Registration and Licensing', 'New business registration, business license application, renewal, amendment', 'New Business Registration'],
        ['2. Land and Property Services', 'Land registration, ownership transfer, land information requests, property document requests', 'Land Information Request'],
        ['3. Employment and Job Seeker Services', 'Job seeker registration, card issuance, card renewal, employment information management', 'Job Seeker Registration'],
        ['4. Document and Certificate Services', 'Certificate requests, document verification, replacement of lost documents, application tracking', 'Certificate Request'],
    ],
    col_widths=[1.6, 2.6, 2.1]
)
add_paragraph('User groups: citizens and business owners; government officers, including department heads; and system administrators.')

add_heading('9.3 Out of Scope (for the prototype)', 2)
for item in [
    'Real payment gateway or banking integration.',
    'Real connection to government databases (identity, land, tax, business registers).',
    'Legally binding digital signatures or sealing.',
    'Native mobile applications and offline operation.',
    'Real SMS delivery.',
    'A separate, full tax administration module (assessment, objections, penalties).',
    'Official legal review or certification of the system.',
    'Services other than the first four, which remain part of the planned system and future work.',
]:
    add_bullet(item)

add_heading('9.4 System Boundary and External Interfaces', 2)
add_paragraph('Table 16. External entities and their treatment', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['External entity', 'Relationship', 'Treatment in this project'],
    [
        ['Citizens, business owners, job seekers', 'Use the platform', 'Test users of the prototype'],
        ['Government officers', 'Use the platform', 'Test users of the prototype'],
        ['System administrators', 'Use the platform', 'Test users of the prototype'],
        ['Banks and payment providers', 'Would process real payments', 'Simulated payment service'],
        ['Identity, land, business, and tax authorities', 'Would provide or receive records', 'Simulated or manually entered sample data'],
        ['Email or SMS provider', 'Would send messages', 'Simulated message log; email optional'],
    ],
    col_widths=[2.0, 1.8, 2.5]
)

add_heading('9.5 Data Used in the Prototype', 2)
add_paragraph('All data used for testing and demonstration will be sample or dummy data. No real personal, business, land, or tax records will be used. [A-4]')

add_heading('10. Assumptions and Items to Verify', 1)
add_heading('10.1 Assumptions', 2)
add_paragraph('The following assumptions are made because official information was not available to this report. Each must be confirmed or corrected.')
add_paragraph('Table 17. Assumptions', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID', 'Assumption', 'How to confirm'],
    [
        ['A-1','The city administration has, or could have, technical staff able to operate a web application.','Consult the administration, IT support, or instructor'],
        ['A-2','Influence and interest levels of stakeholders are reasonable planning estimates.','Validate through stakeholder interviews'],
        ['A-3','The first prototype services proposed in Section 8.7 are suitable and will be approved by the instructor.','Instructor approval'],
        ['A-4','Only sample or dummy data will be used in the prototype.','Confirm with the instructor'],
        ['A-5','Service fees, required documents, and approval steps shown in the prototype are sample values, not official ones.','Replace with official values if available'],
        ['A-6','Citizens have access to a device with a web browser and an internet connection.','Validate through the questionnaire'],
        ['A-7','English is used as the interface language of the prototype.','Confirm the language requirement'],
        ['A-8','The tax inquiry feature uses seeded sample tax records, not real tax data.','Confirm with the instructor'],
        ['A-9','A simulated payment is acceptable as evidence of the payment workflow for academic evaluation.','Confirm with the instructor'],
        ['A-10','The team has, or can acquire, the skills needed for the selected technology.','Team skills check'],
        ['A-11','The indicative sample sizes in Section 6 are suitable for a student project.','Confirm with the instructor'],
        ['A-12','The proposed offices in Section 5.2.1 are working labels; official names and responsibilities may differ.','Verify with official sources [V-7]'],
        ['A-13','IEEE citation style is used unless the university specifies another style.','Confirm with the instructor [V-8]'],
        ['A-14','The ConOps is high-level and may change after validation and in Phase 2.','Review in Phase 2'],
    ],
    col_widths=[0.5, 3.4, 2.4]
)

add_heading('10.2 Items Requiring Verification', 2)
add_paragraph('Table 18. Items requiring verification', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID', 'Item to verify', 'Status'],
    [
        ['V-1','Actual problems of current service delivery in Adama.','Not started (Section 6)'],
        ['V-2','Real needs and priorities of each stakeholder group.','Not started (Section 6)'],
        ['V-3','Data protection, e-service, and digital signature rules that apply in Ethiopia.','Not started'],
        ['V-4','Official procedures, required documents, and fees of each selected service.','Not started'],
        ['V-5','Whether the existing Adama E-Service Platform may be reviewed or demonstrated for reference.','Not started'],
        ['V-6','Project dates and deliverable schedule.','Not started'],
        ['V-7','Official names and responsibilities of the proposed offices.','Not started'],
        ['V-8','Report template, numbering, and citation style required by the instructor or university.','Not started'],
        ['V-9','Permission and ethical conditions for interviews and questionnaires.','Not started'],
    ],
    col_widths=[0.5, 4.0, 1.8]
)

add_heading('11. Constraints and Risks', 1)
add_heading('11.1 Project Constraints', 2)
add_paragraph('Table 19. Project constraints', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Type', 'Constraint'],
    [
        ['Time','The project must be completed within the academic period and deliverables schedule. [V-6]'],
        ['Resources','The project is carried out by students, with limited team size and budget.'],
        ['Methodology','The Systems Engineering life cycle defined by the university guidelines must be followed.'],
        ['Technology','Open-source or freely available tools are preferred, given the budget.'],
        ['Scope','A working prototype only, with at least one complete service per module.'],
        ['Integration','External government and banking integrations cannot be real.'],
        ['Data','No real personal or official data may be used. [A-4]'],
        ['Information access','Official procedures, statistics, and office contacts may not be available to students.'],
    ],
    col_widths=[1.3, 5.0]
)

add_heading('11.2 System Constraints (High-Level)', 2)
add_paragraph('Table 20. System constraints', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Type', 'Constraint'],
    [
        ['Architecture','A modular monolith, as decided (D4).'],
        ['Platform','A web application accessible through standard browsers.'],
        ['Security','Secure authentication and role-based access must be included.'],
        ['Payments','Simulated only (D3).'],
        ['Usability','The system must be easy to use for non-technical users.'],
        ['Maintainability','Services should be added through configuration and modules, not redesign.'],
    ],
    col_widths=[1.3, 5.0]
)

add_heading('11.3 Preliminary Risks', 2)
add_paragraph('Table 21. Preliminary risks', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Risk', 'Possible effect', 'Preliminary response'],
    [
        ['Scope grows too large','Prototype not completed','Fix the scope to one complete service per module first'],
        ['Official procedure information unavailable','Service logic is inaccurate','Use clearly labelled sample values'],
        ['Stakeholders unavailable for interviews','Needs not validated','Use instructor guidance, public information, and observation; state the limitation'],
        ['Permission for validation not granted','Validation plan cannot be carried out','Use an alternative method and record the limitation'],
        ['Team skill gaps','Delays','Choose a familiar technology stack'],
        ['Security weaknesses','Data exposure','Apply basic secure design and testing'],
        ['Unrealistic expectations of the prototype','Misunderstanding of results','State limitations clearly in the report'],
    ],
    col_widths=[2.0, 1.8, 2.5]
)

add_heading('12. Phase 1 Summary and Link to Phase 2', 1)
add_paragraph(
    'This phase has defined the background, problem, purpose, and objectives of the project; identified '
    'its stakeholders including proposed offices; proposed a plan to validate stakeholder information; '
    'described stakeholder needs; outlined a high-level concept of operations; and set out the scope, '
    'boundaries, assumptions, and constraints. The approved decisions D1 to D12 have been applied '
    'throughout. No validation activity has been carried out yet.')
add_paragraph('The outputs of Phase 1 that feed Phase 2 (Requirements Engineering) are:')
for item in [
    'The stakeholder list, including proposed offices, and the stakeholder analysis (Section 5).',
    'The proposed validation plan and the validation status register (Section 6).',
    'The stakeholder needs with preliminary priorities (Section 7).',
    'The high-level ConOps and the proposed first prototype services (Section 8).',
    'The scope, boundary, and external interfaces (Section 9).',
    'The assumptions, items to verify, constraints, and risks (Sections 10 and 11).',
]:
    add_bullet(item)
add_paragraph('Phase 2 follows immediately in this combined report.')
add_page_break()


# ══════════════════════════════════════════════════════════════════════════════
#  PHASE 2 BANNER
# ══════════════════════════════════════════════════════════════════════════════
p = add_paragraph('PHASE 2: REQUIREMENTS ENGINEERING', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, space_after=12)
p.runs[0].font.size = Pt(13)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 13 – INTRODUCTION TO REQUIREMENTS ENGINEERING
# ══════════════════════════════════════════════════════════════════════════════
add_heading('13. Introduction to Requirements Engineering', 1)
add_paragraph(
    'Requirements Engineering (RE) is the process of defining, documenting, and maintaining '
    'requirements. It transforms the stakeholder needs identified in Phase 1 into a precise, '
    'verifiable specification that guides design and implementation [2]. This phase applies RE '
    'to the Adama E-Government Service Platform, deriving system requirements from the Phase 1 '
    'outputs: stakeholder needs N-C1 to N-C12, N-O1 to N-O7, N-A1 to N-A5, N-I1, N-F1, '
    'N-M1 to N-M3, the ConOps, the scope definition, and the approved decisions D1 to D12.')
add_paragraph(
    'The RE approach follows ISO/IEC/IEEE 29148:2018 [2] adapted for the academic context. '
    'Requirements are classified as functional, non-functional, interface, or data requirements '
    'and assigned unique identifiers. Each requirement is stated with a description, priority, '
    'and verification method. Where official Adama government procedures, fees, or office names '
    'are unknown, requirements reference the relevant assumption or verification item from Phase 1 '
    'rather than inventing specifics.')
add_paragraph('Requirement sources used in this phase:')
for item in [
    'Phase 1 stakeholder needs (N-C1 to N-M3).',
    'Phase 1 approved decisions (D1 to D12).',
    'Phase 1 ConOps, scope, and boundary (Sections 8 and 9).',
    'Phase 1 assumptions (A-1 to A-14) and verification items (V-1 to V-9).',
    'General knowledge of secure web application design and public service platforms.',
    'ISO/IEC/IEEE 15288 [1] and ISO/IEC/IEEE 29148 [2].',
]:
    add_bullet(item)
add_paragraph(
    'All requirements in this phase are preliminary. They are subject to revision after stakeholder '
    'validation activities V-1 and V-2 have been carried out and after instructor review.')

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 14 – STAKEHOLDER REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('14. Stakeholder Requirements', 1)
add_paragraph(
    'This section restates each stakeholder group\'s expectations in operational terms, expanding '
    'the Phase 1 needs into more specific statements that will drive the system requirements in '
    'Section 15. These are still stakeholder-level statements, not yet measurable system requirements.')

add_heading('14.1 Citizens and Business Owners', 2)
add_paragraph(
    'Citizens and business owners expect a single web portal where they can register once and use '
    'one account to access all available government services. They expect to find each service '
    'clearly described, with a plain-language list of required documents, sample fees marked as '
    'sample values, and step-by-step instructions. They need to complete application forms online, '
    'attach digital copies of supporting documents, and submit without visiting an office. After '
    'submission they expect a unique reference number, a simulated payment mechanism for applicable '
    'fees, real-time status updates, and automatic in-app notifications at every significant change. '
    'When an officer requests a correction they expect a clear explanation and the ability to resubmit. '
    'Upon approval they expect to view, download, and share the issued document or certificate. '
    'They also expect a tax obligations page that shows sample obligations and allows simulated payment. '
    'All interactions must feel straightforward on a mobile browser. Personal data must be handled '
    'securely and not shared with unauthorized parties.')

add_heading('14.2 Job Seekers', 2)
add_paragraph(
    'Job seekers share the general citizen expectations and additionally require a dedicated profile '
    'for employment-related information. They expect to register a job seeker profile, have it '
    'reviewed and approved by the relevant office, receive a job seeker card reference, and later '
    'renew or update it. They expect their profile data to be accurate, private, and updatable.')

add_heading('14.3 Government Officers', 2)
add_paragraph(
    'Government officers expect a dashboard scoped to their assigned office that shows only the '
    'applications relevant to their role. They need to open an application and see all submitted '
    'data, uploaded documents, and payment status in one view without navigating between screens. '
    'They need clear action buttons to request a correction with a written reason, approve, or '
    'reject with a recorded reason. They expect the system to generate the appropriate output '
    'document automatically upon approval. They need to filter and sort applications by date, '
    'status, and type. The system must enforce that only authorized officers can act on applications '
    'assigned to their module.')

add_heading('14.4 Department Heads', 2)
add_paragraph(
    'Department heads share the officer expectations and additionally need visibility across all '
    'applications in their department. They need to reassign applications between officers, view '
    'workload summaries, and generate simple progress reports. They must be able to override or '
    'escalate decisions within their authority.')

add_heading('14.5 System Administrators', 2)
add_paragraph(
    'System administrators expect full control over user accounts, roles, and office assignments '
    'without needing to edit code or the database directly. They must be able to add new services, '
    'configure the required document list and sample fee for each service, enable or disable services, '
    'and assign services to offices. They need a searchable audit log of all significant system '
    'events. They need summary statistics on application volumes, processing times, and payment '
    'totals. They must be able to perform or trigger data backups and restore from them.')

add_heading('14.6 IT Support', 2)
add_paragraph(
    'IT support staff expect clear technical documentation covering deployment, environment '
    'configuration, database setup, backup and restore procedures, and common failure scenarios. '
    'They expect the application to log errors in a structured way. This group is proposed and '
    'subject to verification. [A-1] [N-I1]')

add_heading('14.7 Finance or Revenue Office', 2)
add_paragraph(
    'The Finance or Revenue Office (proposed, [A-12]) expects to view records of simulated service '
    'fee payments and simulated tax payments, clearly labelled as sample data. They need to '
    'distinguish paid, pending, and failed simulated transactions. Real financial integration is '
    'out of scope (D3). [N-F1]')

add_heading('14.8 City Administration Management', 2)
add_paragraph(
    'City administration management expects consistent, transparent, and auditable service delivery. '
    'They need periodic summary reports on volumes and status of requests across all modules. '
    'They expect the platform to be extensible so that new services and eventual real integrations '
    'can be added without rebuilding the system. [N-M1 to N-M3]')

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 15 – SYSTEM REQUIREMENTS  (15.1 Functional)
# ══════════════════════════════════════════════════════════════════════════════
add_heading('15. System Requirements', 1)
add_paragraph(
    'Requirements below use the following identifiers: SYS-FR for functional, SYS-NFR for '
    'non-functional, SYS-INT for interface, SYS-DATA for data. Priority uses MoSCoW notation '
    '(M = Must Have, S = Should Have, C = Could Have, W = Won\'t Have in first prototype). '
    'Verification method abbreviations: T = Test, D = Demonstration, I = Inspection, A = Analysis.')

add_heading('15.1 Functional Requirements', 2)

# ── Authentication & Accounts ─────────────────────────────────────────────────
add_heading('15.1.1 Authentication and Account Management', 3)
add_paragraph('Table 22. Functional requirements – Authentication and accounts', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-001','The system shall allow any visitor to register a citizen account by providing full name, email address, password, and phone number. The email address shall be unique across all accounts.','M','T'],
        ['SYS-FR-002','The system shall hash passwords using bcrypt before storing them. Plain-text passwords shall never be stored or logged.','M','I,T'],
        ['SYS-FR-003','The system shall authenticate registered users by verifying the submitted password against the stored hash and issuing a secure session cookie upon success.','M','T'],
        ['SYS-FR-004','The system shall enforce role-based access control. The defined roles are: Citizen, Government Officer, Department Head, and System Administrator. A user may hold exactly one role.','M','T'],
        ['SYS-FR-005','The system shall allow authenticated users to log out, which invalidates the server-side session immediately.','M','T'],
        ['SYS-FR-006','The system shall allow an authenticated user to view and update their own profile information excluding their role and ID.','M','D'],
        ['SYS-FR-007','The system shall allow a user to request a password reset via their registered email address. The reset link shall expire after 60 minutes. [A-9]','S','T'],
        ['SYS-FR-008','The system shall lock an account after five consecutive failed login attempts and require an administrator to unlock it, or allow automatic unlock after 15 minutes. [A-9]','S','T'],
        ['SYS-FR-009','A System Administrator shall be able to create officer and administrator accounts, assign roles, assign offices, enable accounts, and disable accounts.','M','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Service Catalogue ─────────────────────────────────────────────────────────
add_heading('15.1.2 Service Catalogue', 3)
add_paragraph('Table 23. Functional requirements – Service catalogue', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-010','The system shall display a service catalogue listing all available services grouped by module. Each entry shall show the service name, the responsible module, and a brief description.','M','D'],
        ['SYS-FR-011','The system shall display a service detail page for each service containing: description, list of required documents, step-by-step process summary, and sample fee. Sample fees shall be labelled as sample values and not presented as official government fees.','M','D'],
        ['SYS-FR-012','A System Administrator shall be able to add, edit, enable, and disable services through the administrative interface without modifying source code.','M','D'],
        ['SYS-FR-013','A System Administrator shall be able to configure the required document list and sample fee for each service.','M','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Application Management ────────────────────────────────────────────────────
add_heading('15.1.3 Application Management', 3)
add_paragraph('Table 24. Functional requirements – Application management', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-014','An authenticated Citizen shall be able to initiate an application for any enabled service from the service catalogue.','M','D'],
        ['SYS-FR-015','The system shall allow a Citizen to save an application as a Draft before submitting it. Draft applications shall not enter the officer queue.','M','D'],
        ['SYS-FR-016','Upon submission, the system shall assign a unique, human-readable reference number to the application in the format APP-YYYY-NNNNNN where YYYY is the four-digit year and NNNNNN is a zero-padded sequential number.','M','T'],
        ['SYS-FR-017','The system shall record a full status history for every application. Each history entry shall store the previous status, the new status, the user who caused the transition, a timestamp, and an optional note.','M','T,I'],
        ['SYS-FR-018','The application statuses and their valid transitions shall be: Draft → Submitted; Submitted → Under Review; Under Review → Correction Requested | Approved | Rejected; Correction Requested → Resubmitted; Resubmitted → Under Review; Approved → Completed. No other transitions shall be permitted.','M','T'],
        ['SYS-FR-019','A Citizen shall be able to view the current status and full status history of all their own applications.','M','D'],
        ['SYS-FR-020','When an officer sets the status to Correction Requested, the system shall require the officer to enter a written correction reason. This reason shall be visible to the Citizen on the application detail page.','M','D,T'],
        ['SYS-FR-021','A Citizen shall be able to edit and resubmit an application that is in Correction Requested status. The status shall change to Resubmitted on submission.','M','D'],
        ['SYS-FR-022','A Government Officer assigned to the relevant module shall be able to view applications with status Submitted, Under Review, or Resubmitted that belong to their office.','M','D'],
        ['SYS-FR-023','A Government Officer shall be able to move an application from Submitted or Resubmitted to Under Review to signal active review.','M','D'],
        ['SYS-FR-024','A Government Officer shall be able to Approve or Reject an application in Under Review status. A rejection shall require a written reason.','M','D'],
        ['SYS-FR-025','A Department Head shall be able to perform all officer actions and additionally reassign an application to a different officer in the same office.','S','D'],
        ['SYS-FR-026','The system shall not allow a Citizen to approve, reject, or change the status of an application beyond Draft, Submitted, and Resubmitted.','M','T'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Module requirements ───────────────────────────────────────────────────────
add_heading('15.1.4 Business Registration and Licensing Module', 3)
add_paragraph('Table 25. Functional requirements – Business module', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-027','The system shall provide a New Business Registration application form collecting: business name, business type, owner full name, owner national ID (sample value), business address, and contact details.','M','D'],
        ['SYS-FR-028','On approval of a New Business Registration, the system shall create a sample business record containing the application data, an assigned sample registration number, and the approval date.','M','D,T'],
        ['SYS-FR-029','The system shall provide a Business License Application form linked to an existing approved business registration record.','S','D'],
        ['SYS-FR-030','The system shall provide a Business License Renewal form linked to an existing license record showing the current expiry date.','S','D'],
        ['SYS-FR-031','The system shall provide a Business License Amendment form for updating specific fields of an existing license record.','C','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

add_heading('15.1.5 Land and Property Services Module', 3)
add_paragraph('Table 26. Functional requirements – Land module', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-032','The system shall provide a Land Information Request form collecting: requested parcel identifier (sample value), purpose of request, and requester contact details.','M','D'],
        ['SYS-FR-033','On approval of a Land Information Request, the system shall generate a sample land information response document containing the parcel data seeded in the prototype database, the reference number, and the issuing officer.','M','D'],
        ['SYS-FR-034','The system shall provide a Land Registration application form for recording a new sample land parcel.','S','D'],
        ['SYS-FR-035','The system shall provide a Land Ownership Transfer application form linked to an existing sample parcel record.','S','D'],
        ['SYS-FR-036','The system shall provide a Property Document Request form linked to an existing sample parcel record.','C','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

add_heading('15.1.6 Employment and Job Seeker Services Module', 3)
add_paragraph('Table 27. Functional requirements – Employment module', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-037','The system shall provide a Job Seeker Registration form collecting: full name, date of birth, gender, education level, skills, work experience summary, and contact details.','M','D'],
        ['SYS-FR-038','On approval of a Job Seeker Registration, the system shall create a job seeker profile record and generate a sample job seeker card reference number.','M','D,T'],
        ['SYS-FR-039','The system shall provide a Job Seeker Card Issuance form linked to an approved job seeker profile.','S','D'],
        ['SYS-FR-040','The system shall provide a Job Seeker Card Renewal form for a card nearing or past its sample expiry date.','S','D'],
        ['SYS-FR-041','The system shall allow an officer to record updates to employment information in a job seeker profile.','C','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

add_heading('15.1.7 Document and Certificate Services Module', 3)
add_paragraph('Table 28. Functional requirements – Document and Certificate module', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-042','The system shall provide a Certificate Request form allowing a citizen to select a certificate type from a configurable list, state the purpose, and upload any required supporting documents.','M','D'],
        ['SYS-FR-043','On approval of a Certificate Request, the system shall generate a sample PDF certificate containing: certificate type, holder name, reference number, issue date, issuing officer, and a QR code that encodes a verification URL.','M','D,T'],
        ['SYS-FR-044','The system shall provide a document verification page accessible without login where any person can enter a reference number or scan a QR code and see confirmation of whether the document exists in the system and its basic details.','S','D'],
        ['SYS-FR-045','The system shall provide a Lost Document Replacement application form referencing the original document reference number and providing a reason for replacement.','S','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Document Upload ───────────────────────────────────────────────────────────
add_heading('15.1.8 Document Upload and Management', 3)
add_paragraph('Table 29. Functional requirements – Document upload', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-046','The system shall allow a Citizen to upload documents as attachments to an application. Accepted file types shall be PDF, JPEG, JPG, and PNG. Maximum file size per file shall be 5 MB. [A-9]','M','T'],
        ['SYS-FR-047','The system shall validate uploaded files for type and size on the server side and reject files that do not conform, returning an informative error message.','M','T'],
        ['SYS-FR-048','The system shall associate each uploaded file with a specific application and display the list of attached files to both the submitting Citizen and the reviewing Officer.','M','D'],
        ['SYS-FR-049','An Officer shall be able to view uploaded documents inline or download them during application review.','M','D'],
        ['SYS-FR-050','A Citizen shall be able to replace an uploaded document on a Draft or Correction Requested application before resubmission.','M','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Payments ──────────────────────────────────────────────────────────────────
add_heading('15.1.9 Simulated Payment and Tax', 3)
add_paragraph('Table 30. Functional requirements – Payment and tax', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-051','For services that require a fee, the system shall display a payment step after application submission. The step shall show the service name, the sample fee amount (labelled as a sample value), and a simulated payment form.','M','D'],
        ['SYS-FR-052','On simulated payment submission, the system shall record a payment transaction with: transaction ID, application reference, amount, currency (ETB sample), timestamp, and status (Completed). No real payment gateway shall be called (D3).','M','T,I'],
        ['SYS-FR-053','The system shall generate a sample payment receipt viewable and downloadable by the Citizen after a successful simulated payment.','M','D'],
        ['SYS-FR-054','An Officer reviewing an application shall be able to see the payment status and transaction ID associated with that application.','M','D'],
        ['SYS-FR-055','The system shall provide a Tax Obligations page for authenticated Citizens showing sample tax records seeded in the database. The page shall clearly state that the data is sample data and not connected to any official tax authority. [A-8]','M','D,I'],
        ['SYS-FR-056','A Citizen shall be able to make a simulated tax payment against a sample tax obligation record. The system shall record the simulated payment and update the obligation status to Paid (simulated).','M','D'],
        ['SYS-FR-057','The Finance or Revenue Office role (proposed) shall have a view of all simulated payment and tax payment records, filterable by date and type.','S','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Notifications ─────────────────────────────────────────────────────────────
add_heading('15.1.10 Notifications', 3)
add_paragraph('Table 31. Functional requirements – Notifications', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-058','The system shall create an in-app notification for the application owner at each of the following status transitions: Submitted, Under Review, Correction Requested, Approved, Rejected, Completed.','M','T'],
        ['SYS-FR-059','The system shall display unread notification count on the citizen and officer dashboard. Users shall be able to mark notifications as read.','M','D'],
        ['SYS-FR-060','The system shall create a notification for the citizen when a simulated payment is recorded.','M','T'],
        ['SYS-FR-061','Email notification shall be treated as a simulated or optional feature. If email is enabled, the system shall send a plain-text email to the account email address at each status transition listed in SYS-FR-058. [A-9]','S','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Officer Dashboard ─────────────────────────────────────────────────────────
add_heading('15.1.11 Officer Dashboard', 3)
add_paragraph('Table 32. Functional requirements – Officer dashboard', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-062','The officer dashboard shall display a list of applications assigned to the officer\'s office in statuses Submitted, Under Review, and Resubmitted, ordered by submission date ascending (oldest first).','M','D'],
        ['SYS-FR-063','The officer dashboard shall allow filtering applications by status and by service type.','M','D'],
        ['SYS-FR-064','An officer shall be able to open a single application and see: applicant name, service name, reference number, submission date, current status, status history, all uploaded documents, form data, and payment status.','M','D'],
        ['SYS-FR-065','The officer dashboard shall display a count of applications in each status for the officer\'s office.','S','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Administrator Dashboard ───────────────────────────────────────────────────
add_heading('15.1.12 Administrator Dashboard', 3)
add_paragraph('Table 33. Functional requirements – Administrator dashboard', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-066','The administrator dashboard shall allow creation, editing, enabling, and disabling of user accounts and assignment of roles and offices.','M','D'],
        ['SYS-FR-067','The administrator dashboard shall allow creation and editing of offices and assignment of officers to offices.','M','D'],
        ['SYS-FR-068','The administrator dashboard shall allow adding, editing, enabling, and disabling of services, and configuration of their required document lists and sample fees.','M','D'],
        ['SYS-FR-069','The system shall maintain an audit log recording: actor user ID, action type, target entity type and ID, timestamp, and IP address. The administrator shall be able to view and search the audit log.','M','D,I'],
        ['SYS-FR-070','The administrator dashboard shall show summary statistics: total applications by status, by module, and by date range; total simulated payments; and total registered users.','S','D'],
        ['SYS-FR-071','The administrator shall be able to export the audit log and application summary as a CSV file.','C','D'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ── Document Generation ───────────────────────────────────────────────────────
add_heading('15.1.13 Document Generation and Verification', 3)
add_paragraph('Table 34. Functional requirements – Document generation', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Description','Priority','Verification'],
    [
        ['SYS-FR-072','On approval of an application that produces an issued document, the system shall generate a PDF document using pdfkit. The PDF shall contain the relevant data, the platform name and reference number, the approval date, and a QR code linking to the verification page (SYS-FR-044).','M','D,T'],
        ['SYS-FR-073','The Citizen shall be able to download the generated PDF from the application detail page once the application reaches Completed status.','M','D'],
        ['SYS-FR-074','The verification page (SYS-FR-044) shall return a Not Found response for any reference number that does not exist in the system.','M','T'],
    ],
    col_widths=[1.0,4.1,0.7,0.95]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 15.2 – NON-FUNCTIONAL REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('15.2 Non-Functional Requirements', 2)
add_paragraph(
    'The targets below are appropriate for an academic prototype demonstrated in a controlled '
    'environment. They are not production-level guarantees. Where a target depends on hardware '
    'or infrastructure not yet specified, it is marked [A-9] (prototype assumption).')

add_paragraph('Table 35. Non-functional requirements', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Category','Description','Priority','Verification'],
    [
        ['SYS-NFR-001','Performance','The system shall return a response to any page request within 3 seconds under a simulated load of up to 10 concurrent users on the development machine. [A-9]','M','T'],
        ['SYS-NFR-002','Performance','File upload of a 5 MB PDF shall complete within 10 seconds on a local network. [A-9]','S','T'],
        ['SYS-NFR-003','Security','All HTTP communication shall use HTTPS in any deployed environment. The prototype on localhost may use HTTP during development.','M','I'],
        ['SYS-NFR-004','Security','Session tokens shall be transmitted only via HttpOnly, SameSite=Strict cookies. JavaScript shall not be able to read the session token.','M','I,T'],
        ['SYS-NFR-005','Security','The system shall implement CSRF protection for all state-changing requests using a synchronised token pattern.','M','I,T'],
        ['SYS-NFR-006','Security','Helmet.js shall be configured to set security-relevant HTTP headers including Content-Security-Policy, X-Frame-Options, and X-Content-Type-Options.','M','I'],
        ['SYS-NFR-007','Security','express-rate-limit shall limit authentication endpoint requests to a maximum of 10 requests per minute per IP address.','M','T'],
        ['SYS-NFR-008','Security','All user-supplied input shall be validated and sanitised on the server side using zod schemas before any database operation.','M','I,T'],
        ['SYS-NFR-009','Usability','A first-time user with basic computer literacy shall be able to complete the New Business Registration application without assistance in a task scenario of no more than 10 minutes. [A-9]','S','D'],
        ['SYS-NFR-010','Usability','All pages shall be navigable using a keyboard without a mouse.','S','D'],
        ['SYS-NFR-011','Usability','All form fields shall have visible labels and descriptive error messages when validation fails.','M','I,D'],
        ['SYS-NFR-012','Reliability','The system shall not lose an application record that has been successfully submitted. Lost records during draft state are acceptable if the browser session expires.','M','T'],
        ['SYS-NFR-013','Availability','The prototype shall be available for demonstration on-demand during the academic evaluation period. No formal uptime SLA is required. [A-9]','M','D'],
        ['SYS-NFR-014','Maintainability','Each backend module (business, land, employment, document) shall be contained in its own directory under backend/src/modules/ and shall not import directly from another module\'s directory.','M','I'],
        ['SYS-NFR-015','Maintainability','Adding a new service shall require only configuration data and a new module directory. It shall not require modification of the shared application workflow code.','S','I,A'],
        ['SYS-NFR-016','Scalability','The modular monolith architecture shall be designed so that individual modules could be extracted into separate services in future without redesigning the database schema. This is a design constraint, not a prototype implementation target.','C','A'],
        ['SYS-NFR-017','Compatibility','The frontend shall render correctly on the latest stable versions of Chrome, Firefox, and Edge. Mobile layout shall be tested on a viewport of 375 px width.','M','D'],
        ['SYS-NFR-018','Data integrity','All database writes involving application status transitions shall be performed in transactions. If any part of the transaction fails, the entire operation shall be rolled back.','M','T,I'],
        ['SYS-NFR-019','Privacy','The system shall not display one citizen\'s personal data or application data to any other citizen. Officers shall see applicant data only for applications assigned to their office.','M','T'],
        ['SYS-NFR-020','Privacy','Uploaded document files shall be stored in a server-side directory not accessible via a guessable public URL. Access shall require an authenticated request.','M','I,T'],
        ['SYS-NFR-021','Backup','The administrator shall be able to trigger a database dump to a local file. The procedure shall be documented. No automated scheduled backup is required for the prototype. [A-9]','C','D'],
        ['SYS-NFR-022','Accessibility','All images and icons that convey meaning shall have descriptive alt text. Color shall not be the only means of conveying status information.','S','I'],
    ],
    col_widths=[0.95,1.1,3.3,0.6,0.8]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 16 – INTERFACE REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('16. Interface Requirements', 1)
add_paragraph('Table 36. Interface requirements', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Interface','Description','Priority','Verification'],
    [
        ['SYS-INT-001','Citizen web interface','The citizen-facing frontend shall be a React single-page application served over HTTP/HTTPS. It shall provide service catalogue browsing, application forms, file upload, payment steps, status tracking, notifications, and profile management. All routes requiring authentication shall redirect unauthenticated users to the login page.','M','D'],
        ['SYS-INT-002','Officer web interface','The officer dashboard shall be a separate React view accessible only to users with the Officer or Department Head role. It shall show the application queue, application detail, document viewer, and action controls (review, approve, reject, request correction).','M','D'],
        ['SYS-INT-003','Administrator web interface','The administrator dashboard shall be a separate React view accessible only to users with the Administrator role. It shall provide user management, office management, service configuration, audit log search, and summary statistics.','M','D'],
        ['SYS-INT-004','Backend REST API','The frontend shall communicate with the backend exclusively through a RESTful HTTP API. All API endpoints shall return JSON. Authentication state shall be carried via the session cookie. API responses shall use standard HTTP status codes.','M','I,T'],
        ['SYS-INT-005','Database interface','The backend shall interact with the PostgreSQL database exclusively through Prisma ORM. Direct SQL queries shall not be used in business logic. Schema changes shall be managed through Prisma migrations.','M','I'],
        ['SYS-INT-006','File storage interface','Uploaded files shall be stored on the server filesystem using multer. The file storage path shall be configurable via an environment variable. The API shall return a relative path reference stored in the database.','M','I'],
        ['SYS-INT-007','Simulated payment interface','Payment processing shall be handled internally by a payment service module. No external payment gateway API shall be called. The module shall accept payment data, generate a transaction record, and return a transaction ID and status.','M','I,D'],
        ['SYS-INT-008','Simulated notification interface','In-app notifications shall be stored in the database and retrieved by the frontend on page load or on a polling interval. Email notifications, if implemented, shall use a configurable SMTP server or be logged to the console in development mode.','S','D,I'],
        ['SYS-INT-009','Document generation interface','PDF documents shall be generated server-side using pdfkit. QR codes embedded in PDFs shall be generated using the qrcode library. Generated PDFs shall be stored in the file system and a download endpoint shall serve them.','M','D,T'],
        ['SYS-INT-010','Future government agency interfaces','Integration with real government databases (identity, land register, tax authority) is out of scope for the prototype. The system shall use seeded sample data in its place. Interface points shall be clearly marked in the code as future integration stubs. [D6]','W','I'],
    ],
    col_widths=[0.95,1.3,3.1,0.6,0.8]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 17 – DATA REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('17. Data Requirements', 1)
add_paragraph(
    'This section identifies the main data entities, their purpose, and their data protection and '
    'integrity requirements. It is a logical description. The detailed database schema belongs in '
    'the design phase.')

add_paragraph('Table 37. Data requirements', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['ID','Entity','Key information required','Relationships and rules'],
    [
        ['SYS-DATA-001','User','ID, full name, email (unique), hashed password, phone, role, assigned office (if officer), account status, created/updated timestamps.','One user has one role. Email must be unique. Password stored as bcrypt hash only. Personal data accessible only to the user and administrators.'],
        ['SYS-DATA-002','Role','Role name (Citizen, Officer, Department Head, Administrator), permissions list.','One role assigned to many users. Permissions enforced at API layer.'],
        ['SYS-DATA-003','Office','ID, office name, module association, description.','One office linked to one module. Many officers may belong to one office.'],
        ['SYS-DATA-004','Service','ID, name, module, description, required document list (JSON), sample fee, currency, status (enabled/disabled), created/updated timestamps.','One service belongs to one module. Many applications reference one service.'],
        ['SYS-DATA-005','Application','ID, reference number (unique), applicant user ID, service ID, form data (JSON), current status, created/updated timestamps.','One application belongs to one user and one service. Must have a status history. Form data stored as JSON to support different service forms.'],
        ['SYS-DATA-006','Application Status History','ID, application ID, previous status, new status, actor user ID, timestamp, note.','Many history entries belong to one application. Immutable after creation.'],
        ['SYS-DATA-007','Uploaded Document','ID, application ID, original filename, stored filename, file type, file size, upload timestamp, uploader user ID.','Many documents belong to one application. File path not publicly guessable. Deleted when application is permanently deleted.'],
        ['SYS-DATA-008','Payment Transaction','ID, application ID (nullable for tax), payer user ID, amount, currency, type (service fee or tax), status, transaction reference, timestamp.','One application may have one payment. One tax obligation may have one payment. Status is Completed for all simulated transactions.'],
        ['SYS-DATA-009','Tax Obligation','ID, user ID, obligation type, description, amount due, currency, due date, status (Unpaid/Paid simulated), related payment ID (nullable).','One user may have many sample tax obligations. All data is sample data. [A-8]'],
        ['SYS-DATA-010','Notification','ID, recipient user ID, application ID (nullable), message text, read flag, created timestamp.','Many notifications belong to one user. Notifications reference the relevant application where applicable.'],
        ['SYS-DATA-011','Audit Log','ID, actor user ID, action type, target entity type, target entity ID, timestamp, IP address.','Audit log is append-only. No updates or deletes of audit log entries are permitted.'],
        ['SYS-DATA-012','Issued Document','ID, application ID, document type, PDF file path, reference number (same as application reference), issue date, issuing officer user ID, QR code value.','One issued document belongs to one approved application. Reference number is used for verification.'],
        ['SYS-DATA-013','Business Record','ID, application ID, business name, business type, owner, address, sample registration number, status, created date.','Created on approval of a business registration application.'],
        ['SYS-DATA-014','Job Seeker Profile','ID, application ID, user ID, name, DOB, gender, education, skills, experience, card reference number, status.','Created on approval of a job seeker registration application.'],
        ['SYS-DATA-015','Land Information Record (sample)','ID, parcel ID (sample), location description, area, ownership name (sample), record date.','Seeded sample data. Referenced by Land Information Request applications.'],
    ],
    col_widths=[0.95,1.2,2.4,2.2]
)
add_paragraph(
    'All entities containing personal data (User, Application, Uploaded Document, Job Seeker Profile) '
    'must be accessible only to the owner and to authorized officers and administrators. '
    'Data shall not be shared with unauthorized third parties. All data in the prototype is sample '
    'data. [A-4] [SYS-NFR-019] [SYS-NFR-020]')

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 18 – USE CASE ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('18. Use Case Analysis', 1)
add_paragraph(
    'The actors and use cases below are derived from the stakeholder needs and system requirements. '
    'Four actors are defined: Citizen (includes business owner and job seeker), Government Officer '
    '(includes department head), System Administrator, and Visitor (unauthenticated user). '
    'The use case diagram follows. Fully described use cases cover the eleven required end-to-end flows.')

# System use case diagram (ASCII/text)
ucd = (
    'Figure 3. System Use Case Diagram\n\n'
    '  +----------------------------------------------------------------------+\n'
    '  |               ADAMA E-GOV SERVICE PLATFORM                          |\n'
    '  |                                                                      |\n'
    '  |  UC-01 Register Account          UC-08 Review Application           |\n'
    '  |  UC-02 Log In / Log Out          UC-09 Request Correction           |\n'
    '  |  UC-03 Browse Service Catalogue  UC-10 Approve / Reject Application |\n'
    '  |  UC-04 Submit New Business Reg.  UC-11 Issue Output Document        |\n'
    '  |  UC-05 Submit Land Info. Req.    UC-12 Manage Services (Admin)      |\n'
    '  |  UC-06 Register as Job Seeker    UC-13 Manage Users (Admin)         |\n'
    '  |  UC-07 Request a Certificate     UC-14 View Audit Log (Admin)       |\n'
    '  |  UC-15 Track Application         UC-16 Verify Document (Visitor)    |\n'
    '  |  UC-17 Make Simulated Payment    UC-18 Check/Pay Tax Obligation     |\n'
    '  |                                                                      |\n'
    '  +----------------------------------------------------------------------+\n'
    '        ^               ^                     ^                 ^\n'
    '    CITIZEN         GOVERNMENT            SYSTEM           VISITOR\n'
    '  (incl. Business    OFFICER           ADMINISTRATOR    (no login)\n'
    '   Owner, Job       (incl. Dept\n'
    '   Seeker)           Head)\n'
    '\n'
    '  <<include>> relationships:\n'
    '  UC-04,05,06,07 <<include>> UC-02 (must be logged in)\n'
    '  UC-04,05,06,07 <<include>> UC-17 (payment step if fee > 0)\n'
    '  UC-08,09,10,11 <<include>> UC-02\n'
    '  UC-12,13,14    <<include>> UC-02\n'
    '  UC-10 <<extend>> UC-09 (correction is optional before decision)\n'
)
p = doc.add_paragraph()
run = p.add_run(ucd)
run.font.name = 'Courier New'
run.font.size = Pt(8)
add_caption('Figure 3. System use case diagram')

# Full use case descriptions
def uc_block(uc_id, name, actor, precond, main, alt, post):
    add_paragraph(f'{uc_id}: {name}', bold=True, space_before=8, space_after=2)
    rows = [
        ['Use Case ID', uc_id],
        ['Name', name],
        ['Actor(s)', actor],
        ['Preconditions', precond],
        ['Main Success Scenario', main],
        ['Alternative / Exception Flows', alt],
        ['Postconditions', post],
    ]
    t = doc.add_table(rows=len(rows), cols=2)
    t.style = 'Table Grid'
    for i, (label, val) in enumerate(rows):
        t.rows[i].cells[0].text = label
        t.rows[i].cells[0].paragraphs[0].runs[0].bold = True
        t.rows[i].cells[0].paragraphs[0].runs[0].font.size = Pt(11)
        t.rows[i].cells[0].paragraphs[0].runs[0].font.name = 'Times New Roman'
        t.rows[i].cells[0].width = Inches(1.4)
        t.rows[i].cells[1].text = val
        t.rows[i].cells[1].paragraphs[0].runs[0].font.size = Pt(11)
        t.rows[i].cells[1].paragraphs[0].runs[0].font.name = 'Times New Roman'
        t.rows[i].cells[1].width = Inches(4.9)
    doc.add_paragraph()

uc_block('UC-04','Submit New Business Registration','Citizen (Business Owner)',
    'Citizen is authenticated. New Business Registration service is enabled.',
    '1. Citizen selects New Business Registration from the service catalogue.\n'
    '2. System displays the service description, required documents, sample fee, and application form.\n'
    '3. Citizen fills in business name, type, owner details, address, and contact information.\n'
    '4. Citizen uploads required supporting documents.\n'
    '5. Citizen reviews and submits the application.\n'
    '6. System assigns a unique reference number (APP-YYYY-NNNNNN) and sets status to Submitted.\n'
    '7. System displays the payment step with the sample service fee.\n'
    '8. Citizen completes the simulated payment.\n'
    '9. System records the payment transaction and sends a Submitted notification.\n'
    '10. Application enters the Business Registration Office queue.',
    'A1 (Missing required fields): System highlights empty required fields and prevents submission.\n'
    'A2 (Invalid file type or size): System rejects the upload and displays an error.\n'
    'A3 (Citizen saves draft): Application saved with Draft status; no reference number assigned yet.\n'
    'A4 (Citizen abandons payment): Application remains in Submitted status; payment remains Pending.',
    'Application record exists with status Submitted and a unique reference number. Payment transaction recorded if payment completed.')

uc_block('UC-05','Submit Land Information Request','Citizen',
    'Citizen is authenticated. Land Information Request service is enabled.',
    '1. Citizen selects Land Information Request from the service catalogue.\n'
    '2. System displays description and form.\n'
    '3. Citizen enters sample parcel identifier, purpose, and contact details.\n'
    '4. Citizen uploads any supporting documents if required.\n'
    '5. Citizen submits the application.\n'
    '6. System assigns reference number and sets status to Submitted.\n'
    '7. If a sample fee applies, the payment step is shown. Citizen completes simulated payment.\n'
    '8. System sends Submitted notification. Application enters the Land Administration Office queue.',
    'A1 (Parcel identifier not found): System shows a warning that the parcel is not in the sample database; Citizen may still submit for officer review.\n'
    'A2 (Missing required field): System prevents submission.',
    'Application exists with status Submitted. Payment recorded if applicable.')

uc_block('UC-06','Register as a Job Seeker','Citizen (Job Seeker)',
    'Citizen is authenticated. Job Seeker Registration service is enabled.',
    '1. Citizen selects Job Seeker Registration from the catalogue.\n'
    '2. System displays the form requesting personal details, education, skills, and experience.\n'
    '3. Citizen completes the form and uploads required documents.\n'
    '4. Citizen submits the application.\n'
    '5. System assigns a reference number, sets status to Submitted, and sends notification.\n'
    '6. Application enters the Employment and Job Seeker Services Office queue.',
    'A1 (Citizen already has an approved job seeker profile): System warns that a profile already exists. Citizen may proceed and officer will handle duplication.\n'
    'A2 (Missing required field): System prevents submission.',
    'Application exists with status Submitted. Job seeker profile record created on approval.')

uc_block('UC-07','Request a Certificate','Citizen',
    'Citizen is authenticated. Certificate Request service is enabled.',
    '1. Citizen selects Certificate Request from the catalogue.\n'
    '2. System displays available certificate types and the form.\n'
    '3. Citizen selects certificate type, enters purpose, and uploads supporting documents.\n'
    '4. Citizen submits the application and completes simulated payment if a fee applies.\n'
    '5. System assigns reference number, sets status to Submitted, and sends notification.\n'
    '6. Application enters the Document and Certificate Issuing Office queue.',
    'A1 (Missing required documents): System prevents submission and lists missing items.\n'
    'A2 (Payment abandoned): Application remains Submitted; officer can verify payment status.',
    'Application exists with status Submitted. Certificate PDF generated on approval.')

uc_block('UC-15','Track an Application','Citizen',
    'Citizen is authenticated and has at least one application.',
    '1. Citizen navigates to My Applications.\n'
    '2. System displays a list of all applications with reference number, service, current status, and last updated date.\n'
    '3. Citizen selects an application.\n'
    '4. System displays the full status history, form data, uploaded documents, and any correction notes.',
    'A1 (Citizen has no applications): System shows an empty state with a prompt to browse services.',
    'Citizen has viewed up-to-date status and history of the selected application.')

uc_block('UC-17','Make a Simulated Service Payment','Citizen',
    'Citizen has submitted an application requiring a fee. Payment has not yet been recorded.',
    '1. System presents the payment step showing service name and sample fee (labelled as sample value).\n'
    '2. Citizen reviews the amount and confirms.\n'
    '3. System records a payment transaction with Completed status and a generated transaction ID.\n'
    '4. System generates and displays a sample payment receipt.\n'
    '5. System sends a payment notification to the Citizen.',
    'A1 (Citizen declines payment): Application status remains Submitted; Citizen can return to pay later via My Applications.',
    'Payment transaction exists with Completed status. Sample receipt is viewable and downloadable.')

uc_block('UC-18','Check and Pay a Sample Tax Obligation','Citizen',
    'Citizen is authenticated.',
    '1. Citizen navigates to Tax Obligations page.\n'
    '2. System displays sample tax obligation records for the citizen (seeded data). Page clearly states that these are sample values only.\n'
    '3. Citizen selects an Unpaid obligation and clicks Pay.\n'
    '4. System shows the simulated payment confirmation screen.\n'
    '5. Citizen confirms. System records the simulated tax payment and updates the obligation status to Paid (simulated).\n'
    '6. System sends a payment notification.',
    'A1 (No obligations): System shows a message that no sample obligations are assigned.\n'
    'A2 (Obligation already paid): Pay button is disabled; status shows Paid (simulated).',
    'Tax obligation status updated to Paid (simulated). Payment transaction recorded.')

uc_block('UC-08','Review an Application as an Officer','Government Officer',
    'Officer is authenticated. At least one application is in Submitted, Resubmitted, or Under Review status for the officer\'s office.',
    '1. Officer opens the officer dashboard.\n'
    '2. System displays the application queue filtered to the officer\'s office.\n'
    '3. Officer selects an application.\n'
    '4. System displays all application data, uploaded documents, form data, payment status, and status history.\n'
    '5. Officer changes status to Under Review to signal active review.\n'
    '6. System records the status change and notifies the applicant.',
    'A1 (Application already Under Review by another officer): System shows the current reviewer; officer may still view but should check with department head before acting.',
    'Application status is Under Review. Status history updated. Citizen notified.')

uc_block('UC-09','Request Application Correction','Government Officer',
    'Officer is authenticated. Application is in Under Review status.',
    '1. Officer reviews the application and identifies a problem.\n'
    '2. Officer clicks Request Correction.\n'
    '3. System requires the officer to enter a written correction reason.\n'
    '4. Officer submits the reason.\n'
    '5. System sets application status to Correction Requested.\n'
    '6. System sends a Correction Requested notification to the Citizen containing the reason.',
    'A1 (Officer attempts to request correction without entering a reason): System prevents submission and highlights the required field.',
    'Application is in Correction Requested status. Correction reason stored and visible to Citizen. Citizen notified.')

uc_block('UC-10','Approve or Reject an Application','Government Officer',
    'Officer is authenticated. Application is in Under Review status.',
    '1. Officer reviews the completed application.\n'
    '2a (Approve): Officer clicks Approve. System sets status to Approved, records the decision and officer ID, generates the output document (if applicable), sets final status to Completed, and notifies the Citizen.\n'
    '2b (Reject): Officer clicks Reject. System requires a written rejection reason. Officer submits. System sets status to Rejected, records the reason, and notifies the Citizen.',
    'A1 (Officer attempts to approve without reviewing payment): System warns if the required payment has not been recorded. Officer may proceed after acknowledging.\n'
    'A2 (Document generation fails): System logs the error and sets status to Approved without Completed; administrator is alerted.',
    '(Approve path) Application is Completed. Output document generated and available for download.\n'
    '(Reject path) Application is Rejected. Rejection reason stored. Citizen notified.')

uc_block('UC-12','Manage Services as an Administrator','System Administrator',
    'Administrator is authenticated.',
    '1. Administrator opens the Service Configuration section of the admin dashboard.\n'
    '2. System lists all existing services with their module, status, and sample fee.\n'
    '3a (Add): Administrator clicks Add Service, fills in name, module, description, required document list, and sample fee. Saves.\n'
    '3b (Edit): Administrator selects a service, modifies fields, and saves.\n'
    '3c (Enable/Disable): Administrator toggles the service status.\n'
    '4. System saves the changes and updates the service catalogue immediately.',
    'A1 (Duplicate service name): System prevents saving and shows an error.\n'
    'A2 (Disabling a service with open applications): System warns the administrator. Existing open applications continue to process; no new applications can be started.',
    'Service configuration updated. Service catalogue reflects the changes immediately.')

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 19 – APPLICATION WORKFLOW AND STATE MODEL
# ══════════════════════════════════════════════════════════════════════════════
add_heading('19. Application Workflow and State Model', 1)
add_paragraph(
    'Every application on the platform follows a single common lifecycle regardless of service type. '
    'Figure 4 shows the state-transition diagram. Figure 5 shows the activity diagram for the main '
    'submission-to-completion flow.')

# State transition diagram
std = (
    'Figure 4. Application State-Transition Diagram\n\n'
    '         [Citizen creates]            [Citizen submits]\n'
    '  START ────────────────> DRAFT ──────────────────────> SUBMITTED\n'
    '                           |                                |\n'
    '                   [Citizen deletes]              [Officer takes review]\n'
    '                           |                                |\n'
    '                          END                       UNDER REVIEW\n'
    '                                                    /    |    \\\n'
    '                              [Officer requests]  /     |     \\ [Officer rejects]\n'
    '                              correction         /      |      \\\n'
    '                       CORRECTION           APPROVED   REJECTED\n'
    '                       REQUESTED                |          |\n'
    '                           |             [System generates    |\n'
    '                   [Citizen edits        output document]      |\n'
    '                   & resubmits]                |             END\n'
    '                           |              COMPLETED\n'
    '                      RESUBMITTED              |\n'
    '                           |                  END\n'
    '                   [Officer takes review]\n'
    '                           |\n'
    '                     UNDER REVIEW (loop)\n\n'
    '  Valid transitions summary:\n'
    '  Draft            → Submitted           (Citizen: submit)\n'
    '  Submitted        → Under Review        (Officer: take for review)\n'
    '  Under Review     → Correction Requested(Officer: request correction)\n'
    '  Under Review     → Approved            (Officer: approve)\n'
    '  Under Review     → Rejected            (Officer: reject)\n'
    '  Correction Req.  → Resubmitted         (Citizen: resubmit)\n'
    '  Resubmitted      → Under Review        (Officer: take for review)\n'
    '  Approved         → Completed           (System: after output generated)\n'
    '  All other transitions are INVALID and shall be rejected by the system.'
)
p = doc.add_paragraph()
run = p.add_run(std)
run.font.name = 'Courier New'
run.font.size = Pt(8)
add_caption('Figure 4. Application state-transition diagram')

# Activity diagram
act = (
    'Figure 5. Application Workflow Activity Diagram\n\n'
    '  CITIZEN                    SYSTEM                      OFFICER\n'
    '  ───────────────────────────────────────────────────────────────\n'
    '  Browse Catalogue\n'
    '       │\n'
    '  Fill Form + Upload Docs\n'
    '       │\n'
    '  Save Draft ──────────────> Store Draft\n'
    '       │\n'
    '  Submit ──────────────────> Assign Reference No.\n'
    '                             Set Status: Submitted\n'
    '                             Create Notification\n'
    '                                                   View Application Queue\n'
    '                                                         │\n'
    '                                                   Set: Under Review\n'
    '                             Notify Citizen              │\n'
    '       │                                           Review Docs & Data\n'
    '  Receive Notification         │                         │\n'
    '       │                       │              ┌──────────┴──────────┐\n'
    '       │                       │         Approve              Reject / Request Correction\n'
    '       │                       │              │                     │\n'
    '       │                 Generate PDF     Notify Citizen      Notify Citizen\n'
    '       │                 Set: Completed        │                   │\n'
    '  Download Document ◄──────────────────────────┘        Correct & Resubmit\n'
    '                                                               │\n'
    '                                                     (loops back to Review)'
)
p = doc.add_paragraph()
run = p.add_run(act)
run.font.name = 'Courier New'
run.font.size = Pt(8)
add_caption('Figure 5. Application workflow activity diagram')

add_paragraph('Table 38. Application status transitions, actors, and rules', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['From Status','To Status','Actor permitted','Trigger / Condition','Invalid if'],
    [
        ['(none)','Draft','Citizen','Citizen starts an application','—'],
        ['Draft','Submitted','Citizen','Citizen clicks Submit; all required fields complete','Required fields missing or required documents not uploaded'],
        ['Submitted','Under Review','Officer (assigned office)','Officer opens application and takes it for review','Officer not assigned to the application\'s office'],
        ['Under Review','Correction Requested','Officer','Officer clicks Request Correction and enters reason','Reason field is empty'],
        ['Under Review','Approved','Officer','Officer clicks Approve','Application is in a different status'],
        ['Under Review','Rejected','Officer','Officer clicks Reject and enters reason','Reason field is empty'],
        ['Correction Requested','Resubmitted','Citizen','Citizen edits and resubmits','Citizen has not addressed the correction'],
        ['Resubmitted','Under Review','Officer','Officer takes for review again','—'],
        ['Approved','Completed','System','System generates output document successfully','Document generation fails (error state, admin alerted)'],
        ['Any','Any','Citizen (Approve/Reject)','—','Citizen may never approve, reject, or move to Under Review'],
    ],
    col_widths=[1.1,1.1,1.1,1.6,1.4]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 20 – REQUIREMENTS PRIORITIZATION (MoSCoW)
# ══════════════════════════════════════════════════════════════════════════════
add_heading('20. Requirements Prioritization', 1)
add_paragraph(
    'The MoSCoW method classifies requirements into four groups. Must Have requirements are the '
    'minimum set needed for a working prototype that demonstrates the end-to-end flow across all '
    'four modules. Should Have requirements significantly improve the system but can be deferred '
    'if time is short. Could Have requirements are desirable enhancements. Won\'t Have requirements '
    'are out of scope for the first prototype but recorded for future work.')

add_paragraph('Table 39. MoSCoW prioritization of system requirements', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Priority','Requirement IDs','Rationale'],
    [
        ['Must Have (M)',
         'SYS-FR-001 to 010, 012-013, 014-026, 027-028, 032-033, 037-038, 042-043, 046-052, 058-060, 062-064, 066-070, 072-074\n'
         'SYS-NFR-001, 003-008, 010-012, 014, 017-020\n'
         'SYS-INT-001 to 009\n'
         'SYS-DATA-001 to 015',
         'Core authentication, the four first-prototype services end-to-end, the common workflow, document upload, simulated payment, in-app notifications, officer and admin dashboards, PDF generation, and security controls are the minimum for a demonstrable, credible prototype.'],
        ['Should Have (S)',
         'SYS-FR-007, 008, 025, 029-030, 034-035, 039-040, 044, 051, 057, 061, 065\n'
         'SYS-NFR-002, 009, 015, 017, 022\n'
         'SYS-INT-008',
         'Password reset, department head reassignment, secondary services within each module, document verification page, officer workload counts, email simulation, and accessibility features add substantial value and should be targeted in the prototype where time permits.'],
        ['Could Have (C)',
         'SYS-FR-031, 036, 041, 045, 071\n'
         'SYS-NFR-016, 021',
         'Business license amendment, property document request, employment info update, lost document replacement, CSV export, and backup trigger are useful but not critical for the first prototype evaluation.'],
        ['Won\'t Have (W)\n(first prototype)',
         'SYS-INT-010 and all real external integrations\nReal payment gateway\nReal SMS delivery\nNative mobile app\nFull tax administration module\nMulti-language support',
         'Real government and banking integrations, native mobile apps, offline mode, and a full tax module are outside the academic prototype scope (D3, D6, Section 9.3).'],
    ],
    col_widths=[1.1,2.9,2.3]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 21 – REQUIREMENTS TRACEABILITY MATRIX
# ══════════════════════════════════════════════════════════════════════════════
add_heading('21. Requirements Traceability Matrix', 1)
add_paragraph(
    'The matrix below connects Phase 1 stakeholder needs to system requirements, the relevant '
    'module or feature area, MoSCoW priority, verification method, and related use case. '
    'Every important stakeholder need traces to at least one system requirement. '
    'Every important system requirement traces back to a stakeholder need or approved decision.')

add_paragraph('Table 40. Requirements traceability matrix', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Stakeholder Need','Requirement(s)','Feature / Module','Priority','Verification','Use Case'],
    [
        ['N-C1','SYS-FR-001 to 005, SYS-FR-009','Authentication','M','T, I','UC-01, UC-02'],
        ['N-C2','SYS-FR-010, SYS-FR-011','Service Catalogue','M','D','UC-03'],
        ['N-C3','SYS-FR-014 to 016, SYS-FR-046 to 050','Application Mgmt, Doc Upload','M','D, T','UC-04 to UC-07'],
        ['N-C4','SYS-FR-051 to 053','Simulated Payment','M','D, T','UC-17'],
        ['N-C5','SYS-FR-055 to 056','Tax Obligation Feature','M','D, I','UC-18'],
        ['N-C6','SYS-FR-017 to 019, SYS-FR-015','Application Tracking','M','D','UC-15'],
        ['N-C7','SYS-FR-058 to 061','Notifications','M','T, D','UC-08 to 12'],
        ['N-C8','SYS-FR-020 to 021','Correction & Resubmit','M','D, T','UC-09'],
        ['N-C9','SYS-FR-072 to 073','Document Generation','M','D, T','UC-10, UC-11'],
        ['N-C10','SYS-FR-044, SYS-FR-074','Document Verification','S','D, T','UC-16'],
        ['N-C11','SYS-NFR-009 to 011, SYS-NFR-017','Usability, Compatibility','S','D','All citizen UCs'],
        ['N-C12','SYS-NFR-003 to 008, SYS-NFR-019 to 020','Security, Privacy','M','I, T','All UCs'],
        ['N-O1','SYS-FR-062 to 063','Officer Dashboard','M','D','UC-08'],
        ['N-O2','SYS-FR-064','Officer Dashboard','M','D','UC-08'],
        ['N-O3','SYS-FR-020, SYS-FR-058','Correction Request, Notifications','M','D, T','UC-09'],
        ['N-O4','SYS-FR-023 to 024','Application Decision','M','D, T','UC-10'],
        ['N-O5','SYS-FR-072, SYS-FR-043','Document Generation','M','D, T','UC-11'],
        ['N-O6','SYS-FR-054','Payment Status in Review','M','D','UC-08'],
        ['N-O7','SYS-FR-065, SYS-FR-025','Officer Workload, Dept Head','S','D','UC-08, UC-10'],
        ['N-A1','SYS-FR-066 to 067, SYS-FR-009','User & Office Mgmt','M','D','UC-13'],
        ['N-A2','SYS-FR-012 to 013, SYS-FR-068','Service Configuration','M','D','UC-12'],
        ['N-A3','SYS-FR-069','Audit Log','M','D, I','UC-14'],
        ['N-A4','SYS-FR-070','Summary Statistics','S','D','UC-14'],
        ['N-A5','SYS-NFR-012 to 013, SYS-NFR-021','Reliability, Backup','M/C','D','—'],
        ['N-I1','SYS-NFR-014 to 015','Maintainability','S','I, A','—'],
        ['N-F1','SYS-FR-057','Finance View, Payment Records','S','D','—'],
        ['N-M1','SYS-FR-017, SYS-FR-069, SYS-NFR-018','Workflow, Audit, Integrity','M','T, I','All'],
        ['N-M2','SYS-FR-070 to 071','Reports & Statistics','S/C','D','UC-14'],
        ['N-M3','SYS-NFR-015 to 016','Maintainability, Scalability','S/C','A, I','—'],
        ['D1 (four modules)','SYS-FR-027 to 045','All four modules','M','D','UC-04 to UC-07'],
        ['D2 (tax as shared)','SYS-FR-055 to 056','Tax Obligation Feature','M','D, I','UC-18'],
        ['D3 (simulated pay)','SYS-FR-051 to 053, SYS-INT-007','Simulated Payment','M','I, D','UC-17'],
        ['D4 (modular monolith)','SYS-NFR-014 to 016, SYS-INT-004 to 005','Architecture','M','I, A','—'],
        ['D5 (one service/module)','SYS-FR-028, 033, 038, 043','Four prototype services','M','D','UC-04 to 07'],
        ['D11 (prototype services)','SYS-FR-027, 032, 037, 042','Four prototype services','M','D','UC-04 to 07'],
    ],
    col_widths=[1.0, 1.4, 1.2, 0.7, 0.9, 1.1]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 22 – VERIFICATION AND VALIDATION PLAN
# ══════════════════════════════════════════════════════════════════════════════
add_heading('22. Verification and Validation Plan', 1)
add_paragraph(
    'Verification answers the question: Did we build the system correctly according to the '
    'specification? Validation answers: Did we build the right system for the stakeholders? '
    'Verification uses the specification as the benchmark; validation uses stakeholder needs. '
    'No testing or stakeholder validation has been carried out yet. This plan describes the '
    'intended approach.')
add_paragraph(
    'Four verification methods are used throughout this document: Inspection (I) — reviewing '
    'code, configuration, or documentation for compliance; Analysis (A) — evaluating properties '
    'through models or reasoning; Demonstration (D) — showing that a function works in a live '
    'scenario; and Test (T) — executing defined test cases and comparing outcomes to expected results.')

add_paragraph('Table 41. Verification and validation plan by requirement group', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Requirement group','Primary V&V method','Expected evidence','Timing'],
    [
        ['Authentication (SYS-FR-001 to 009)','Test (T)','Vitest + Supertest unit and integration tests covering registration, login, role enforcement, session expiry, brute-force lockout, and CSRF protection pass with no failures.','During implementation'],
        ['Service Catalogue (SYS-FR-010 to 013)','Demonstration (D)','Walk-through showing all four modules listed, service details page displaying sample fee labelled as sample value, and admin able to disable a service so it no longer appears.','During prototype review'],
        ['Application Management (SYS-FR-014 to 026)','Test (T) + Demonstration (D)','Automated tests verifying all valid status transitions succeed and all invalid transitions return an error. Live walk-through of full application lifecycle from Draft to Completed.','During implementation and review'],
        ['Module-specific forms (SYS-FR-027 to 045)','Demonstration (D)','Each of the four prototype services demonstrated end-to-end: form submission, officer review, approval, output generation.','During prototype review'],
        ['Document upload (SYS-FR-046 to 050)','Test (T)','Tests confirming acceptance of valid file types and rejection of invalid types and oversized files. Demonstration of officer viewing uploaded files.','During implementation'],
        ['Payment and Tax (SYS-FR-051 to 057)','Demonstration (D)','Simulated payment walk-through generating a sample receipt. Tax obligations page visible with sample data label. Tax payment updating obligation status.','During prototype review'],
        ['Notifications (SYS-FR-058 to 061)','Test (T)','Database records confirm notifications are created at each defined transition. Demonstration of unread count badge and mark-as-read.','During implementation'],
        ['Officer and Admin dashboards (SYS-FR-062 to 074)','Demonstration (D)','Walk-through of officer queue, filtering, review actions, and admin user management. CSV export if implemented.','During prototype review'],
        ['Performance (SYS-NFR-001 to 002)','Test (T)','Response time measured under simulated 10-user load on the development machine. Results recorded with measurement conditions stated.','During testing phase'],
        ['Security controls (SYS-NFR-003 to 008)','Inspection (I) + Test (T)','Code inspection confirming HTTPS config, HttpOnly cookies, Helmet headers, rate limiting, Zod validation. Penetration test of authentication endpoints.','During implementation and testing'],
        ['Usability (SYS-NFR-009 to 011)','Demonstration (D)','Task scenario with a first-time user completing New Business Registration. Observer records time and errors. All form fields have labels; error messages inspected.','During evaluation'],
        ['Data integrity (SYS-NFR-018)','Test (T)','Test that deliberately fails mid-transaction confirms rollback; no partial records in database.','During implementation'],
        ['Privacy (SYS-NFR-019 to 020)','Test (T) + Inspection (I)','Tests confirm Citizen A cannot retrieve Citizen B\'s application data. File path inspection confirms no public URL exposes uploaded files.','During testing phase'],
        ['Stakeholder validation (V-1, V-2)','Validation','Questionnaire and interview results (if validation activities are carried out) compared against stakeholder needs. Discrepancies recorded and requirements updated.','After stakeholder validation activities'],
    ],
    col_widths=[1.5, 1.3, 2.7, 0.8]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 23 – REQUIREMENTS RISKS, CONSTRAINTS, AND OPEN ISSUES
# ══════════════════════════════════════════════════════════════════════════════
add_heading('23. Requirements Risks, Constraints, and Open Issues', 1)
add_paragraph(
    'The following risks, constraints, and open issues affect the requirements and must be managed '
    'throughout the project. They connect directly to the Phase 1 assumptions and verification items.')

add_paragraph('Table 42. Requirements risks, constraints, and open issues', bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_table(
    ['Item','Type','Description','Phase 1 reference','Response'],
    [
        ['RI-1','Risk','Official Adama government procedures, required documents, and fees for each service are unknown. Requirements reference sample values. If official values become available, specific form fields and fee amounts may need revision.','V-4, A-5','Use sample values clearly labelled. Mark all procedure-specific requirements as subject to revision after V-4 is resolved.'],
        ['RI-2','Risk','Stakeholder validation activities (interviews, questionnaires) have not been carried out. Requirements may not reflect actual user priorities.','V-1, V-2, D9','Requirements are preliminary. Plan a requirements review meeting after validation activities are completed.'],
        ['RI-3','Risk','Official names and responsibilities of the four proposed service offices are unverified. The module-to-office mapping in requirements may change.','A-12, V-7','Use proposed office names with a note that they are working labels. Update if official names are confirmed.'],
        ['RI-4','Constraint','Ethiopian data protection and e-service regulations relevant to the prototype have not been reviewed. Privacy and security requirements may need strengthening in a real deployment.','V-3','Prototype security requirements are designed conservatively. Flag for legal review before any real deployment.'],
        ['RI-5','Risk','Scope growth: adding features beyond the agreed four first-prototype services and the shared platform may prevent completion within the academic period.','D1, D5, Section 9.3','Apply change control. Any addition must be approved against the MoSCoW priority. Won\'t Have items are frozen.'],
        ['RI-6','Constraint','External government and banking integrations must remain simulated. Any requirement that depends on real external data is out of scope.','D3, D6','Simulated data sources and payment are defined. Interface stubs are marked in code for future integration.'],
        ['RI-7','Open issue','The language of the user interface is assumed to be English [A-7]. If Amharic or Oromo language support is required, a significant number of UI requirements would be affected.','A-7','Confirm interface language requirement with the instructor before implementation begins.'],
        ['RI-8','Open issue','The acceptable file storage mechanism for uploaded documents in a deployed environment has not been confirmed. The prototype uses local filesystem. Cloud storage would require additional configuration.','A-9','Confirm with instructor. Prototype uses local filesystem with an environment-variable path.'],
        ['RI-9','Risk','The team may not have full skill coverage for all selected technologies at the start of implementation. Gaps could cause delays.','A-10','Plan a skills assessment and allocate training or pairing early in the implementation phase.'],
        ['RI-10','Constraint','No real personal, land, business, or tax records may be used. All prototype data is sample data. Requirements involving these data must clearly specify that sample values are used.','A-4, A-8','All requirements referencing personal or government records include the label [sample data].'],
    ],
    col_widths=[0.5, 0.7, 2.6, 1.0, 1.5]
)

# ══════════════════════════════════════════════════════════════════════════════
#  SECTION 24 – PHASE 2 SUMMARY AND OUTPUTS
# ══════════════════════════════════════════════════════════════════════════════
add_heading('24. Phase 2 Summary and Outputs', 1)
add_paragraph(
    'Phase 2 has completed the Requirements Engineering work for the Adama E-Government Service '
    'Platform prototype. The following outputs have been produced:')
for item in [
    'Stakeholder requirements in operational terms for all eight stakeholder groups (Section 14).',
    'Seventy-four functional requirements (SYS-FR-001 to SYS-FR-074) covering authentication, service catalogue, application management, four service modules, document upload, simulated payment and tax, notifications, officer and admin dashboards, and document generation (Section 15.1).',
    'Twenty-two non-functional requirements (SYS-NFR-001 to SYS-NFR-022) covering performance, security, usability, reliability, maintainability, scalability, compatibility, data integrity, privacy, backup, and accessibility (Section 15.2).',
    'Ten interface requirements (SYS-INT-001 to SYS-INT-010) covering citizen, officer, administrator, database, payment, notification, file storage, document generation, and future agency interfaces (Section 16).',
    'Fifteen data requirements (SYS-DATA-001 to SYS-DATA-015) identifying the main data entities, their relationships, and their protection obligations (Section 17).',
    'A system use case diagram and eleven fully described end-to-end use cases (Section 18).',
    'An application state-transition diagram and activity diagram with a complete transition table (Section 19).',
    'A MoSCoW requirements prioritization table (Section 20).',
    'A complete requirements traceability matrix connecting all Phase 1 stakeholder needs and decisions to system requirements, features, priorities, verification methods, and use cases (Section 21).',
    'A verification and validation plan (Section 22).',
    'A requirements risks, constraints, and open issues register (Section 23).',
]:
    add_bullet(item)

add_paragraph(
    'All requirements are preliminary and subject to revision after stakeholder validation '
    'activities V-1 and V-2 have been completed and after instructor review. Items marked with '
    'assumption or verification references must be resolved before detailed design begins.')
add_paragraph(
    'These outputs feed directly into Phase 3: Conceptual Design. The design phase will use the '
    'functional requirements to define system architecture, the data requirements to produce an '
    'entity-relationship diagram and schema, the interface requirements to design API contracts, '
    'and the non-functional requirements to select design patterns, security mechanisms, and '
    'performance strategies. Phase 3 shall not begin until this combined Phase 1 and Phase 2 '
    'report has been reviewed and approved.')
add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  REFERENCES
# ══════════════════════════════════════════════════════════════════════════════
add_heading('References', 1)
refs = [
    '[1]\tISO/IEC/IEEE 15288:2023, Systems and Software Engineering: System Life Cycle Processes. Geneva, Switzerland: ISO/IEC/IEEE, 2023.',
    '[2]\tISO/IEC/IEEE 29148:2018, Systems and Software Engineering: Life Cycle Processes: Requirements Engineering. Geneva, Switzerland: ISO/IEC/IEEE, 2018.',
    '[3]\tIEEE Guide for Information Technology: System Definition: Concept of Operations (ConOps) Document, IEEE Std 1362-1998, 1998.',
    '[4]\tINCOSE, INCOSE Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities, 5th ed. Hoboken, NJ, USA: Wiley, 2023.',
    '[5]\tAdama Science and Technology University, Department of Software Engineering, "Systems Engineering project guidelines," course document, [year to be confirmed].',
    '[6]\t"Adama E-Service Platform," [Online]. Available: [URL to be verified]. [Accessed: date to be recorded].',
    '[7]\tR. S. Pressman and B. R. Maxim, Software Engineering: A Practitioner\'s Approach, 9th ed. New York, NY, USA: McGraw-Hill Education, 2019.',
    '[8]\tI. Sommerville, Engineering Software Products: An Introduction to Modern Software Engineering, 1st ed. Hoboken, NJ, USA: Pearson, 2020.',
]
for ref in refs:
    p = add_paragraph(ref, space_after=4)
    p.paragraph_format.left_indent   = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)

add_paragraph(
    'Note: The publication details of references [1] to [4] and the entries [5] and [6] must be '
    'checked and completed before final submission. [A-13]', italic=True)

# ══════════════════════════════════════════════════════════════════════════════
#  SAVE
# ══════════════════════════════════════════════════════════════════════════════
output_path = r'c:\Users\hp\Downloads\introduction to system engineering\Combined_Phase1_Phase2_Adama_EGov_Platform.docx'
doc.save(output_path)
print(f'SUCCESS – document saved to:\n{output_path}')
