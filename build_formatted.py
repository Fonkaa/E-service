# build_formatted.py
# Produces: Combined_Phase1_Phase2_Adama_EGov_Platform_Formatted.docx
# Professional academic formatting + matplotlib-generated diagram images

import os, textwrap
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import matplotlib.patheffects as pe
import numpy as np

WORK_DIR = r'c:\Users\hp\Downloads\introduction to system engineering'
OUT_FILE = os.path.join(WORK_DIR, 'Combined_Phase1_Phase2_Adama_EGov_Platform_Formatted.docx')

# ─────────────────────────────────────────────────────────────────────────────
#  DIAGRAM GENERATION (matplotlib → PNG files)
# ─────────────────────────────────────────────────────────────────────────────

def fig1_stakeholder_grid():
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    # quadrant backgrounds
    ax.fill_between([0,5],[5,5],[10,10], color='#D6EAF8', alpha=0.6)   # top-left  Keep Satisfied
    ax.fill_between([5,10],[5,5],[10,10], color='#D5F5E3', alpha=0.6)  # top-right Manage Closely
    ax.fill_between([0,5],[0,0],[5,5], color='#FDFEFE', alpha=0.6)     # bot-left  Monitor
    ax.fill_between([5,10],[0,0],[5,5], color='#FEF9E7', alpha=0.6)    # bot-right Keep Informed
    ax.axhline(5, color='#555', lw=1.5, ls='--')
    ax.axvline(5, color='#555', lw=1.5, ls='--')
    # quadrant labels
    for txt, x, y, col in [
        ('KEEP SATISFIED', 2.5, 9.3, '#1A5276'),
        ('MANAGE CLOSELY', 7.5, 9.3, '#1E8449'),
        ('MONITOR', 2.5, 0.4, '#7D6608'),
        ('KEEP INFORMED', 7.5, 0.4, '#6E2F0A'),
    ]:
        ax.text(x, y, txt, ha='center', va='center', fontsize=10,
                fontweight='bold', color=col,
                bbox=dict(boxstyle='round,pad=0.2', fc='white', ec='none', alpha=0.7))
    # stakeholders (x=interest 0-10, y=influence 0-10)
    stakeholders = [
        (8.0, 8.5, 'Gov. Officers'),
        (8.5, 7.8, 'Sys. Admins'),
        (7.5, 8.0, 'Dept. Heads'),
        (8.0, 7.2, 'Service Offices'),
        (8.5, 8.8, 'Project Team &\nInstructor'),
        (3.5, 8.5, 'City Mgmt'),
        (3.0, 7.5, 'Finance Office'),
        (3.5, 7.0, 'Data Prot. Regs.'),
        (7.5, 3.5, 'Citizens'),
        (7.0, 3.0, 'Business Owners'),
        (6.5, 2.5, 'Job Seekers'),
        (6.8, 4.0, 'IT Support'),
        (3.0, 3.5, 'Banks/Payment'),
        (2.5, 2.8, 'Other Gov. Agencies'),
    ]
    colors_map = {
        'Gov. Officers':'#1E8449','Sys. Admins':'#1E8449','Dept. Heads':'#1E8449',
        'Service Offices':'#1E8449','Project Team &\nInstructor':'#1E8449',
        'City Mgmt':'#1A5276','Finance Office':'#1A5276','Data Prot. Regs.':'#1A5276',
        'Citizens':'#B9770E','Business Owners':'#B9770E','Job Seekers':'#B9770E','IT Support':'#B9770E',
        'Banks/Payment':'#7B241C','Other Gov. Agencies':'#7B241C',
    }
    for x, y, label in stakeholders:
        c = colors_map.get(label, '#555')
        ax.plot(x, y, 'o', ms=10, color=c, zorder=5)
        ax.annotate(label, (x,y), textcoords='offset points',
                    xytext=(6, 4), fontsize=8, color='#222',
                    bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='#ccc', alpha=0.8))
    ax.set_xlabel('INTEREST  →', fontsize=12, fontweight='bold', labelpad=8)
    ax.set_ylabel('INFLUENCE  →', fontsize=12, fontweight='bold', labelpad=8)
    ax.set_xticks([]); ax.set_yticks([])
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    ax.set_title('Figure 1. Stakeholder Influence and Interest Grid (working estimates)',
                 fontsize=11, style='italic', pad=10)
    plt.tight_layout()
    path = os.path.join(WORK_DIR, 'fig1.png')
    fig.savefig(path, dpi=180, bbox_inches='tight')
    plt.close(fig)
    return path

def fig2_context_diagram():
    fig, ax = plt.subplots(figsize=(12, 8.5))
    ax.set_xlim(0, 12); ax.set_ylim(0, 9); ax.axis('off')

    def box(x, y, w, h, label, fc, ec='#333', fs=9, bold=False):
        rect = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.15',
                              linewidth=1.4, edgecolor=ec, facecolor=fc, zorder=3)
        ax.add_patch(rect)
        ax.text(x+w/2, y+h/2, label, ha='center', va='center',
                fontsize=fs, fontweight='bold' if bold else 'normal',
                wrap=True, zorder=4, multialignment='center')

    def arrow(x1,y1,x2,y2,lbl='',color='#444'):
        ax.annotate('', xy=(x2,y2), xytext=(x1,y1),
                    arrowprops=dict(arrowstyle='<->', color=color, lw=1.4), zorder=5)
        mx,my = (x1+x2)/2, (y1+y2)/2
        if lbl:
            ax.text(mx, my+0.12, lbl, ha='center', va='bottom', fontsize=7.5,
                    color='#333', zorder=6,
                    bbox=dict(fc='white', ec='none', pad=1))

    # Central platform
    box(3.8, 2.8, 4.4, 3.5, '', fc='#EBF5FB', ec='#1A5276', fs=10, bold=True)
    ax.text(6.0, 6.05, 'ADAMA E-GOV SERVICE PLATFORM', ha='center', va='center',
            fontsize=9.5, fontweight='bold', color='#1A5276', zorder=6)

    # Inner modules
    for i,(lbl,fc) in enumerate([
        ('Module 1\nBusiness Reg.', '#D5E8D4'),
        ('Module 2\nLand & Property', '#DAE8FC'),
        ('Module 3\nEmployment', '#FFE6CC'),
        ('Module 4\nDoc & Cert.', '#F8CECC'),
    ]):
        box(3.9 + i*1.08, 3.0, 1.0, 0.8, lbl, fc=fc, fs=7)

    box(4.3, 4.1, 3.4, 1.0,
        'Shared Services:\nAuth · Apps · Docs · Notifications\nPayment · Tax · Audit',
        fc='#FFF9C4', ec='#B8860B', fs=7.5)

    # External actors
    box(0.1, 5.5, 2.4, 1.2, 'Citizens /\nBusiness Owners /\nJob Seekers', fc='#D5F5E3', fs=8.5, bold=True)
    box(0.1, 3.8, 2.4, 1.2, 'Government Officers /\nDepartment Heads', fc='#D6EAF8', fs=8.5, bold=True)
    box(0.1, 2.1, 2.4, 1.2, 'System\nAdministrators', fc='#FAD7A0', fs=8.5, bold=True)

    # Simulated external
    box(9.5, 5.5, 2.3, 1.1, 'Simulated\nPayment Gateway', fc='#F5EEF8', ec='#888', fs=8)
    box(9.5, 3.9, 2.3, 1.1, 'Simulated Gov.\nDatabases', fc='#F5EEF8', ec='#888', fs=8)
    box(9.5, 2.3, 2.3, 1.1, 'Simulated\nEmail / SMS', fc='#F5EEF8', ec='#888', fs=8)

    # Arrows – actors to platform
    arrow(2.5, 6.1, 3.8, 5.5, 'Submit/Track', '#1E8449')
    arrow(2.5, 4.4, 3.8, 4.4, 'Review/Decide', '#1A5276')
    arrow(2.5, 2.7, 3.8, 3.4, 'Manage', '#B9770E')

    # Arrows – platform to simulated
    arrow(8.2, 5.5, 9.5, 6.0, 'Fee payment', '#7D3C98')
    arrow(8.2, 4.5, 9.5, 4.4, 'Record lookup', '#7D3C98')
    arrow(8.2, 3.5, 9.5, 2.8, 'Notifications', '#7D3C98')

    # Dashed border for simulated
    sim_rect = mpatches.FancyBboxPatch((9.3, 2.0), 2.7, 5.0,
        boxstyle='round,pad=0.1', linestyle='--', linewidth=1.2,
        edgecolor='#888', facecolor='none', zorder=2)
    ax.add_patch(sim_rect)
    ax.text(10.65, 7.1, 'Simulated\nExternal\nSystems', ha='center', va='center',
            fontsize=8, style='italic', color='#666')

    ax.set_title('Figure 2. Operational Context Diagram (simulated external systems shown dashed)',
                 fontsize=10, style='italic', pad=8)
    plt.tight_layout()
    path = os.path.join(WORK_DIR, 'fig2.png')
    fig.savefig(path, dpi=180, bbox_inches='tight')
    plt.close(fig)
    return path

def fig3_use_case():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')

    # System boundary
    sys_rect = FancyBboxPatch((2.5,0.3),9,9.4, boxstyle='round,pad=0.2',
        linewidth=2, edgecolor='#1A5276', facecolor='#F4F9FF', zorder=1)
    ax.add_patch(sys_rect)
    ax.text(7.0, 9.55, 'Adama E-Government Service Platform', ha='center',
            fontsize=11, fontweight='bold', color='#1A5276')

    def actor(x, y, label):
        # stick figure
        ax.plot(x, y+0.55, 'o', ms=14, color='#2C3E50', zorder=5)
        ax.plot([x,x],[y+0.42,y+0.0], lw=2, color='#2C3E50', zorder=5)
        ax.plot([x-0.25,x+0.25],[y+0.3,y+0.3], lw=2, color='#2C3E50', zorder=5)
        ax.plot([x,x-0.2],[y,y-0.3], lw=2, color='#2C3E50', zorder=5)
        ax.plot([x,x+0.2],[y,y-0.3], lw=2, color='#2C3E50', zorder=5)
        ax.text(x, y-0.55, label, ha='center', va='top', fontsize=9,
                fontweight='bold', multialignment='center')

    def usecase(x, y, label, w=2.1, h=0.52):
        ell = mpatches.Ellipse((x,y), w, h, linewidth=1.3,
            edgecolor='#1A5276', facecolor='white', zorder=3)
        ax.add_patch(ell)
        ax.text(x, y, label, ha='center', va='center', fontsize=7.8,
                multialignment='center', zorder=4)

    def line(ax1,ay1,ax2,ay2,style='-',col='#555'):
        ax.plot([ax1,ax2],[ay1,ay2], ls=style, color=col, lw=1.1, zorder=2)

    # Actors
    actor(0.9, 7.5, 'Citizen\n(incl. Business\nOwner / Job Seeker)')
    actor(0.9, 3.5, 'Government\nOfficer')
    actor(0.9, 1.0, 'Department\nHead')
    actor(13.1, 5.0, 'System\nAdministrator')
    actor(13.1, 2.0, 'Visitor\n(no login)')

    # Use cases – citizen side
    ucs_citizen = [
        (4.5, 9.0, 'UC-01\nRegister Account'),
        (4.5, 8.1, 'UC-02\nLog In / Log Out'),
        (4.5, 7.2, 'UC-03\nBrowse Catalogue'),
        (4.5, 6.3, 'UC-04\nSubmit Business Reg.'),
        (4.5, 5.4, 'UC-05\nSubmit Land Info. Req.'),
        (4.5, 4.5, 'UC-06\nRegister as Job Seeker'),
        (4.5, 3.6, 'UC-07\nRequest Certificate'),
        (4.5, 2.7, 'UC-15\nTrack Application'),
        (4.5, 1.8, 'UC-17\nMake Simulated Payment'),
        (4.5, 0.9, 'UC-18\nCheck/Pay Tax Obligation'),
    ]
    for x,y,lbl in ucs_citizen:
        usecase(x,y,lbl)
        line(1.4, 7.5+0.3, x-1.05, y, col='#2C3E50')

    # Use cases – officer / dept head side
    ucs_officer = [
        (7.5, 7.5, 'UC-08\nReview Application'),
        (7.5, 6.3, 'UC-09\nRequest Correction'),
        (7.5, 5.1, 'UC-10\nApprove / Reject'),
        (7.5, 3.9, 'UC-11\nIssue Output Document'),
    ]
    for x,y,lbl in ucs_officer:
        usecase(x,y,lbl)
        line(1.4, 3.5+0.3, x-1.05, y, col='#1A5276')
        line(1.4, 1.0+0.3, x-1.05, y, col='#B9770E')  # dept head too

    # Use cases – admin side
    ucs_admin = [
        (10.5, 8.5, 'UC-12\nManage Services'),
        (10.5, 7.2, 'UC-13\nManage Users'),
        (10.5, 5.9, 'UC-14\nView Audit Log'),
    ]
    for x,y,lbl in ucs_admin:
        usecase(x,y,lbl)
        line(12.6, 5.0+0.3, x+1.05, y, col='#7D3C98')

    # Visitor
    usecase(10.5, 2.8, 'UC-16\nVerify Document')
    line(12.6, 2.0+0.3, 11.55, 2.8, col='#7B241C')

    # <<include>> lines (dashed)
    for xfrom,yfrom,xto,yto in [
        (4.5,6.3,4.5,1.8), (4.5,5.4,4.5,1.8),
        (4.5,4.5,4.5,1.8), (4.5,3.6,4.5,1.8),
    ]:
        line(xfrom,yfrom,xto,yto,style='--',col='#888')

    ax.text(4.0,1.4,'<<include>>\nPayment', fontsize=6.5, color='#888',
            ha='center', style='italic')

    ax.set_title('Figure 3. System Use Case Diagram', fontsize=11,
                 style='italic', pad=10)
    plt.tight_layout()
    path = os.path.join(WORK_DIR, 'fig3.png')
    fig.savefig(path, dpi=170, bbox_inches='tight')
    plt.close(fig)
    return path

def fig4_state_diagram():
    fig, ax = plt.subplots(figsize=(10, 9))
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis('off')

    states = {
        'START':     (5.0, 9.4),
        'Draft':     (5.0, 8.3),
        'Submitted': (5.0, 7.0),
        'Under\nReview': (5.0, 5.6),
        'Correction\nRequested': (1.8, 4.1),
        'Resubmitted': (1.8, 2.6),
        'Approved':  (7.2, 4.1),
        'Rejected':  (8.6, 5.6),
        'Completed': (7.2, 2.6),
        'END_REJ':   (8.6, 4.1),
        'END_COMP':  (7.2, 1.3),
    }

    def state_box(label, x, y, r=0.55, fc='#D6EAF8', ec='#1A5276'):
        if label in ('START',):
            ax.plot(x,y,'o',ms=16,color='#1A5276',zorder=5)
        elif label in ('END_REJ','END_COMP'):
            ax.plot(x,y,'o',ms=16,color='#1A5276',zorder=5)
            ax.plot(x,y,'o',ms=10,color='white',zorder=6)
            ax.plot(x,y,'o',ms=6,color='#1A5276',zorder=7)
        else:
            ell = mpatches.Ellipse((x,y),2.0,0.72, linewidth=1.8,
                edgecolor=ec, facecolor=fc, zorder=3)
            ax.add_patch(ell)
            ax.text(x,y,label,ha='center',va='center',fontsize=9,
                    fontweight='bold',zorder=4,multialignment='center')

    state_colors = {
        'Draft':('#FEF9E7','#B7950B'),
        'Submitted':('#D5F5E3','#1E8449'),
        'Under\nReview':('#D6EAF8','#1A5276'),
        'Correction\nRequested':('#FAD7A0','#B9770E'),
        'Resubmitted':('#FDEDEC','#C0392B'),
        'Approved':('#D5F5E3','#1E8449'),
        'Rejected':('#FADBD8','#C0392B'),
        'Completed':('#D5F5E3','#1E8449'),
    }
    for lbl,(x,y) in states.items():
        fc,ec = state_colors.get(lbl,('#EEE','#555'))
        state_box(lbl,x,y,fc=fc,ec=ec)

    def arr(x1,y1,x2,y2,label='',color='#333',offset=(0,0.12)):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),
            arrowprops=dict(arrowstyle='-|>',color=color,lw=1.6),zorder=5)
        mx,my=(x1+x2)/2+offset[0],(y1+y2)/2+offset[1]
        if label:
            ax.text(mx,my,label,ha='center',va='bottom',fontsize=7.8,
                color=color,style='italic',
                bbox=dict(fc='white',ec='none',pad=1),zorder=6)

    # Transitions
    arr(5.0,9.2, 5.0,8.68,'',color='#333')                        # START→Draft
    arr(5.0,7.98,5.0,7.38,'Citizen: Submit','#1E8449')          # Draft→Submitted
    arr(5.0,6.68,5.0,5.96,'Officer: Take for Review','#1A5276') # Submitted→Under Review
    # Under Review → Correction
    arr(4.0,5.6, 2.8,4.4,'Officer: Request Correction','#B9770E',(-0.3,0.1))
    # Under Review → Approved
    arr(6.0,5.6, 6.2,4.4,'Officer: Approve','#1E8449',(0.5,0.1))
    # Under Review → Rejected
    arr(5.9,5.9, 7.7,5.6,'Officer: Reject','#C0392B',(0.0,0.15))
    # Correction → Resubmitted
    arr(1.8,3.76,1.8,3.04,'Citizen: Resubmit','#B9770E',(-1.5,0))
    # Resubmitted → Under Review
    ax.annotate('',xy=(3.5,5.4),xytext=(2.8,2.8),
        arrowprops=dict(arrowstyle='-|>',color='#1A5276',lw=1.6,
                        connectionstyle='arc3,rad=-0.35'),zorder=5)
    ax.text(1.5,4.0,'Officer:\nTake for\nReview',ha='center',va='center',
            fontsize=7.5,color='#1A5276',style='italic')
    # Approved → Completed
    arr(7.2,3.78,7.2,3.1,'System: Generate Output','#1E8449',(1.5,0))
    # Rejected → END
    arr(8.6,5.26,8.6,4.44,'',color='#C0392B')
    # Completed → END
    arr(7.2,2.28,7.2,1.65,'',color='#1E8449')

    ax.text(5.0,0.3,
        'All invalid transitions (e.g. Citizen approving) are blocked by the system.',
        ha='center',va='center',fontsize=8,style='italic',color='#555')
    ax.set_title('Figure 4. Application State-Transition Diagram',
                 fontsize=11,style='italic',pad=8)
    plt.tight_layout()
    path = os.path.join(WORK_DIR,'fig4.png')
    fig.savefig(path,dpi=180,bbox_inches='tight')
    plt.close(fig)
    return path

def fig5_activity():
    fig, ax = plt.subplots(figsize=(13, 14))
    ax.set_xlim(0,13); ax.set_ylim(0,14); ax.axis('off')

    # Swimlane headers
    lanes = [('CITIZEN',(0.1,0,4.2,14),'#EAF4FB'),
             ('SYSTEM',(4.3,0,4.2,14),'#EAFAF1'),
             ('OFFICER',(8.6,0,4.3,14),'#FEF9E7')]
    for lbl,(lx,ly,lw,lh),fc in lanes:
        rect = plt.Rectangle((lx,ly),lw,lh,linewidth=1.2,
            edgecolor='#555',facecolor=fc,zorder=1,alpha=0.5)
        ax.add_patch(rect)
        ax.text(lx+lw/2, 13.7, lbl, ha='center', va='center',
                fontsize=11, fontweight='bold', color='#1A5276', zorder=5)

    def act_box(x,y,w,h,label,fc='#D6EAF8',ec='#1A5276'):
        rect=FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.12',
            linewidth=1.3,edgecolor=ec,facecolor=fc,zorder=3)
        ax.add_patch(rect)
        ax.text(x,y,label,ha='center',va='center',fontsize=8.5,
                multialignment='center',zorder=4)

    def diamond(x,y,w,h,label,fc='#FEF9E7',ec='#B7950B'):
        diamond_x=[x,x+w/2,x,x-w/2,x]
        diamond_y=[y+h/2,y,y-h/2,y,y+h/2]
        ax.fill(diamond_x,diamond_y,color=fc,zorder=3)
        ax.plot(diamond_x,diamond_y,color=ec,lw=1.3,zorder=4)
        ax.text(x,y,label,ha='center',va='center',fontsize=8,zorder=5,multialignment='center')

    def arrow(x1,y1,x2,y2,lbl='',lbl_offset=(0.1,0)):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),
            arrowprops=dict(arrowstyle='-|>',color='#333',lw=1.4),zorder=6)
        if lbl:
            mx,my=(x1+x2)/2+lbl_offset[0],(y1+y2)/2+lbl_offset[1]
            ax.text(mx,my,lbl,ha='left',va='center',fontsize=8,color='#555',
                    bbox=dict(fc='white',ec='none',pad=1),zorder=7)

    # Start node
    ax.plot(2.15,13.1,'o',ms=16,color='#1A5276',zorder=5)

    # Citizen actions
    act_box(2.15,12.3,3.4,0.6,'Browse Service Catalogue')
    act_box(2.15,11.4,3.4,0.6,'Select Service & Read Details')
    act_box(2.15,10.5,3.4,0.6,'Fill Application Form')
    act_box(2.15,9.6, 3.4,0.6,'Upload Supporting Documents')

    diamond(2.15,8.7,2.6,0.8,'All fields\n& docs OK?')
    act_box(2.15,7.8, 3.4,0.6,'Submit Application')

    # System actions
    act_box(6.4,7.0, 3.6,0.6,'Assign Reference Number\nSet Status: Submitted')
    act_box(6.4,6.1, 3.6,0.6,'Send Submitted Notification')

    diamond(6.4,5.2,2.6,0.8,'Fee\nRequired?')
    act_box(2.15,5.2,3.4,0.6,'Complete Simulated Payment')
    act_box(6.4,4.3, 3.6,0.6,'Record Payment Transaction\nGenerate Receipt')

    # Officer actions
    act_box(10.75,3.5,3.6,0.6,'Officer: Open Application\nSet: Under Review')

    diamond(10.75,2.5,3.0,0.8,'Decision?')
    act_box(10.75,1.4,3.0,0.6,'Approve')
    act_box(7.3,1.4,2.8,0.6,'Request Correction')

    # Reject branch
    ax.text(12.4,2.5,'Reject',ha='left',va='center',fontsize=8,style='italic',color='#C0392B')

    act_box(6.4,3.5,3.6,0.6,'System: Generate Output PDF\nSet: Completed')
    act_box(2.15,3.5,3.4,0.6,'Citizen: Download Document')

    act_box(2.15,1.4,3.4,0.6,'Citizen: Correct &\nResubmit Application')

    # End node
    ax.plot(10.75,0.4,'o',ms=16,color='#1A5276',zorder=5)
    ax.plot(10.75,0.4,'o',ms=10,color='white',zorder=6)
    ax.plot(10.75,0.4,'o',ms=6,color='#1A5276',zorder=7)

    # Arrows
    arrow(2.15,13.0,2.15,12.6)
    arrow(2.15,12.0,2.15,11.7)
    arrow(2.15,11.1,2.15,10.8)
    arrow(2.15,10.2,2.15,9.9)
    arrow(2.15,9.3,2.15,9.1)
    # diamond YES
    arrow(2.15,8.3,2.15,8.1,'Yes')
    # diamond NO
    ax.annotate('',xy=(0.5,9.6),xytext=(1.0,8.7),
        arrowprops=dict(arrowstyle='-|>',color='#C0392B',lw=1.4),zorder=6)
    ax.text(0.3,9.2,'No\n(fix)',ha='center',fontsize=8,color='#C0392B')

    arrow(2.15,7.5,2.15,7.3)
    arrow(3.9,7.8,4.6,7.2)   # submit → system
    arrow(6.4,6.7,6.4,6.4)
    arrow(6.4,5.8,6.4,5.6)
    # fee yes
    arrow(5.1,5.2,3.85,5.2,'Yes')
    arrow(2.15,4.9,2.15,4.3)
    arrow(3.85,5.2,4.6,4.9,'',)
    # fee no
    ax.annotate('',xy=(6.4,4.6),xytext=(6.4,4.6),
        arrowprops=dict(arrowstyle='-|>',color='#555',lw=1.4),zorder=6)
    arrow(7.7,5.2,8.5,5.2,'No')
    arrow(8.5,5.2,8.5,3.8)
    arrow(8.5,3.8,9.0,3.8)

    arrow(6.4,4.0,6.4,3.8)
    arrow(10.75,3.2,10.75,2.9)

    # Decision arrows
    arrow(10.75,2.1,10.75,1.7,'Approve')
    arrow(9.25,2.5,7.7,1.7,'Correct')
    # Reject → End
    ax.annotate('',xy=(12.5,0.6),xytext=(12.2,2.5),
        arrowprops=dict(arrowstyle='-|>',color='#C0392B',lw=1.4),zorder=6)

    # Approve → system generates
    arrow(10.75,1.1,10.75,0.6)   # end

    arrow(9.25,1.4,8.2,3.8)   # approve → system generate output
    arrow(6.4,3.2,6.4,3.0)
    arrow(4.95,3.5,3.85,3.5)  # sys gen → citizen download
    arrow(2.15,3.2,2.15,2.8)

    # Correction resubmit loop
    ax.annotate('',xy=(2.15,1.7),xytext=(2.15,1.7),
        arrowprops=dict(arrowstyle='-|>',color='#B9770E',lw=1.4),zorder=6)
    arrow(6.3,1.4,3.5,1.4)   # correction notice → citizen
    ax.annotate('',xy=(2.15,7.6),xytext=(0.3,1.4),
        arrowprops=dict(arrowstyle='-|>',color='#B9770E',lw=1.4,
                        connectionstyle='arc3,rad=0.4'),zorder=6)
    ax.text(0.1,4.5,'Resubmit\n(loop)',ha='center',va='center',fontsize=7.5,
            color='#B9770E',style='italic',rotation=90)

    ax.set_title('Figure 5. Application Workflow Activity Diagram (swimlane)',
                 fontsize=11,style='italic',pad=8)
    plt.tight_layout()
    path = os.path.join(WORK_DIR,'fig5.png')
    fig.savefig(path,dpi=170,bbox_inches='tight')
    plt.close(fig)
    return path

print('Generating diagrams...')
FIG1 = fig1_stakeholder_grid()
FIG2 = fig2_context_diagram()
FIG3 = fig3_use_case()
FIG4 = fig4_state_diagram()
FIG5 = fig5_activity()
print('All 5 diagrams generated.')

# ─────────────────────────────────────────────────────────────────────────────
#  DOCUMENT BUILDER
# ─────────────────────────────────────────────────────────────────────────────
doc = Document()

# ── Page setup: A4, 1-inch margins ──────────────────────────────────────────
for sec in doc.sections:
    sec.page_height   = Cm(29.7)
    sec.page_width    = Cm(21.0)
    sec.top_margin    = Inches(1.0)
    sec.bottom_margin = Inches(1.0)
    sec.left_margin   = Inches(1.0)
    sec.right_margin  = Inches(1.0)

# ── Style definitions ────────────────────────────────────────────────────────
def _run_font(run, size, bold=False, italic=False, name='Times New Roman'):
    run.font.name  = name
    run.font.size  = Pt(size)
    run.bold       = bold
    run.italic     = italic

def _para_fmt(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
              space_before=0, space_after=6, line_spacing=1.5):
    pf = p.paragraph_format
    pf.alignment         = align
    pf.space_before      = Pt(space_before)
    pf.space_after       = Pt(space_after)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing      = line_spacing

def add_body(text='', bold=False, italic=False,
             align=WD_ALIGN_PARAGRAPH.JUSTIFY,
             sb=0, sa=6, ls=1.5, size=12):
    p = doc.add_paragraph()
    _para_fmt(p, align=align, space_before=sb, space_after=sa, line_spacing=ls)
    if text:
        r = p.add_run(text)
        _run_font(r, size, bold=bold, italic=italic)
    return p

def add_h1(text):
    p = doc.add_paragraph(style='Heading 1')
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after  = Pt(6)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing  = 1.0
    p.clear()
    r = p.add_run(text)
    _run_font(r, 16, bold=True)
    return p

def add_h2(text):
    p = doc.add_paragraph(style='Heading 2')
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after  = Pt(4)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing  = 1.0
    p.clear()
    r = p.add_run(text)
    _run_font(r, 14, bold=True)
    return p

def add_h3(text):
    p = doc.add_paragraph(style='Heading 3')
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after  = Pt(3)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing  = 1.0
    p.clear()
    r = p.add_run(text)
    _run_font(r, 12, bold=True)
    return p

def add_bullet(text, level=0, size=12):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent   = Inches(0.4*(level+1))
    p.paragraph_format.space_after   = Pt(3)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing  = 1.3
    r = p.add_run(text)
    _run_font(r, size)
    return p

def add_caption(text, fig=True):
    p = doc.add_paragraph()
    p.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(10)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing  = 1.0
    r = p.add_run(text)
    _run_font(r, 10, bold=True, italic=True)

def add_image(path, width=Inches(6.0)):
    doc.add_picture(path, width=width)
    # centre the last paragraph (the picture paragraph)
    last = doc.paragraphs[-1]
    last.alignment = WD_ALIGN_PARAGRAPH.CENTER

def page_break():
    doc.add_page_break()

# ── Table builder ─────────────────────────────────────────────────────────────
def shade_cell(cell, hex_color='D9D9D9'):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_color)
    tcPr.append(shd)

def set_repeat_header(table):
    tr   = table.rows[0]._tr
    trPr = tr.get_or_add_trPr()
    tbl_hdr = OxmlElement('w:tblHeader')
    trPr.append(tbl_hdr)

def add_table(headers, rows, col_widths=None, hdr_color='BDD7EE', data_size=10):
    n = len(headers)
    t = doc.add_table(rows=1+len(rows), cols=n)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    # header row
    hcells = t.rows[0].cells
    for i,h in enumerate(headers):
        shade_cell(hcells[i], hdr_color)
        hcells[i].text = ''
        r = hcells[i].paragraphs[0].add_run(h)
        _run_font(r, 10, bold=True)
        hcells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        hcells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    set_repeat_header(t)
    # data rows
    for ri, row_data in enumerate(rows):
        cells = t.rows[ri+1].cells
        for ci, val in enumerate(row_data):
            cells[ci].text = ''
            p = cells[ci].paragraphs[0]
            r = p.add_run(str(val))
            _run_font(r, data_size)
            p.paragraph_format.space_after  = Pt(2)
            p.paragraph_format.space_before = Pt(2)
    # widths
    if col_widths:
        for row in t.rows:
            for i,w in enumerate(col_widths):
                if i < len(row.cells):
                    row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t

def tbl_caption(text):
    p = doc.add_paragraph()
    p.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing  = 1.0
    r = p.add_run(text)
    _run_font(r, 10, bold=True, italic=True)

# ═════════════════════════════════════════════════════════════════════════════
#  COVER PAGE
# ═════════════════════════════════════════════════════════════════════════════
def build_cover():
    for _ in range(3): add_body()

    for txt, sz, bd in [
        ('ADAMA SCIENCE AND TECHNOLOGY UNIVERSITY', 16, True),
        ('Department of Software Engineering',       14, False),
        ('Introduction to Systems Engineering',      13, False),
    ]:
        p = add_body(txt, bold=bd, align=WD_ALIGN_PARAGRAPH.CENTER, sa=4, ls=1.0, size=sz)

    add_body()
    p = add_body('PHASE 1 AND PHASE 2 COMBINED REPORT',
                 bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=4, ls=1.0, size=16)

    p = add_body('Problem Definition, Stakeholder Analysis, and Requirements Engineering',
                 italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=6, ls=1.0, size=12)

    add_body()
    p = add_body('Design of a Centralized E-Government Service Platform\nfor Adama City, Ethiopia',
                 bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=10, ls=1.2, size=14)

    add_body()
    add_body('Prepared by:', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=4, ls=1.0)

    team = [
        ('1','Baran Abdeta Atomsa','UGR/30224/15'),
        ('2','Belete Alemu Bezabih','UGR/26433/14'),
        ('3','Bemnet Abebe Anjejo','UGR/34012/16'),
        ('4','Bonsa Bedaso Tufa','UGR/26103/14'),
        ('5','Cherinet Derbie Mamo','UGR/34158/16'),
        ('6','Dagim Mekonin Ashenafi','UGR/30362/15'),
        ('7','Elham Seid Ahmed','UGR/34286/16'),
        ('8','Eyuel Ashenafi Zeleke','UGR/34382/16'),
        ('9','Feven Korso Edao','UGR/34409/16'),
        ('10','Firezer Gelan Delansisa','UGR/26828/14'),
        ('11','Foziya Jemal Abebaw','UGR/34468/16'),
        ('12','Gemechis Adugna Gemeda','UGR/25945/14'),
        ('13','Hailegebriel Bekalu Bula','UGR/34534/16'),
    ]
    add_table(['No.','Student Name','ID Number'], team,
              col_widths=[0.4,3.2,1.8], hdr_color='BDD7EE', data_size=11)

    add_body()
    add_body('Instructor: [Name of instructor to be added]',
             align=WD_ALIGN_PARAGRAPH.CENTER, sa=3, ls=1.0)
    add_body('Date: December 2026',
             align=WD_ALIGN_PARAGRAPH.CENTER, sa=3, ls=1.0)
    add_body('Document Status: Draft 3.0 — Submitted for Review and Approval',
             align=WD_ALIGN_PARAGRAPH.CENTER, sa=3, ls=1.0)
    page_break()

build_cover()

# ═════════════════════════════════════════════════════════════════════════════
#  TABLE OF CONTENTS (placeholder — user updates in Word)
# ═════════════════════════════════════════════════════════════════════════════
def build_toc():
    add_h1('Table of Contents')
    toc_items = [
        ('List of Figures',''),
        ('List of Tables',''),
        ('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',''),
        ('1.  Introduction',''),
        ('    1.1  Background',''),
        ('    1.2  Project Context',''),
        ('    1.3  Approved Decisions',''),
        ('    1.4  Report Conventions',''),
        ('2.  Problem Definition',''),
        ('    2.1  Approach',''),('    2.2  Problem Statement',''),
        ('    2.3  Problem Areas',''),('    2.4  Root-Cause View',''),
        ('    2.5  Desired Situation',''),
        ('3.  Project Purpose',''),
        ('4.  Objectives',''),
        ('    4.1  General Objective',''),('    4.2  Specific Objectives',''),
        ('5.  Stakeholder Identification and Analysis',''),
        ('6.  Proposed Stakeholder Validation Plan',''),
        ('7.  Stakeholder Needs',''),
        ('8.  Concept of Operations (High-Level)',''),
        ('9.  System Scope and Boundaries',''),
        ('10. Assumptions and Items to Verify',''),
        ('11. Constraints and Risks',''),
        ('12. Phase 1 Summary and Link to Phase 2',''),
        ('PHASE 2: REQUIREMENTS ENGINEERING',''),
        ('13. Introduction to Requirements Engineering',''),
        ('14. Stakeholder Requirements',''),
        ('15. System Requirements',''),
        ('    15.1  Functional Requirements',''),
        ('    15.2  Non-Functional Requirements',''),
        ('16. Interface Requirements',''),
        ('17. Data Requirements',''),
        ('18. Use Case Analysis',''),
        ('19. Application Workflow and State Model',''),
        ('20. Requirements Prioritization',''),
        ('21. Requirements Traceability Matrix',''),
        ('22. Verification and Validation Plan',''),
        ('23. Requirements Risks, Constraints, and Open Issues',''),
        ('24. Phase 2 Summary and Outputs',''),
        ('References',''),
    ]
    for entry, _ in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_after  = Pt(2)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        p.paragraph_format.line_spacing = 1.1
        bold = not entry.startswith(' ') and entry not in ('List of Figures','List of Tables')
        r = p.add_run(entry)
        _run_font(r, 11, bold=bold)
    page_break()

    # List of Figures
    add_h1('List of Figures')
    for f in [
        'Figure 1.  Stakeholder Influence and Interest Grid',
        'Figure 2.  Operational Context Diagram',
        'Figure 3.  System Use Case Diagram',
        'Figure 4.  Application State-Transition Diagram',
        'Figure 5.  Application Workflow Activity Diagram',
    ]:
        p = doc.add_paragraph(); p.paragraph_format.space_after=Pt(3)
        r = p.add_run(f); _run_font(r,11)
    add_body()

    # List of Tables
    add_h1('List of Tables')
    for t in [
        'Table 1.   Approved project decisions',
        'Table 2.   Possible problem areas (hypotheses)',
        'Table 3.   Specific objectives',
        'Table 4.   Proposed stakeholder offices',
        'Table 5.   Stakeholder analysis',
        'Table 6.   Possible stakeholder concerns',
        'Table 7.   Proposed validation activities',
        'Table 8.   Validation status register',
        'Table 9.   Needs of citizens, business owners, and job seekers',
        'Table 10.  Needs of officers and department heads',
        'Table 11.  Needs of administrators, IT support, and finance staff',
        'Table 12.  Needs of city administration management',
        'Table 13.  Preliminary needs prioritization',
        'Table 14.  Proposed first prototype services',
        'Table 15.  Modules, full service list, and prototype services',
        'Table 16.  External entities and their treatment',
        'Table 17.  Assumptions',
        'Table 18.  Items requiring verification',
        'Table 19.  Project constraints',
        'Table 20.  System constraints',
        'Table 21.  Preliminary risks',
        'Table 22–34. Functional requirements (by category)',
        'Table 35.  Non-functional requirements',
        'Table 36.  Interface requirements',
        'Table 37.  Data requirements',
        'Table 38.  Application status transitions',
        'Table 39.  MoSCoW prioritization',
        'Table 40.  Requirements traceability matrix',
        'Table 41.  Verification and validation plan',
        'Table 42.  Requirements risks, constraints, and open issues',
    ]:
        p = doc.add_paragraph(); p.paragraph_format.space_after=Pt(3)
        r = p.add_run(t); _run_font(r,11)
    page_break()

build_toc()

# ═════════════════════════════════════════════════════════════════════════════
#  PHASE 1 BANNER
# ═════════════════════════════════════════════════════════════════════════════
p = add_body('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',
             bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=10, ls=1.0, size=14)

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 1
# ═════════════════════════════════════════════════════════════════════════════
add_h1('1. Introduction')

add_h2('1.1 Background')
add_body('Governments in many countries are moving public services from paper-based, counter-based processes to online systems. This is commonly called electronic government (e-government). The general aim is to make services easier to reach, faster to process, more transparent, and less dependent on repeated physical visits.')
add_body('The city of Adama already has an E-Service Platform [6]. In this project that platform is used only as a reference for understanding which government services exist and what information they typically require. This project does not copy or redesign it. Its purpose is to design a new, centralized, modular platform from a systems engineering perspective and to build a working prototype.')
add_body('The proposed platform brings services from four areas into one web application:')
for i in ['Business Registration and Licensing.','Land and Property Services.','Employment and Job Seeker Services.','Document and Certificate Services.']:
    add_bullet(i)
add_body('It also provides shared services for all modules: user authentication, application management, document management, notifications, payment processing, and a basic tax inquiry and simulated tax payment feature.')

add_h2('1.2 Project Context')
add_body('This work is a project of the course Introduction to Systems Engineering in the Department of Software Engineering, Adama Science and Technology University. It follows the mandatory Systems Engineering life cycle framework of the course guidelines [5], which is consistent with the general life cycle approach of ISO/IEC/IEEE 15288 [1] and the INCOSE Systems Engineering Handbook [4]. This combined report covers Phase 1 (Problem Definition and Stakeholder Analysis) and Phase 2 (Requirements Engineering). Their results form the foundation for the later phases: Conceptual Design, Preliminary Design, Detailed Design and Development, and Implementation of a sample prototype.')

add_h2('1.3 Approved Decisions')
add_body('The project team approved the following decisions after reviewing the preliminary development specification and the first draft of this report.')
tbl_caption('Table 1. Approved project decisions')
add_table(['No.','Decision'],[
    ['D1','Keep the four proposed main modules.'],
    ['D2','Include basic tax inquiry and simulated tax payment as a shared payment feature, not as a fifth module.'],
    ['D3','Use simulated payments instead of real banking integration.'],
    ['D4','Use a modular monolith architecture.'],
    ['D5','Implement at least one complete working service from each of the four modules first.'],
    ['D6','Keep external government and banking integrations simulated.'],
    ['D7','Build a web application for citizens, government officers, and administrators.'],
    ['D8','Use a standard academic report structure with IEEE citation style, unless the university specifies another style.'],
    ['D9','Include a proposed interview and questionnaire plan to validate items V-1 and V-2. These are planned activities, not completed ones.'],
    ['D10','Keep the existing stakeholder list and add proposed offices as stakeholder groups, with official names and responsibilities marked for verification.'],
    ['D11','Propose the first prototype services: New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request.'],
    ['D12','Include a simple, high-level Concept of Operations (ConOps) in Phase 1. Detailed use cases and technical design are left for later phases.'],
], col_widths=[0.5,6.5])

add_h2('1.4 Report Conventions')
add_body('This report does not state official statistics, government procedures, fees, or legal requirements. Where such information would normally be needed, the report uses one of the following labels:')
for i in [
    '[A-n] is an assumption made by the project team. It must be confirmed or corrected.',
    '[V-n] is an item requiring verification with an official source, the instructor, or stakeholders.',
    'Proposed marks an item that the project team suggests but that has not been confirmed or carried out.',
    'Sample values and sample data used in the prototype are not official values.',
]:
    add_bullet(i)

# ═════════════════════════════════════════════════════════════════════════════
#  SECTIONS 2–4
# ═════════════════════════════════════════════════════════════════════════════
add_h1('2. Problem Definition')
add_h2('2.1 Approach to Defining the Problem')
add_body('A problem statement in systems engineering describes the current situation, the gap between that situation and the desired one, and who is affected. Because no verified statistics or official process data are available to this report, the problem is described in qualitative terms, based on commonly recognized challenges of traditional or partially digital public service delivery. These challenges are treated as hypotheses to be validated through the proposed stakeholder validation plan in Section 6, observation of the existing platform, and review of official documents. [V-1]')

add_h2('2.2 Problem Statement')
add_body('Citizens and business owners who need services from the city administration — such as registering a business, obtaining or renewing a license, handling land and property matters, registering as a job seeker, or requesting certificates — may need to deal with different offices, procedures, and forms for each service. Where services are available online, they may be presented in separate or loosely connected systems. This can make it difficult for users to find the right service, know which documents are required, submit them correctly, pay fees, and follow the progress of an application.')
add_body('On the government side, officers may need to review applications, check supporting documents, request corrections, and record decisions. Without a consistent and centralized workflow, this work can become repetitive and hard to monitor. Administrators and managers may also lack a single place to see the status and volume of service requests.')
add_body('There is therefore a need for one centralized, secure, and easy-to-use web platform that gives citizens and businesses a consistent way to request and track government services, and gives officers and administrators a consistent way to process, manage, and monitor those services.')

add_h2('2.3 Problem Areas')
add_body('The table below lists problem areas that this project will address. Each is a hypothesis to be validated. [V-1]')
tbl_caption('Table 2. Possible problem areas (hypotheses)')
add_table(['Area','Possible problem','Who is affected'],[
    ['Access','Users may need to visit offices physically for information or submission.','Citizens, businesses'],
    ['Information','Requirements, fees, and steps may be unclear or scattered.','Citizens, businesses'],
    ['Consistency','Different services may use different processes and formats.','All users'],
    ['Document handling','Paper or separately stored documents may be lost, duplicated, or hard to check.','Citizens, officers'],
    ['Tracking','Applicants may not easily know the status of their application.','Citizens, businesses'],
    ['Communication','Requests for corrections or decisions may not reach applicants promptly.','Citizens, officers'],
    ['Payment','Paying fees or taxes may require separate steps or visits.','Citizens, businesses'],
    ['Workload','Officers may spend time on manual checking and record keeping.','Officers'],
    ['Oversight','Managers may find it difficult to monitor workload and performance.','Administrators, managers'],
    ['Verification','It may be difficult to confirm quickly whether an issued document is genuine.','Citizens, third parties'],
    ['Security & privacy','Personal and business data must be protected.','All users'],
], col_widths=[1.4,3.4,2.2])

add_h2('2.4 Root-Cause View')
add_body('The problem areas can be grouped into four broad causes. They are a working analysis, not established facts.')
for i in ['Fragmentation: services are delivered through separate processes or systems.','Limited standardization: workflows, statuses, and forms are not uniform across services.','Limited visibility: applicants and managers cannot easily see progress or workload.','Heavy manual effort: checking, recording, and communicating are largely manual.']:
    add_bullet(i)
add_body('The proposed platform responds to these causes with one shared application workflow, one shared document and payment service, one notification mechanism, and role-based dashboards for each user group.')

add_h2('2.5 Desired Situation')
add_body('Citizens and business owners register once, find the service they need, submit an application with documents from their own device, pay applicable fees in a simulated environment, receive notifications, and track progress. Officers handle applications through a structured dashboard. Administrators manage users and services and can see summary information.')

add_h1('3. Project Purpose')
add_body('The purpose of this project is to apply the Systems Engineering process to analyse, design, and prototype a centralized, modular web-based E-Government Service Platform for Adama city. Through a working sample prototype, the project aims to show how services from different government areas can be provided through one platform with common authentication, application management, document management, notification, and payment features.')
add_body('The project also has an academic purpose: to demonstrate a structured systems engineering life cycle, including problem definition, requirements, design, implementation, testing, and evolution planning, on a realistic public-sector problem.')

add_h1('4. Objectives')
add_h2('4.1 General Objective')
add_body('To design and develop a prototype of a centralized, secure, and user-friendly web-based E-Government Service Platform for Adama city that allows citizens and businesses to request and track government services online, and allows government officers and administrators to process and manage those services efficiently.')

add_h2('4.2 Specific Objectives')
add_body('The specific objectives are written so that they can be verified later.')
tbl_caption('Table 3. Specific objectives')
add_table(['ID','Specific objective'],[
    ['SO-1','To identify and analyse the stakeholders of the platform and document their needs, concerns, and expectations.'],
    ['SO-2','To define a clear system scope, boundary, assumptions, and constraints for the prototype.'],
    ['SO-3','To describe a high-level concept of operations showing how each user group will use the platform.'],
    ['SO-4','To specify functional and non-functional requirements in the Requirements Engineering phase.'],
    ['SO-5','To design a centralized modular monolith architecture with shared services and four service modules.'],
    ['SO-6','To design secure authentication and role-based access for citizens, officers, and administrators.'],
    ['SO-7','To design a generic application workflow supporting submission, review, correction, approval, rejection, and tracking.'],
    ['SO-8','To design and implement document upload and management, notifications, and simulated payment processing, including basic tax inquiry and simulated tax payment as a shared feature.'],
    ['SO-9','To implement at least one complete working service from each module in the first prototype: New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request.'],
    ['SO-10','To provide an officer dashboard and an administrative dashboard.'],
    ['SO-11','To test and evaluate the prototype against the defined requirements.'],
    ['SO-12','To plan operation, support, failure reporting (FRACAS), and the future evolution and retirement of the system.'],
], col_widths=[0.6,6.4])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 5 – STAKEHOLDER IDENTIFICATION AND ANALYSIS
# ═════════════════════════════════════════════════════════════════════════════
add_h1('5. Stakeholder Identification and Analysis')

add_h2('5.1 Definition and Method')
add_body('A stakeholder is any person, group, or organization that is affected by the system, can affect it, or has an interest in its success [4]. In this phase, stakeholders are identified from the project description and general knowledge of how public service platforms operate. Their actual interests must be validated through the activities proposed in Section 6. [V-2]')

add_h2('5.2 Stakeholder Identification')
add_body('Primary stakeholders (use the system directly)', bold=True, sa=2, ls=1.0)
for i in ['Citizens (individuals requesting services).','Business owners (requesting business-related services).','Job seekers (requesting employment-related services).','Government officers (process applications).','System administrators (manage the platform).']:
    add_bullet(i)
add_body('Secondary stakeholders (affected by or supporting the system)', bold=True, sb=4, sa=2, ls=1.0)
for i in ['Department heads or supervisors in each service area.','Adama city administration management (policy and oversight).','IT and technical support staff of the administration. [A-1]','Banks and payment service providers (future real payment integration; simulated in this project).','Other government agencies that hold related records, such as land, identity, or tax authorities (future integration; simulated in this project).']:
    add_bullet(i)
add_body('Other stakeholders', bold=True, sb=4, sa=2, ls=1.0)
for i in ['The project team and the course instructor.','Future developers and maintainers.','Regulators or bodies responsible for data protection and e-service rules. [V-3]']:
    add_bullet(i)

add_h3('5.2.1 Proposed Stakeholder Offices')
add_body('The following offices are proposed as stakeholder groups. They are working labels based on the four modules and the shared features of the platform. Their official names and responsibilities have not been verified and must be confirmed before they are used as facts in later phases. [A-12] [V-7]')
tbl_caption('Table 4. Proposed stakeholder offices (to be verified)')
add_table(['Proposed office','Assumed relation to the platform','Official name','Responsibility'],[
    ['Business Registration and Licensing Office','Assumed to handle business-related requests of Module 1; officers of this office would review those applications.','To be verified','To be verified'],
    ['Land Administration Office','Assumed to handle land and property requests of Module 2.','To be verified','To be verified'],
    ['Employment and Job Seeker Services Office','Assumed to handle job seeker requests of Module 3.','To be verified','To be verified'],
    ['Document and Certificate Issuing Office','Assumed to handle certificate and document requests of Module 4.','To be verified','To be verified'],
    ['City Administration IT Department','Assumed to operate, support, and maintain a deployed platform.','To be verified','To be verified'],
    ['Finance or Revenue Office','Assumed to be relevant to fee collection records and to the tax inquiry and tax payment shared feature.','To be verified','To be verified'],
], col_widths=[1.8,2.6,1.1,1.5])

add_h2('5.3 Stakeholder Analysis')
add_body('Influence and interest are qualitative estimates (High, Medium, Low) used for planning. They are working assumptions. [A-2]')
tbl_caption('Table 5. Stakeholder analysis (working estimates)')
add_table(['Stakeholder','Role in relation to the system','Interest','Influence','Engagement approach'],[
    ['Citizens','Request services, upload documents, pay, track','High','Medium','Questionnaire; usability testing'],
    ['Business owners','Request business services, renew licenses','High','Medium','Interview or questionnaire; usability testing'],
    ['Job seekers','Register, obtain and renew cards','High','Low–Medium','Questionnaire; usability testing'],
    ['Government officers','Review and decide on applications','High','High','Interviews; involve in design review'],
    ['System administrators','Manage users, services, settings','High','High','Consult on management and security needs'],
    ['Department heads','Oversee workload and decisions','High','High','Interviews on approval and reporting needs'],
    ['Proposed service offices (four)','Own the service areas of the four modules','High','High','Verify names and roles; interviews'],
    ['City administration management','Policy, approval, oversight','Medium','High','Keep informed; align with official goals'],
    ['IT Department / Technical Support','Operate and maintain','Medium','Medium','Interview on deployment and support'],
    ['Finance or Revenue Office (proposed)','Fees and tax-related records','Medium','High','Verify role; consult on payment and tax inquiry needs'],
    ['Banks and payment providers','Would process real payments in future','Low','Medium','Define a simulated interface'],
    ['Other agencies (land, ID, tax)','Hold related records','Low','Medium','Define simulated data sources'],
    ['Data protection regulators','Set privacy and security rules','Medium','High','Verify applicable rules [V-3]'],
    ['Project team and instructor','Design, build, evaluate','High','High','Regular reviews'],
], col_widths=[1.5,1.9,0.7,0.8,2.1])

add_h2('5.4 Influence and Interest Grid')
add_body('Figure 1 groups the stakeholders by their estimated influence and interest. The placement follows the working estimates in Table 5 and is not based on measured data.')
add_image(FIG1, width=Inches(6.2))
add_caption('Figure 1. Stakeholder Influence and Interest Grid (working estimates)')

add_h2('5.5 Stakeholder Concerns and Risks')
tbl_caption('Table 6. Possible stakeholder concerns')
add_table(['Stakeholder','Possible concern'],[
    ['Citizens and businesses','Difficulty of use, loss of documents, privacy of personal data, trust in online payment.'],
    ['Officers and department heads','Extra workload during change, unclear responsibilities, errors in digital records.'],
    ['Administrators and IT support','Security, system reliability, user management effort, maintenance.'],
    ['Finance or Revenue Office (proposed)','Accuracy of payment and tax-related records, separation between sample and real data.'],
    ['Management','Cost, compliance with regulations, accountability.'],
    ['All','Unauthorized access to data, system downtime.'],
], col_widths=[2.2,4.8])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTIONS 6–8
# ═════════════════════════════════════════════════════════════════════════════
add_h1('6. Proposed Stakeholder Validation Plan')
add_body('Status of this section: The interviews and questionnaires described below are proposed validation activities. None of them has been carried out. Nothing in this report is a result of interviews, questionnaires, or surveys. The findings, if the activities are later carried out, will be recorded separately.', italic=True)

add_h2('6.1 Purpose')
add_body('The plan aims to validate two groups of items: [V-1], the actual problems of current service delivery in Adama, and [V-2], the real needs and priorities of each stakeholder group. It is kept simple and suitable for a student project.')

add_h2('6.2 Proposed Participant Groups and Methods')
add_body('Sample sizes are indicative planning assumptions only, not requirements. [A-11]')
tbl_caption('Table 7. Proposed validation activities by participant group')
add_table(['Group','Proposed method','Indicative sample','Main topics','Items validated'],[
    ['Citizens','Short questionnaire (paper or online)','About 20–30','Difficulties with current services, device and internet access, preferred features','V-1, V-2, A-6'],
    ['Business owners','Short interview or questionnaire','About 5–8','Business-related service experience, documents, payment, tracking','V-1, V-2'],
    ['Government officers','Semi-structured interview','About 3–5 across offices, if access is allowed','Review steps, document checking, workload, record keeping','V-1, V-2, V-4'],
    ['Department heads','Semi-structured interview','One per proposed office, if access is allowed','Approvals, reporting needs, responsibilities of the office','V-2, V-4, V-7'],
    ['IT support staff','Short interview','About 1–2','Deployment, support, security, backup, technical capacity','V-2, A-1, A-10'],
], col_widths=[1.1,1.4,1.0,2.1,1.4])

add_h2('6.3 Sample Questions')
add_body('Citizens and business owners', bold=True, sa=2, ls=1.0)
for q in ['Which government services have you needed recently, and how did you request them?','What was the most difficult or time-consuming part of the process?','How do you currently find out which documents or steps are required?','Would you use an online service from home? What device and internet access do you normally have?','Which features would be most useful: online submission, status tracking, notifications, online payment?']:
    add_bullet(q)
add_body('Government officers and department heads', bold=True, sb=4, sa=2, ls=1.0)
for q in ['How do you currently receive, check, and record applications?','What are the most common reasons for requesting corrections?','What information would you need on a dashboard to do your work?','What reports do you need about workload or completed applications?','What concerns do you have about working with an online system?']:
    add_bullet(q)
add_body('IT support staff', bold=True, sb=4, sa=2, ls=1.0)
for q in ['What technical environment and skills are available to operate a web application?','What are the main security and data protection concerns?','How are data backups and system support usually handled?']:
    add_bullet(q)

add_h2('6.4 Ethical and Practical Considerations')
for i in ['Participation is voluntary, and participants are informed of the purpose of the study.','Responses are anonymous, and no identification numbers or confidential records are collected.','Permission from the instructor and the relevant offices is needed before contacting staff. [V-9]','Where access is not granted, the team will use the instructor\'s guidance, public information, and observation of the existing platform instead, and will state this limitation in the report.']:
    add_bullet(i)

add_h2('6.5 Proposed Procedure and Status')
for i in ['Prepare the questionnaire and interview guide and review them with the instructor.','Obtain permission and arrange participants. [V-9]','Pilot the instruments with a small number of people.','Carry out the activities and record responses without personal identifiers.','Analyse the responses and update the needs and the status of V-1 and V-2.']:
    add_bullet(i)
tbl_caption('Table 8. Validation status register (current status)')
add_table(['Item','Description','Activity','Status'],[
    ['V-1','Actual problems of current service delivery in Adama','Questionnaires and interviews (proposed)','Not started'],
    ['V-2','Real needs and priorities of each stakeholder group','Questionnaires and interviews (proposed)','Not started'],
], col_widths=[0.5,2.5,2.5,1.5])

add_h1('7. Stakeholder Needs')
add_body('Needs are stated at the stakeholder level, in plain language, and are not yet formal requirements. They will be converted into measurable requirements in Phase 2 [2]. All needs are subject to validation. [V-2]')

add_h2('7.1 Citizens, Business Owners, and Job Seekers')
tbl_caption('Table 9. Needs of citizens, business owners, and job seekers')
add_table(['ID','Need'],[
    ['N-C1','Create an account and log in securely.'],
    ['N-C2','Find services and see clearly what is required (documents, fees, steps).'],
    ['N-C3','Submit applications and upload documents online.'],
    ['N-C4','Pay applicable fees through a simple process (simulated in the prototype).'],
    ['N-C5','Check tax obligations and pay taxes through a simple process (simulated in the prototype).'],
    ['N-C6','Track the status of each application and see its history.'],
    ['N-C7','Receive notifications about changes, corrections, and decisions.'],
    ['N-C8','Correct and resubmit an application when requested.'],
    ['N-C9','Receive and download issued documents, certificates, licenses, or cards.'],
    ['N-C10','Verify the authenticity of a document issued by the platform.'],
    ['N-C11','Use the system easily on a computer or mobile browser.'],
    ['N-C12','Be confident that personal data are protected.'],
], col_widths=[0.7,6.3])

add_h2('7.2 Government Officers and Department Heads')
tbl_caption('Table 10. Needs of officers and department heads')
add_table(['ID','Need'],[
    ['N-O1','See a list of applications assigned to or available for their office.'],
    ['N-O2','View application data and uploaded documents in one place.'],
    ['N-O3','Request corrections with a clear message to the applicant.'],
    ['N-O4','Approve or reject an application with a recorded reason.'],
    ['N-O5','Issue outputs such as certificates, licenses, or cards.'],
    ['N-O6','See the status of payments related to an application.'],
    ['N-O7','Track their own workload; department heads reassign work and see summaries.'],
], col_widths=[0.7,6.3])

add_h2('7.3 System Administrators, IT Support, and Finance or Revenue Office')
tbl_caption('Table 11. Needs of administrators, IT support, and finance or revenue staff')
add_table(['ID','Need'],[
    ['N-A1','Create and manage user accounts, roles, and offices.'],
    ['N-A2','Configure services, fees, and required document lists without changing code.'],
    ['N-A3','View an audit record of important actions.'],
    ['N-A4','See summary statistics about applications, payments, and processing.'],
    ['N-A5','Operate and maintain the system reliably, including backups.'],
    ['N-I1','Receive clear documentation for deployment, support, and recovery (IT support, proposed).'],
    ['N-F1','View payment records and the status of tax payments, simulated in the prototype (Finance or Revenue Office, proposed).'],
], col_widths=[0.7,6.3])

add_h2('7.4 City Administration Management')
tbl_caption('Table 12. Needs of city administration management')
add_table(['ID','Need'],[
    ['N-M1','Consistent and transparent service delivery.'],
    ['N-M2','Overview reports for monitoring service performance.'],
    ['N-M3','A system that can later be extended with new services and real integrations.'],
], col_widths=[0.7,6.3])

add_h2('7.5 Preliminary Prioritization')
add_body('The MoSCoW method is used as a preliminary guide, to be finalized in Phase 2.')
tbl_caption('Table 13. Preliminary needs prioritization')
add_table(['Priority','Needs'],[
    ['Must have','N-C1 to N-C9, N-C12, N-O1 to N-O5, N-A1 to N-A3'],
    ['Should have','N-C10, N-C11, N-O6, N-O7, N-A4, N-A5, N-F1'],
    ['Could have','N-M2 and extended reporting, N-I1'],
    ['Later (future development)','Real banking and agency integration, additional languages, advanced analytics'],
], col_widths=[1.6,5.4])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 8 – ConOps
# ═════════════════════════════════════════════════════════════════════════════
add_h1('8. Concept of Operations (High-Level)')

add_h2('8.1 Purpose of this ConOps')
add_body('A concept of operations describes the proposed system from the point of view of its users and operators [3]. This section is a simple, high-level ConOps. It explains how citizens, government officers, and administrators are expected to use the platform. Detailed use cases and technical design are left for Phase 2 and the design phases. All process steps are proposed and are not official procedures. [V-4]')

add_h2('8.2 Operational Overview')
add_body('The platform is a web application used through a browser. Users sign in with a role-specific account. Citizens submit and follow requests, officers process them, and administrators manage the platform. External systems such as banks, government records, and message services are simulated in the prototype (D3, D6). Figure 2 shows the operational context.')
add_image(FIG2, width=Inches(6.4))
add_caption('Figure 2. Operational Context Diagram (simulated external systems shown dashed)')

add_h2('8.3 Use by Citizens, Business Owners, and Job Seekers')
for i in ['Register for an account and log in.','Browse the service catalog and read the description, required documents, and fee of a service (sample values in the prototype).','Fill in the service form, upload documents, and submit.','Pay the applicable fee through the simulated payment service.','Follow the application status and history, and receive notifications.','Correct and resubmit the application if the officer requests a correction.','Receive the result, such as an issued document or confirmation, and view or download it.','Check tax obligations and make a simulated tax payment through the shared payment feature.']:
    add_bullet(i)

add_h2('8.4 Use by Government Officers and Department Heads')
for i in ['Log in to the officer dashboard of the relevant office.','See the list of applications assigned to or available for that office.','Open an application and review its data, documents, and payment status.','Request a correction, approve, or reject the application, recording a reason.','Issue the output for approved applications.','Department heads additionally reassign applications and view summaries of the workload of their office.']:
    add_bullet(i)

add_h2('8.5 Use by System Administrators')
for i in ['Log in to the administrative dashboard.','Create and manage user accounts, roles, and offices.','Configure services, fees, and required document lists (sample values).','Review the audit record and summary statistics.','Support routine operation, including backup and recovery (details in later phases).']:
    add_bullet(i)

add_h2('8.6 Shared Features')
for i in ['Application management: one common process for all services: submission, review, correction, decision, and tracking.','Document management: upload, storage, viewing, and replacement of documents.','Notifications: in-app messages when an application changes status. Email is optional or simulated.','Payments: a simulated payment service that records transactions and receipts for service fees.','Tax inquiry and simulated tax payment: a shared feature (D2) that shows sample tax records to a user and allows a simulated payment. The prototype uses no real tax data and does not implement tax assessment. [A-8]']:
    add_bullet(i)

add_h2('8.7 Proposed First Prototype Services')
add_body('The first prototype will implement one complete service from each module. The selection is proposed and is subject to instructor approval. [A-3] The service descriptions are high-level and use sample values only.')
tbl_caption('Table 14. Proposed first prototype services')
add_table(['Module','First service','High-level intended operation','Reason for selection'],[
    ['1. Business Registration and Licensing','New Business Registration','An applicant submits business details and sample documents; an officer reviews and approves or rejects; an approved application creates a sample business record.','Clear start-to-end flow, basis for later licensing services'],
    ['2. Land and Property Services','Land Information Request','A user requests information about a sample land record; an officer prepares a response.','Simpler than ownership transfer; no change to records'],
    ['3. Employment and Job Seeker Services','Job Seeker Registration','A citizen registers a job seeker profile; an officer reviews and approves it.','Basis for card issuance and renewal'],
    ['4. Document and Certificate Services','Certificate Request','A user requests a certificate type; an officer reviews and issues a sample certificate with a reference code.','Shows document output and verification'],
], col_widths=[1.5,1.4,2.5,1.6])

add_h2('8.8 Operational Environment and Limits')
for i in ['Users access the platform through a standard web browser on a computer or phone. [A-6]','The prototype is demonstrated in a controlled environment with sample data only. [A-4]','Support, maintenance, failure reporting (FRACAS), and evolution are described in later phases of the life cycle.']:
    add_bullet(i)

# ═════════════════════════════════════════════════════════════════════════════
#  SECTIONS 9–12
# ═════════════════════════════════════════════════════════════════════════════
add_h1('9. System Scope and Boundaries')
add_h2('9.1 System of Interest')
add_body('The system of interest is the Adama E-Government Service Platform (prototype), a centralized web application built as a modular monolith. It consists of shared services and four service modules.')

add_h2('9.2 In Scope')
add_body('Shared services', bold=True, sa=2, ls=1.0)
for i in ['User registration, authentication, and role-based access.','Application management (a generic submission, review, correction, decision, and tracking workflow).','Document management, including generation of issued documents with a verification reference.','Notifications (in-app; email simulated or optional).','Simulated payment processing for service fees.','Basic tax inquiry and simulated tax payment as a shared feature (D2).','Audit log and administrative functions.']:
    add_bullet(i)
add_body('Service modules', bold=True, sb=4, sa=2, ls=1.0)
tbl_caption('Table 15. Modules, full service list, and first prototype services')
add_table(['Module','Services of the proposed system','First prototype service'],[
    ['1. Business Registration and Licensing','New business registration, business license application, renewal, amendment','New Business Registration'],
    ['2. Land and Property Services','Land registration, ownership transfer, land information requests, property document requests','Land Information Request'],
    ['3. Employment and Job Seeker Services','Job seeker registration, card issuance, card renewal, employment information management','Job Seeker Registration'],
    ['4. Document and Certificate Services','Certificate requests, document verification, replacement of lost documents, application tracking','Certificate Request'],
], col_widths=[1.7,3.2,2.1])
add_body('User groups: citizens and business owners; government officers, including department heads; and system administrators.')

add_h2('9.3 Out of Scope (for the prototype)')
for i in ['Real payment gateway or banking integration.','Real connection to government databases (identity, land, tax, business registers).','Legally binding digital signatures or sealing.','Native mobile applications and offline operation.','Real SMS delivery.','A separate, full tax administration module (assessment, objections, penalties).','Official legal review or certification of the system.','Services other than the first four, which remain part of the planned system and future work.']:
    add_bullet(i)

add_h2('9.4 System Boundary and External Interfaces')
tbl_caption('Table 16. External entities and their treatment')
add_table(['External entity','Relationship','Treatment in this project'],[
    ['Citizens, business owners, job seekers','Use the platform','Test users of the prototype'],
    ['Government officers','Use the platform','Test users of the prototype'],
    ['System administrators','Use the platform','Test users of the prototype'],
    ['Banks and payment providers','Would process real payments','Simulated payment service'],
    ['Identity, land, business, and tax authorities','Would provide or receive records','Simulated or manually entered sample data'],
    ['Email or SMS provider','Would send messages','Simulated message log; email optional'],
], col_widths=[2.2,2.0,2.8])

add_h2('9.5 Data Used in the Prototype')
add_body('All data used for testing and demonstration will be sample or dummy data. No real personal, business, land, or tax records will be used. [A-4]')

add_h1('10. Assumptions and Items to Verify')
add_h2('10.1 Assumptions')
add_body('The following assumptions are made because official information was not available to this report. Each must be confirmed or corrected.')
tbl_caption('Table 17. Assumptions')
add_table(['ID','Assumption','How to confirm'],[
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
], col_widths=[0.5,3.7,2.8])

add_h2('10.2 Items Requiring Verification')
tbl_caption('Table 18. Items requiring verification')
add_table(['ID','Item to verify','Status'],[
    ['V-1','Actual problems of current service delivery in Adama.','Not started (Section 6)'],
    ['V-2','Real needs and priorities of each stakeholder group.','Not started (Section 6)'],
    ['V-3','Data protection, e-service, and digital signature rules that apply in Ethiopia.','Not started'],
    ['V-4','Official procedures, required documents, and fees of each selected service.','Not started'],
    ['V-5','Whether the existing Adama E-Service Platform may be reviewed or demonstrated for reference.','Not started'],
    ['V-6','Project dates and deliverable schedule.','Not started'],
    ['V-7','Official names and responsibilities of the proposed offices.','Not started'],
    ['V-8','Report template, numbering, and citation style required by the instructor or university.','Not started'],
    ['V-9','Permission and ethical conditions for interviews and questionnaires.','Not started'],
], col_widths=[0.5,4.5,2.0])

add_h1('11. Constraints and Risks')
add_h2('11.1 Project Constraints')
tbl_caption('Table 19. Project constraints')
add_table(['Type','Constraint'],[
    ['Time','The project must be completed within the academic period and deliverables schedule. [V-6]'],
    ['Resources','The project is carried out by students, with limited team size and budget.'],
    ['Methodology','The Systems Engineering life cycle defined by the university guidelines must be followed.'],
    ['Technology','Open-source or freely available tools are preferred, given the budget.'],
    ['Scope','A working prototype only, with at least one complete service per module.'],
    ['Integration','External government and banking integrations cannot be real.'],
    ['Data','No real personal or official data may be used. [A-4]'],
    ['Information access','Official procedures, statistics, and office contacts may not be available to students.'],
], col_widths=[1.4,5.6])

add_h2('11.2 System Constraints (High-Level)')
tbl_caption('Table 20. System constraints')
add_table(['Type','Constraint'],[
    ['Architecture','A modular monolith, as decided (D4).'],
    ['Platform','A web application accessible through standard browsers.'],
    ['Security','Secure authentication and role-based access must be included.'],
    ['Payments','Simulated only (D3).'],
    ['Usability','The system must be easy to use for non-technical users.'],
    ['Maintainability','Services should be added through configuration and modules, not redesign.'],
], col_widths=[1.4,5.6])

add_h2('11.3 Preliminary Risks')
tbl_caption('Table 21. Preliminary risks')
add_table(['Risk','Possible effect','Preliminary response'],[
    ['Scope grows too large','Prototype not completed','Fix the scope to one complete service per module first'],
    ['Official procedure information unavailable','Service logic is inaccurate','Use clearly labelled sample values'],
    ['Stakeholders unavailable for interviews','Needs not validated','Use instructor guidance, public information, and observation; state the limitation'],
    ['Permission for validation not granted','Validation plan cannot be carried out','Use an alternative method and record the limitation'],
    ['Team skill gaps','Delays','Choose a familiar technology stack'],
    ['Security weaknesses','Data exposure','Apply basic secure design and testing'],
    ['Unrealistic expectations of the prototype','Misunderstanding of results','State limitations clearly in the report'],
], col_widths=[2.1,1.9,3.0])

add_h1('12. Phase 1 Summary and Link to Phase 2')
add_body('This phase has defined the background, problem, purpose, and objectives of the project; identified its stakeholders including proposed offices; proposed a plan to validate stakeholder information; described stakeholder needs; outlined a high-level concept of operations; and set out the scope, boundaries, assumptions, and constraints. The approved decisions D1 to D12 have been applied throughout. No validation activity has been carried out yet.')
add_body('The outputs of Phase 1 that feed Phase 2 (Requirements Engineering) are:')
for i in ['The stakeholder list, including proposed offices, and the stakeholder analysis (Section 5).','The proposed validation plan and the validation status register (Section 6).','The stakeholder needs with preliminary priorities (Section 7).','The high-level ConOps and the proposed first prototype services (Section 8).','The scope, boundary, and external interfaces (Section 9).','The assumptions, items to verify, constraints, and risks (Sections 10 and 11).']:
    add_bullet(i)
add_body('Phase 2 follows immediately in this combined report.')
page_break()

# ═════════════════════════════════════════════════════════════════════════════
#  PHASE 2 BANNER
# ═════════════════════════════════════════════════════════════════════════════
p = add_body('PHASE 2: REQUIREMENTS ENGINEERING', bold=True,
             align=WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=10, ls=1.0, size=14)

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 13
# ═════════════════════════════════════════════════════════════════════════════
add_h1('13. Introduction to Requirements Engineering')
add_body('Requirements Engineering (RE) is the process of defining, documenting, and maintaining requirements. It transforms the stakeholder needs identified in Phase 1 into a precise, verifiable specification that guides design and implementation [2]. This phase applies RE to the Adama E-Government Service Platform, deriving system requirements from the Phase 1 outputs: stakeholder needs N-C1 to N-C12, N-O1 to N-O7, N-A1 to N-A5, N-I1, N-F1, N-M1 to N-M3, the ConOps, the scope definition, and the approved decisions D1 to D12.')
add_body('The RE approach follows ISO/IEC/IEEE 29148:2018 [2] adapted for the academic context. Requirements are classified as functional, non-functional, interface, or data requirements and assigned unique identifiers. Each requirement is stated with a description, priority, and verification method. Where official Adama government procedures, fees, or office names are unknown, requirements reference the relevant assumption or verification item from Phase 1 rather than inventing specifics.')
add_body('Requirement sources used in this phase:')
for i in ['Phase 1 stakeholder needs (N-C1 to N-M3).','Phase 1 approved decisions (D1 to D12).','Phase 1 ConOps, scope, and boundary (Sections 8 and 9).','Phase 1 assumptions (A-1 to A-14) and verification items (V-1 to V-9).','General knowledge of secure web application design and public service platforms.','ISO/IEC/IEEE 15288 [1] and ISO/IEC/IEEE 29148 [2].']:
    add_bullet(i)
add_body('All requirements in this phase are preliminary. They are subject to revision after stakeholder validation activities V-1 and V-2 have been carried out and after instructor review.')

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 14
# ═════════════════════════════════════════════════════════════════════════════
add_h1('14. Stakeholder Requirements')
add_body('This section restates each stakeholder group\'s expectations in operational terms, expanding the Phase 1 needs into more specific statements that drive the system requirements in Section 15.')

add_h2('14.1 Citizens and Business Owners')
add_body('Citizens and business owners expect a single web portal where they can register once and use one account to access all available government services. They expect to find each service clearly described, with a plain-language list of required documents, sample fees marked as sample values, and step-by-step instructions. They need to complete application forms online, attach digital copies of supporting documents, and submit without visiting an office. After submission they expect a unique reference number, a simulated payment mechanism for applicable fees, real-time status updates, and automatic in-app notifications at every significant change. When an officer requests a correction they expect a clear explanation and the ability to resubmit. Upon approval they expect to view, download, and share the issued document or certificate. They also expect a tax obligations page that shows sample obligations and allows simulated payment. All interactions must feel straightforward on a mobile browser. Personal data must be handled securely.')

add_h2('14.2 Job Seekers')
add_body('Job seekers share the general citizen expectations and additionally require a dedicated profile for employment-related information. They expect to register a job seeker profile, have it reviewed and approved by the relevant office, receive a job seeker card reference, and later renew or update it. They expect their profile data to be accurate, private, and updatable.')

add_h2('14.3 Government Officers')
add_body('Government officers expect a dashboard scoped to their assigned office that shows only the applications relevant to their role. They need to open an application and see all submitted data, uploaded documents, and payment status in one view. They need clear action buttons to request a correction with a written reason, approve, or reject with a recorded reason. They expect the system to generate the appropriate output document automatically upon approval. They need to filter and sort applications by date, status, and type. The system must enforce that only authorized officers can act on applications assigned to their module.')

add_h2('14.4 Department Heads')
add_body('Department heads share the officer expectations and additionally need visibility across all applications in their department. They need to reassign applications between officers, view workload summaries, and generate simple progress reports. They must be able to override or escalate decisions within their authority.')

add_h2('14.5 System Administrators')
add_body('System administrators expect full control over user accounts, roles, and office assignments without needing to edit code or the database directly. They must be able to add new services, configure the required document list and sample fee for each service, enable or disable services, and assign services to offices. They need a searchable audit log of all significant system events. They need summary statistics on application volumes, processing times, and payment totals. They must be able to perform or trigger data backups and restore from them.')

add_h2('14.6 IT Support')
add_body('IT support staff expect clear technical documentation covering deployment, environment configuration, database setup, backup and restore procedures, and common failure scenarios. They expect the application to log errors in a structured way. This group is proposed and subject to verification. [A-1] [N-I1]')

add_h2('14.7 Finance or Revenue Office')
add_body('The Finance or Revenue Office (proposed, [A-12]) expects to view records of simulated service fee payments and simulated tax payments, clearly labelled as sample data. They need to distinguish paid, pending, and failed simulated transactions. Real financial integration is out of scope (D3). [N-F1]')

add_h2('14.8 City Administration Management')
add_body('City administration management expects consistent, transparent, and auditable service delivery. They need periodic summary reports on volumes and status of requests across all modules. They expect the platform to be extensible so that new services and eventual real integrations can be added without rebuilding the system. [N-M1 to N-M3]')

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 15 – SYSTEM REQUIREMENTS
# ═════════════════════════════════════════════════════════════════════════════
add_h1('15. System Requirements')
add_body('Requirements below use the following identifiers: SYS-FR for functional, SYS-NFR for non-functional, SYS-INT for interface, SYS-DATA for data. Priority uses MoSCoW notation (M = Must Have, S = Should Have, C = Could Have, W = Won\'t Have in first prototype). Verification method abbreviations: T = Test, D = Demonstration, I = Inspection, A = Analysis.')

add_h2('15.1 Functional Requirements')
add_h3('15.1.1 Authentication and Account Management')
tbl_caption('Table 22. Functional requirements – Authentication and accounts')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-001','The system shall allow any visitor to register a citizen account by providing full name, email address, password, and phone number. The email address shall be unique across all accounts.','M','T'],
    ['SYS-FR-002','The system shall hash passwords using bcrypt before storing them. Plain-text passwords shall never be stored or logged.','M','I, T'],
    ['SYS-FR-003','The system shall authenticate registered users by verifying the submitted password against the stored hash and issuing a secure session cookie upon success.','M','T'],
    ['SYS-FR-004','The system shall enforce role-based access control. The defined roles are: Citizen, Government Officer, Department Head, and System Administrator. A user may hold exactly one role.','M','T'],
    ['SYS-FR-005','The system shall allow authenticated users to log out, which invalidates the server-side session immediately.','M','T'],
    ['SYS-FR-006','The system shall allow an authenticated user to view and update their own profile information excluding their role and ID.','M','D'],
    ['SYS-FR-007','The system shall allow a user to request a password reset via their registered email address. The reset link shall expire after 60 minutes. [A-9]','S','T'],
    ['SYS-FR-008','The system shall lock an account after five consecutive failed login attempts and require an administrator to unlock it, or allow automatic unlock after 15 minutes. [A-9]','S','T'],
    ['SYS-FR-009','A System Administrator shall be able to create officer and administrator accounts, assign roles, assign offices, enable accounts, and disable accounts.','M','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.2 Service Catalogue')
tbl_caption('Table 23. Functional requirements – Service catalogue')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-010','The system shall display a service catalogue listing all available services grouped by module. Each entry shall show the service name, the responsible module, and a brief description.','M','D'],
    ['SYS-FR-011','The system shall display a service detail page for each service containing: description, list of required documents, step-by-step process summary, and sample fee. Sample fees shall be labelled as sample values and not presented as official government fees.','M','D'],
    ['SYS-FR-012','A System Administrator shall be able to add, edit, enable, and disable services through the administrative interface without modifying source code.','M','D'],
    ['SYS-FR-013','A System Administrator shall be able to configure the required document list and sample fee for each service.','M','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.3 Application Management')
tbl_caption('Table 24. Functional requirements – Application management')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-014','An authenticated Citizen shall be able to initiate an application for any enabled service from the service catalogue.','M','D'],
    ['SYS-FR-015','The system shall allow a Citizen to save an application as a Draft before submitting it. Draft applications shall not enter the officer queue.','M','D'],
    ['SYS-FR-016','Upon submission, the system shall assign a unique, human-readable reference number to the application in the format APP-YYYY-NNNNNN where YYYY is the four-digit year and NNNNNN is a zero-padded sequential number.','M','T'],
    ['SYS-FR-017','The system shall record a full status history for every application. Each history entry shall store the previous status, the new status, the user who caused the transition, a timestamp, and an optional note.','M','T, I'],
    ['SYS-FR-018','The application statuses and their valid transitions shall be: Draft → Submitted; Submitted → Under Review; Under Review → Correction Requested | Approved | Rejected; Correction Requested → Resubmitted; Resubmitted → Under Review; Approved → Completed. No other transitions shall be permitted.','M','T'],
    ['SYS-FR-019','A Citizen shall be able to view the current status and full status history of all their own applications.','M','D'],
    ['SYS-FR-020','When an officer sets the status to Correction Requested, the system shall require the officer to enter a written correction reason. This reason shall be visible to the Citizen on the application detail page.','M','D, T'],
    ['SYS-FR-021','A Citizen shall be able to edit and resubmit an application that is in Correction Requested status. The status shall change to Resubmitted on submission.','M','D'],
    ['SYS-FR-022','A Government Officer assigned to the relevant module shall be able to view applications with status Submitted, Under Review, or Resubmitted that belong to their office.','M','D'],
    ['SYS-FR-023','A Government Officer shall be able to move an application from Submitted or Resubmitted to Under Review to signal active review.','M','D'],
    ['SYS-FR-024','A Government Officer shall be able to Approve or Reject an application in Under Review status. A rejection shall require a written reason.','M','D'],
    ['SYS-FR-025','A Department Head shall be able to perform all officer actions and additionally reassign an application to a different officer in the same office.','S','D'],
    ['SYS-FR-026','The system shall not allow a Citizen to approve, reject, or change the status of an application beyond Draft, Submitted, and Resubmitted.','M','T'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.4 Business Registration and Licensing Module')
tbl_caption('Table 25. Functional requirements – Business module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-027','The system shall provide a New Business Registration application form collecting: business name, business type, owner full name, owner national ID (sample value), business address, and contact details.','M','D'],
    ['SYS-FR-028','On approval of a New Business Registration, the system shall create a sample business record containing the application data, an assigned sample registration number, and the approval date.','M','D, T'],
    ['SYS-FR-029','The system shall provide a Business License Application form linked to an existing approved business registration record.','S','D'],
    ['SYS-FR-030','The system shall provide a Business License Renewal form linked to an existing license record showing the current expiry date.','S','D'],
    ['SYS-FR-031','The system shall provide a Business License Amendment form for updating specific fields of an existing license record.','C','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.5 Land and Property Services Module')
tbl_caption('Table 26. Functional requirements – Land module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-032','The system shall provide a Land Information Request form collecting: requested parcel identifier (sample value), purpose of request, and requester contact details.','M','D'],
    ['SYS-FR-033','On approval of a Land Information Request, the system shall generate a sample land information response document containing the parcel data seeded in the prototype database, the reference number, and the issuing officer.','M','D'],
    ['SYS-FR-034','The system shall provide a Land Registration application form for recording a new sample land parcel.','S','D'],
    ['SYS-FR-035','The system shall provide a Land Ownership Transfer application form linked to an existing sample parcel record.','S','D'],
    ['SYS-FR-036','The system shall provide a Property Document Request form linked to an existing sample parcel record.','C','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.6 Employment and Job Seeker Services Module')
tbl_caption('Table 27. Functional requirements – Employment module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-037','The system shall provide a Job Seeker Registration form collecting: full name, date of birth, gender, education level, skills, work experience summary, and contact details.','M','D'],
    ['SYS-FR-038','On approval of a Job Seeker Registration, the system shall create a job seeker profile record and generate a sample job seeker card reference number.','M','D, T'],
    ['SYS-FR-039','The system shall provide a Job Seeker Card Issuance form linked to an approved job seeker profile.','S','D'],
    ['SYS-FR-040','The system shall provide a Job Seeker Card Renewal form for a card nearing or past its sample expiry date.','S','D'],
    ['SYS-FR-041','The system shall allow an officer to record updates to employment information in a job seeker profile.','C','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.7 Document and Certificate Services Module')
tbl_caption('Table 28. Functional requirements – Document and Certificate module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-042','The system shall provide a Certificate Request form allowing a citizen to select a certificate type from a configurable list, state the purpose, and upload any required supporting documents.','M','D'],
    ['SYS-FR-043','On approval of a Certificate Request, the system shall generate a sample PDF certificate containing: certificate type, holder name, reference number, issue date, issuing officer, and a QR code that encodes a verification URL.','M','D, T'],
    ['SYS-FR-044','The system shall provide a document verification page accessible without login where any person can enter a reference number or scan a QR code and see confirmation of whether the document exists in the system and its basic details.','S','D'],
    ['SYS-FR-045','The system shall provide a Lost Document Replacement application form referencing the original document reference number and providing a reason for replacement.','S','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.8 Document Upload and Management')
tbl_caption('Table 29. Functional requirements – Document upload')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-046','The system shall allow a Citizen to upload documents as attachments to an application. Accepted file types shall be PDF, JPEG, JPG, and PNG. Maximum file size per file shall be 5 MB. [A-9]','M','T'],
    ['SYS-FR-047','The system shall validate uploaded files for type and size on the server side and reject files that do not conform, returning an informative error message.','M','T'],
    ['SYS-FR-048','The system shall associate each uploaded file with a specific application and display the list of attached files to both the submitting Citizen and the reviewing Officer.','M','D'],
    ['SYS-FR-049','An Officer shall be able to view uploaded documents inline or download them during application review.','M','D'],
    ['SYS-FR-050','A Citizen shall be able to replace an uploaded document on a Draft or Correction Requested application before resubmission.','M','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.9 Simulated Payment and Tax')
tbl_caption('Table 30. Functional requirements – Payment and tax')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-051','For services that require a fee, the system shall display a payment step after application submission. The step shall show the service name, the sample fee amount (labelled as a sample value), and a simulated payment form.','M','D'],
    ['SYS-FR-052','On simulated payment submission, the system shall record a payment transaction with: transaction ID, application reference, amount, currency (ETB sample), timestamp, and status (Completed). No real payment gateway shall be called (D3).','M','T, I'],
    ['SYS-FR-053','The system shall generate a sample payment receipt viewable and downloadable by the Citizen after a successful simulated payment.','M','D'],
    ['SYS-FR-054','An Officer reviewing an application shall be able to see the payment status and transaction ID associated with that application.','M','D'],
    ['SYS-FR-055','The system shall provide a Tax Obligations page for authenticated Citizens showing sample tax records seeded in the database. The page shall clearly state that the data is sample data and not connected to any official tax authority. [A-8]','M','D, I'],
    ['SYS-FR-056','A Citizen shall be able to make a simulated tax payment against a sample tax obligation record. The system shall record the simulated payment and update the obligation status to Paid (simulated).','M','D'],
    ['SYS-FR-057','The Finance or Revenue Office role (proposed) shall have a view of all simulated payment and tax payment records, filterable by date and type.','S','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.10 Notifications')
tbl_caption('Table 31. Functional requirements – Notifications')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-058','The system shall create an in-app notification for the application owner at each of the following status transitions: Submitted, Under Review, Correction Requested, Approved, Rejected, Completed.','M','T'],
    ['SYS-FR-059','The system shall display unread notification count on the citizen and officer dashboard. Users shall be able to mark notifications as read.','M','D'],
    ['SYS-FR-060','The system shall create a notification for the citizen when a simulated payment is recorded.','M','T'],
    ['SYS-FR-061','Email notification shall be treated as a simulated or optional feature. If email is enabled, the system shall send a plain-text email to the account email address at each status transition listed in SYS-FR-058. [A-9]','S','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.11 Officer Dashboard')
tbl_caption('Table 32. Functional requirements – Officer dashboard')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-062','The officer dashboard shall display a list of applications assigned to the officer\'s office in statuses Submitted, Under Review, and Resubmitted, ordered by submission date ascending (oldest first).','M','D'],
    ['SYS-FR-063','The officer dashboard shall allow filtering applications by status and by service type.','M','D'],
    ['SYS-FR-064','An officer shall be able to open a single application and see: applicant name, service name, reference number, submission date, current status, status history, all uploaded documents, form data, and payment status.','M','D'],
    ['SYS-FR-065','The officer dashboard shall display a count of applications in each status for the officer\'s office.','S','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.12 Administrator Dashboard')
tbl_caption('Table 33. Functional requirements – Administrator dashboard')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-066','The administrator dashboard shall allow creation, editing, enabling, and disabling of user accounts and assignment of roles and offices.','M','D'],
    ['SYS-FR-067','The administrator dashboard shall allow creation and editing of offices and assignment of officers to offices.','M','D'],
    ['SYS-FR-068','The administrator dashboard shall allow adding, editing, enabling, and disabling of services, and configuration of their required document lists and sample fees.','M','D'],
    ['SYS-FR-069','The system shall maintain an audit log recording: actor user ID, action type, target entity type and ID, timestamp, and IP address. The administrator shall be able to view and search the audit log.','M','D, I'],
    ['SYS-FR-070','The administrator dashboard shall show summary statistics: total applications by status, by module, and by date range; total simulated payments; and total registered users.','S','D'],
    ['SYS-FR-071','The administrator shall be able to export the audit log and application summary as a CSV file.','C','D'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.13 Document Generation and Verification')
tbl_caption('Table 34. Functional requirements – Document generation')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-072','On approval of an application that produces an issued document, the system shall generate a PDF document using pdfkit. The PDF shall contain the relevant data, the platform name and reference number, the approval date, and a QR code linking to the verification page.','M','D, T'],
    ['SYS-FR-073','The Citizen shall be able to download the generated PDF from the application detail page once the application reaches Completed status.','M','D'],
    ['SYS-FR-074','The verification page shall return a Not Found response for any reference number that does not exist in the system.','M','T'],
], col_widths=[1.0,4.3,0.65,0.85])

add_h2('15.2 Non-Functional Requirements')
add_body('The targets below are appropriate for an academic prototype demonstrated in a controlled environment. They are not production-level guarantees. Where a target depends on hardware or infrastructure not yet specified, it is marked [A-9].')
tbl_caption('Table 35. Non-functional requirements')
add_table(['ID','Category','Description','Priority','Verification'],[
    ['SYS-NFR-001','Performance','The system shall return a response to any page request within 3 seconds under a simulated load of up to 10 concurrent users on the development machine. [A-9]','M','T'],
    ['SYS-NFR-002','Performance','File upload of a 5 MB PDF shall complete within 10 seconds on a local network. [A-9]','S','T'],
    ['SYS-NFR-003','Security','All HTTP communication shall use HTTPS in any deployed environment. The prototype on localhost may use HTTP during development.','M','I'],
    ['SYS-NFR-004','Security','Session tokens shall be transmitted only via HttpOnly, SameSite=Strict cookies. JavaScript shall not be able to read the session token.','M','I, T'],
    ['SYS-NFR-005','Security','The system shall implement CSRF protection for all state-changing requests using a synchronised token pattern.','M','I, T'],
    ['SYS-NFR-006','Security','Helmet.js shall be configured to set security-relevant HTTP headers including Content-Security-Policy, X-Frame-Options, and X-Content-Type-Options.','M','I'],
    ['SYS-NFR-007','Security','express-rate-limit shall limit authentication endpoint requests to a maximum of 10 requests per minute per IP address.','M','T'],
    ['SYS-NFR-008','Security','All user-supplied input shall be validated and sanitised on the server side using zod schemas before any database operation.','M','I, T'],
    ['SYS-NFR-009','Usability','A first-time user with basic computer literacy shall be able to complete the New Business Registration application without assistance in a task scenario of no more than 10 minutes. [A-9]','S','D'],
    ['SYS-NFR-010','Usability','All pages shall be navigable using a keyboard without a mouse.','S','D'],
    ['SYS-NFR-011','Usability','All form fields shall have visible labels and descriptive error messages when validation fails.','M','I, D'],
    ['SYS-NFR-012','Reliability','The system shall not lose an application record that has been successfully submitted. Lost records during draft state are acceptable if the browser session expires.','M','T'],
    ['SYS-NFR-013','Availability','The prototype shall be available for demonstration on-demand during the academic evaluation period. No formal uptime SLA is required. [A-9]','M','D'],
    ['SYS-NFR-014','Maintainability','Each backend module shall be contained in its own directory under backend/src/modules/ and shall not import directly from another module\'s directory.','M','I'],
    ['SYS-NFR-015','Maintainability','Adding a new service shall require only configuration data and a new module directory. It shall not require modification of the shared application workflow code.','S','I, A'],
    ['SYS-NFR-016','Scalability','The modular monolith architecture shall be designed so that individual modules could be extracted into separate services in future without redesigning the database schema. This is a design constraint, not a prototype implementation target.','C','A'],
    ['SYS-NFR-017','Compatibility','The frontend shall render correctly on the latest stable versions of Chrome, Firefox, and Edge. Mobile layout shall be tested on a viewport of 375 px width.','M','D'],
    ['SYS-NFR-018','Data integrity','All database writes involving application status transitions shall be performed in transactions. If any part of the transaction fails, the entire operation shall be rolled back.','M','T, I'],
    ['SYS-NFR-019','Privacy','The system shall not display one citizen\'s personal data or application data to any other citizen. Officers shall see applicant data only for applications assigned to their office.','M','T'],
    ['SYS-NFR-020','Privacy','Uploaded document files shall be stored in a server-side directory not accessible via a guessable public URL. Access shall require an authenticated request.','M','I, T'],
    ['SYS-NFR-021','Backup','The administrator shall be able to trigger a database dump to a local file. The procedure shall be documented. No automated scheduled backup is required for the prototype. [A-9]','C','D'],
    ['SYS-NFR-022','Accessibility','All images and icons that convey meaning shall have descriptive alt text. Color shall not be the only means of conveying status information.','S','I'],
], col_widths=[0.95,1.1,3.3,0.6,0.85])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 16 – INTERFACE REQUIREMENTS
# ═════════════════════════════════════════════════════════════════════════════
add_h1('16. Interface Requirements')
tbl_caption('Table 36. Interface requirements')
add_table(['ID','Interface','Description','Priority','Verification'],[
    ['SYS-INT-001','Citizen web interface','The citizen-facing frontend shall be a React single-page application served over HTTP/HTTPS. It shall provide service catalogue browsing, application forms, file upload, payment steps, status tracking, notifications, and profile management. All routes requiring authentication shall redirect unauthenticated users to the login page.','M','D'],
    ['SYS-INT-002','Officer web interface','The officer dashboard shall be a separate React view accessible only to users with the Officer or Department Head role. It shall show the application queue, application detail, document viewer, and action controls (review, approve, reject, request correction).','M','D'],
    ['SYS-INT-003','Administrator web interface','The administrator dashboard shall be a separate React view accessible only to users with the Administrator role. It shall provide user management, office management, service configuration, audit log search, and summary statistics.','M','D'],
    ['SYS-INT-004','Backend REST API','The frontend shall communicate with the backend exclusively through a RESTful HTTP API. All API endpoints shall return JSON. Authentication state shall be carried via the session cookie. API responses shall use standard HTTP status codes.','M','I, T'],
    ['SYS-INT-005','Database interface','The backend shall interact with the PostgreSQL database exclusively through Prisma ORM. Direct SQL queries shall not be used in business logic. Schema changes shall be managed through Prisma migrations.','M','I'],
    ['SYS-INT-006','File storage interface','Uploaded files shall be stored on the server filesystem using multer. The file storage path shall be configurable via an environment variable. The API shall return a relative path reference stored in the database.','M','I'],
    ['SYS-INT-007','Simulated payment interface','Payment processing shall be handled internally by a payment service module. No external payment gateway API shall be called. The module shall accept payment data, generate a transaction record, and return a transaction ID and status.','M','I, D'],
    ['SYS-INT-008','Simulated notification interface','In-app notifications shall be stored in the database and retrieved by the frontend on page load or on a polling interval. Email notifications, if implemented, shall use a configurable SMTP server or be logged to the console in development mode.','S','D, I'],
    ['SYS-INT-009','Document generation interface','PDF documents shall be generated server-side using pdfkit. QR codes embedded in PDFs shall be generated using the qrcode library. Generated PDFs shall be stored in the file system and a download endpoint shall serve them.','M','D, T'],
    ['SYS-INT-010','Future government agency interfaces','Integration with real government databases (identity, land register, tax authority) is out of scope for the prototype. The system shall use seeded sample data in its place. Interface points shall be clearly marked in the code as future integration stubs. [D6]','W','I'],
], col_widths=[0.95,1.3,3.1,0.6,0.85])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 17 – DATA REQUIREMENTS
# ═════════════════════════════════════════════════════════════════════════════
add_h1('17. Data Requirements')
add_body('This section identifies the main data entities, their purpose, and their data protection and integrity requirements. It is a logical description. The detailed database schema belongs in the design phase.')
tbl_caption('Table 37. Data requirements')
add_table(['ID','Entity','Key information required','Relationships and rules'],[
    ['SYS-DATA-001','User','ID, full name, email (unique), hashed password, phone, role, assigned office (if officer), account status, timestamps.','One user has one role. Email must be unique. Password stored as bcrypt hash only.'],
    ['SYS-DATA-002','Role','Role name (Citizen, Officer, Department Head, Administrator), permissions list.','One role assigned to many users. Permissions enforced at API layer.'],
    ['SYS-DATA-003','Office','ID, office name, module association, description.','One office linked to one module. Many officers may belong to one office.'],
    ['SYS-DATA-004','Service','ID, name, module, description, required document list (JSON), sample fee, currency, status (enabled/disabled), timestamps.','One service belongs to one module. Many applications reference one service.'],
    ['SYS-DATA-005','Application','ID, reference number (unique), applicant user ID, service ID, form data (JSON), current status, timestamps.','One application belongs to one user and one service. Must have a status history.'],
    ['SYS-DATA-006','Application Status History','ID, application ID, previous status, new status, actor user ID, timestamp, note.','Many history entries belong to one application. Immutable after creation.'],
    ['SYS-DATA-007','Uploaded Document','ID, application ID, original filename, stored filename, file type, file size, upload timestamp, uploader user ID.','Many documents belong to one application. File path not publicly guessable.'],
    ['SYS-DATA-008','Payment Transaction','ID, application ID (nullable for tax), payer user ID, amount, currency, type (service fee or tax), status, transaction reference, timestamp.','One application may have one payment. Status is Completed for all simulated transactions.'],
    ['SYS-DATA-009','Tax Obligation','ID, user ID, obligation type, description, amount due, currency, due date, status (Unpaid/Paid simulated), related payment ID (nullable).','All data is sample data. [A-8]'],
    ['SYS-DATA-010','Notification','ID, recipient user ID, application ID (nullable), message text, read flag, created timestamp.','Many notifications belong to one user.'],
    ['SYS-DATA-011','Audit Log','ID, actor user ID, action type, target entity type, target entity ID, timestamp, IP address.','Audit log is append-only. No updates or deletes of audit log entries are permitted.'],
    ['SYS-DATA-012','Issued Document','ID, application ID, document type, PDF file path, reference number, issue date, issuing officer user ID, QR code value.','One issued document belongs to one approved application.'],
    ['SYS-DATA-013','Business Record','ID, application ID, business name, business type, owner, address, sample registration number, status, created date.','Created on approval of a business registration application.'],
    ['SYS-DATA-014','Job Seeker Profile','ID, application ID, user ID, name, DOB, gender, education, skills, experience, card reference number, status.','Created on approval of a job seeker registration application.'],
    ['SYS-DATA-015','Land Information Record (sample)','ID, parcel ID (sample), location description, area, ownership name (sample), record date.','Seeded sample data. Referenced by Land Information Request applications.'],
], col_widths=[0.95,1.2,2.5,2.2])
add_body('All entities containing personal data (User, Application, Uploaded Document, Job Seeker Profile) must be accessible only to the owner and to authorized officers and administrators. All data in the prototype is sample data. [A-4]')

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 18 – USE CASE ANALYSIS
# ═════════════════════════════════════════════════════════════════════════════
add_h1('18. Use Case Analysis')
add_body('The actors and use cases below are derived from the stakeholder needs and system requirements. Four actors are defined: Citizen (includes business owner and job seeker), Government Officer (includes department head), System Administrator, and Visitor (unauthenticated user).')
add_image(FIG3, width=Inches(6.6))
add_caption('Figure 3. System Use Case Diagram')

def uc_table(uc_id, name, actor, precond, main, alt, post):
    add_body(f'{uc_id}: {name}', bold=True, sb=10, sa=2, ls=1.0, size=12)
    rows = [
        ['Use Case ID', uc_id],['Name', name],['Actor(s)', actor],
        ['Preconditions', precond],['Main Success Scenario', main],
        ['Alternative / Exception Flows', alt],['Postconditions', post],
    ]
    t = doc.add_table(rows=len(rows), cols=2)
    t.style = 'Table Grid'
    for i,(lbl,val) in enumerate(rows):
        c0,c1 = t.rows[i].cells[0], t.rows[i].cells[1]
        shade_cell(c0,'BDD7EE')
        c0.text=''; c1.text=''
        r0=c0.paragraphs[0].add_run(lbl); _run_font(r0,10,bold=True)
        r1=c1.paragraphs[0].add_run(val); _run_font(r1,10)
        c0.width=Inches(1.4); c1.width=Inches(5.6)
        for c in [c0,c1]:
            c.paragraphs[0].paragraph_format.space_before=Pt(2)
            c.paragraphs[0].paragraph_format.space_after=Pt(2)
    doc.add_paragraph().paragraph_format.space_after=Pt(4)

uc_table('UC-04','Submit New Business Registration','Citizen (Business Owner)',
'Citizen is authenticated. New Business Registration service is enabled.',
'1. Citizen selects New Business Registration from the service catalogue.\n2. System displays the service description, required documents, sample fee, and application form.\n3. Citizen fills in business name, type, owner details, address, and contact information.\n4. Citizen uploads required supporting documents.\n5. Citizen reviews and submits the application.\n6. System assigns a unique reference number (APP-YYYY-NNNNNN) and sets status to Submitted.\n7. System displays the payment step with the sample service fee.\n8. Citizen completes the simulated payment.\n9. System records the payment transaction and sends a Submitted notification.\n10. Application enters the Business Registration Office queue.',
'A1 (Missing required fields): System highlights empty required fields and prevents submission.\nA2 (Invalid file type or size): System rejects the upload and displays an error.\nA3 (Citizen saves draft): Application saved with Draft status; no reference number assigned yet.\nA4 (Citizen abandons payment): Application remains in Submitted status; payment remains Pending.',
'Application record exists with status Submitted and a unique reference number. Payment transaction recorded if payment completed.')

uc_table('UC-05','Submit Land Information Request','Citizen',
'Citizen is authenticated. Land Information Request service is enabled.',
'1. Citizen selects Land Information Request from the service catalogue.\n2. System displays description and form.\n3. Citizen enters sample parcel identifier, purpose, and contact details.\n4. Citizen uploads any supporting documents if required.\n5. Citizen submits the application.\n6. System assigns reference number and sets status to Submitted.\n7. If a sample fee applies, the payment step is shown. Citizen completes simulated payment.\n8. System sends Submitted notification. Application enters the Land Administration Office queue.',
'A1 (Parcel identifier not found): System shows a warning that the parcel is not in the sample database; Citizen may still submit for officer review.\nA2 (Missing required field): System prevents submission.',
'Application exists with status Submitted. Payment recorded if applicable.')

uc_table('UC-06','Register as a Job Seeker','Citizen (Job Seeker)',
'Citizen is authenticated. Job Seeker Registration service is enabled.',
'1. Citizen selects Job Seeker Registration from the catalogue.\n2. System displays the form requesting personal details, education, skills, and experience.\n3. Citizen completes the form and uploads required documents.\n4. Citizen submits the application.\n5. System assigns a reference number, sets status to Submitted, and sends notification.\n6. Application enters the Employment and Job Seeker Services Office queue.',
'A1 (Citizen already has an approved job seeker profile): System warns that a profile already exists. Citizen may proceed and officer will handle duplication.\nA2 (Missing required field): System prevents submission.',
'Application exists with status Submitted. Job seeker profile record created on approval.')

uc_table('UC-07','Request a Certificate','Citizen',
'Citizen is authenticated. Certificate Request service is enabled.',
'1. Citizen selects Certificate Request from the catalogue.\n2. System displays available certificate types and the form.\n3. Citizen selects certificate type, enters purpose, and uploads supporting documents.\n4. Citizen submits the application and completes simulated payment if a fee applies.\n5. System assigns reference number, sets status to Submitted, and sends notification.\n6. Application enters the Document and Certificate Issuing Office queue.',
'A1 (Missing required documents): System prevents submission and lists missing items.\nA2 (Payment abandoned): Application remains Submitted; officer can verify payment status.',
'Application exists with status Submitted. Certificate PDF generated on approval.')

uc_table('UC-15','Track an Application','Citizen',
'Citizen is authenticated and has at least one application.',
'1. Citizen navigates to My Applications.\n2. System displays a list of all applications with reference number, service, current status, and last updated date.\n3. Citizen selects an application.\n4. System displays the full status history, form data, uploaded documents, and any correction notes.',
'A1 (Citizen has no applications): System shows an empty state with a prompt to browse services.',
'Citizen has viewed up-to-date status and history of the selected application.')

uc_table('UC-17','Make a Simulated Service Payment','Citizen',
'Citizen has submitted an application requiring a fee. Payment has not yet been recorded.',
'1. System presents the payment step showing service name and sample fee (labelled as sample value).\n2. Citizen reviews the amount and confirms.\n3. System records a payment transaction with Completed status and a generated transaction ID.\n4. System generates and displays a sample payment receipt.\n5. System sends a payment notification to the Citizen.',
'A1 (Citizen declines payment): Application status remains Submitted; Citizen can return to pay later via My Applications.',
'Payment transaction exists with Completed status. Sample receipt is viewable and downloadable.')

uc_table('UC-18','Check and Pay a Sample Tax Obligation','Citizen',
'Citizen is authenticated.',
'1. Citizen navigates to Tax Obligations page.\n2. System displays sample tax obligation records for the citizen (seeded data). Page clearly states these are sample values only.\n3. Citizen selects an Unpaid obligation and clicks Pay.\n4. System shows the simulated payment confirmation screen.\n5. Citizen confirms. System records the simulated tax payment and updates the obligation status to Paid (simulated).\n6. System sends a payment notification.',
'A1 (No obligations): System shows a message that no sample obligations are assigned.\nA2 (Obligation already paid): Pay button is disabled; status shows Paid (simulated).',
'Tax obligation status updated to Paid (simulated). Payment transaction recorded.')

uc_table('UC-08','Review an Application as an Officer','Government Officer',
'Officer is authenticated. At least one application is in Submitted, Resubmitted, or Under Review status for the officer\'s office.',
'1. Officer opens the officer dashboard.\n2. System displays the application queue filtered to the officer\'s office.\n3. Officer selects an application.\n4. System displays all application data, uploaded documents, form data, payment status, and status history.\n5. Officer changes status to Under Review to signal active review.\n6. System records the status change and notifies the applicant.',
'A1 (Application already Under Review by another officer): System shows the current reviewer; officer may still view but should check with department head before acting.',
'Application status is Under Review. Status history updated. Citizen notified.')

uc_table('UC-09','Request Application Correction','Government Officer',
'Officer is authenticated. Application is in Under Review status.',
'1. Officer reviews the application and identifies a problem.\n2. Officer clicks Request Correction.\n3. System requires the officer to enter a written correction reason.\n4. Officer submits the reason.\n5. System sets application status to Correction Requested.\n6. System sends a Correction Requested notification to the Citizen containing the reason.',
'A1 (Officer attempts to request correction without entering a reason): System prevents submission and highlights the required field.',
'Application is in Correction Requested status. Correction reason stored and visible to Citizen. Citizen notified.')

uc_table('UC-10','Approve or Reject an Application','Government Officer',
'Officer is authenticated. Application is in Under Review status.',
'1. Officer reviews the completed application.\n2a (Approve): Officer clicks Approve. System sets status to Approved, records the decision and officer ID, generates the output document, sets final status to Completed, and notifies the Citizen.\n2b (Reject): Officer clicks Reject. System requires a written rejection reason. Officer submits. System sets status to Rejected, records the reason, and notifies the Citizen.',
'A1 (Officer attempts to approve without reviewing payment): System warns if the required payment has not been recorded.\nA2 (Document generation fails): System logs the error; administrator is alerted.',
'(Approve) Application is Completed. Output document generated and available for download.\n(Reject) Application is Rejected. Rejection reason stored. Citizen notified.')

uc_table('UC-12','Manage Services as an Administrator','System Administrator',
'Administrator is authenticated.',
'1. Administrator opens the Service Configuration section of the admin dashboard.\n2. System lists all existing services with their module, status, and sample fee.\n3a (Add): Administrator clicks Add Service, fills in name, module, description, required document list, and sample fee. Saves.\n3b (Edit): Administrator selects a service, modifies fields, and saves.\n3c (Enable/Disable): Administrator toggles the service status.\n4. System saves the changes and updates the service catalogue immediately.',
'A1 (Duplicate service name): System prevents saving and shows an error.\nA2 (Disabling a service with open applications): System warns the administrator. Existing open applications continue to process; no new applications can be started.',
'Service configuration updated. Service catalogue reflects the changes immediately.')

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 19 – WORKFLOW AND STATE MODEL
# ═════════════════════════════════════════════════════════════════════════════
add_h1('19. Application Workflow and State Model')
add_body('Every application on the platform follows a single common lifecycle regardless of service type. Figure 4 shows the state-transition diagram. Figure 5 shows the activity diagram for the main submission-to-completion flow.')

add_image(FIG4, width=Inches(5.8))
add_caption('Figure 4. Application State-Transition Diagram')

add_image(FIG5, width=Inches(6.6))
add_caption('Figure 5. Application Workflow Activity Diagram (swimlane)')

tbl_caption('Table 38. Application status transitions, actors, and rules')
add_table(['From Status','To Status','Actor permitted','Trigger / Condition','Invalid if'],[
    ['(none)','Draft','Citizen','Citizen starts an application','—'],
    ['Draft','Submitted','Citizen','Citizen clicks Submit; all required fields complete','Required fields missing or required documents not uploaded'],
    ['Submitted','Under Review','Officer (assigned office)','Officer opens application and takes it for review','Officer not assigned to the application\'s office'],
    ['Under Review','Correction Requested','Officer','Officer clicks Request Correction and enters reason','Reason field is empty'],
    ['Under Review','Approved','Officer','Officer clicks Approve','Application is in a different status'],
    ['Under Review','Rejected','Officer','Officer clicks Reject and enters reason','Reason field is empty'],
    ['Correction Requested','Resubmitted','Citizen','Citizen edits and resubmits','—'],
    ['Resubmitted','Under Review','Officer','Officer takes for review again','—'],
    ['Approved','Completed','System','System generates output document successfully','Document generation fails (error state, admin alerted)'],
    ['Any','Any','Citizen (Approve/Reject)','—','Citizen may never approve, reject, or move to Under Review'],
], col_widths=[1.1,1.1,1.1,1.75,1.75])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 20 – MoSCoW PRIORITIZATION
# ═════════════════════════════════════════════════════════════════════════════
add_h1('20. Requirements Prioritization')
add_body('The MoSCoW method classifies requirements into four groups. Must Have requirements are the minimum set needed for a working prototype that demonstrates the end-to-end flow across all four modules. Should Have requirements significantly improve the system but can be deferred if time is short. Could Have requirements are desirable enhancements. Won\'t Have requirements are out of scope for the first prototype but recorded for future work.')
tbl_caption('Table 39. MoSCoW prioritization of system requirements')
add_table(['Priority','Requirement IDs','Rationale'],[
    ['Must Have (M)',
     'SYS-FR-001 to 010, 012–013, 014–026, 027–028, 032–033, 037–038, 042–043, 046–060, 062–064, 066–070, 072–074\nSYS-NFR-001, 003–008, 011–014, 017–020\nSYS-INT-001 to 009\nSYS-DATA-001 to 015',
     'Core authentication, four first-prototype services end-to-end, common workflow, document upload, simulated payment, in-app notifications, officer and admin dashboards, PDF generation, and security controls are the minimum for a demonstrable prototype.'],
    ['Should Have (S)',
     'SYS-FR-007, 008, 025, 029–030, 034–035, 039–040, 044, 051, 057, 061, 065\nSYS-NFR-002, 009, 010, 015, 017, 022\nSYS-INT-008',
     'Password reset, department head reassignment, secondary services within each module, document verification, officer workload counts, email simulation, and accessibility features add substantial value where time permits.'],
    ['Could Have (C)',
     'SYS-FR-031, 036, 041, 045, 071\nSYS-NFR-016, 021',
     'Business license amendment, property document request, employment info update, lost document replacement, CSV export, and backup trigger are useful but not critical for the first prototype evaluation.'],
    ['Won\'t Have (W)\n(first prototype)',
     'SYS-INT-010 and all real external integrations\nReal payment gateway\nReal SMS delivery\nNative mobile app\nFull tax administration module\nMulti-language support',
     'Real government and banking integrations, native mobile apps, offline mode, and a full tax module are outside the academic prototype scope (D3, D6, Section 9.3).'],
], col_widths=[1.1,2.9,2.8])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 21 – TRACEABILITY MATRIX
# ═════════════════════════════════════════════════════════════════════════════
add_h1('21. Requirements Traceability Matrix')
add_body('The matrix below connects Phase 1 stakeholder needs to system requirements, the relevant module or feature area, MoSCoW priority, verification method, and related use case. Every important stakeholder need traces to at least one system requirement. Every important system requirement traces back to a stakeholder need or approved decision.')
tbl_caption('Table 40. Requirements traceability matrix')
add_table(['Stakeholder Need','Requirement(s)','Feature / Module','Priority','Verification','Use Case'],[
    ['N-C1','SYS-FR-001 to 005, 009','Authentication','M','T, I','UC-01, UC-02'],
    ['N-C2','SYS-FR-010, 011','Service Catalogue','M','D','UC-03'],
    ['N-C3','SYS-FR-014 to 016, 046 to 050','Application Mgmt, Doc Upload','M','D, T','UC-04 to UC-07'],
    ['N-C4','SYS-FR-051 to 053','Simulated Payment','M','D, T','UC-17'],
    ['N-C5','SYS-FR-055 to 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['N-C6','SYS-FR-017 to 019','Application Tracking','M','D','UC-15'],
    ['N-C7','SYS-FR-058 to 061','Notifications','M','T, D','UC-08 to UC-12'],
    ['N-C8','SYS-FR-020 to 021','Correction & Resubmit','M','D, T','UC-09'],
    ['N-C9','SYS-FR-072 to 073','Document Generation','M','D, T','UC-10, UC-11'],
    ['N-C10','SYS-FR-044, 074','Document Verification','S','D, T','UC-16'],
    ['N-C11','SYS-NFR-009 to 011, 017','Usability, Compatibility','S','D','All citizen UCs'],
    ['N-C12','SYS-NFR-003 to 008, 019–020','Security, Privacy','M','I, T','All UCs'],
    ['N-O1','SYS-FR-062 to 063','Officer Dashboard','M','D','UC-08'],
    ['N-O2','SYS-FR-064','Officer Dashboard','M','D','UC-08'],
    ['N-O3','SYS-FR-020, 058','Correction Request, Notifications','M','D, T','UC-09'],
    ['N-O4','SYS-FR-023 to 024','Application Decision','M','D, T','UC-10'],
    ['N-O5','SYS-FR-072, 043','Document Generation','M','D, T','UC-11'],
    ['N-O6','SYS-FR-054','Payment Status in Review','M','D','UC-08'],
    ['N-O7','SYS-FR-065, 025','Officer Workload, Dept Head','S','D','UC-08, UC-10'],
    ['N-A1','SYS-FR-066 to 067, 009','User & Office Mgmt','M','D','UC-13'],
    ['N-A2','SYS-FR-012 to 013, 068','Service Configuration','M','D','UC-12'],
    ['N-A3','SYS-FR-069','Audit Log','M','D, I','UC-14'],
    ['N-A4','SYS-FR-070','Summary Statistics','S','D','UC-14'],
    ['N-A5','SYS-NFR-012 to 013, 021','Reliability, Backup','M/C','D','—'],
    ['N-I1','SYS-NFR-014 to 015','Maintainability','S','I, A','—'],
    ['N-F1','SYS-FR-057','Finance View, Payment Records','S','D','—'],
    ['N-M1','SYS-FR-017, 069, SYS-NFR-018','Workflow, Audit, Integrity','M','T, I','All'],
    ['N-M2','SYS-FR-070 to 071','Reports & Statistics','S/C','D','UC-14'],
    ['N-M3','SYS-NFR-015 to 016','Maintainability, Scalability','S/C','A, I','—'],
    ['D1 (four modules)','SYS-FR-027 to 045','All four modules','M','D','UC-04 to UC-07'],
    ['D2 (tax as shared)','SYS-FR-055 to 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['D3 (simulated pay)','SYS-FR-051 to 053, SYS-INT-007','Simulated Payment','M','I, D','UC-17'],
    ['D4 (modular monolith)','SYS-NFR-014 to 016, SYS-INT-004–005','Architecture','M','I, A','—'],
    ['D5 (one service/module)','SYS-FR-028, 033, 038, 043','Four prototype services','M','D','UC-04 to 07'],
    ['D11 (prototype services)','SYS-FR-027, 032, 037, 042','Four prototype services','M','D','UC-04 to 07'],
], col_widths=[1.0,1.5,1.2,0.65,0.85,1.1])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 22 – V&V PLAN
# ═════════════════════════════════════════════════════════════════════════════
add_h1('22. Verification and Validation Plan')
add_body('Verification answers: Did we build the system correctly according to the specification? Validation answers: Did we build the right system for the stakeholders? Verification uses the specification as the benchmark; validation uses stakeholder needs. No testing or stakeholder validation has been carried out yet. This plan describes the intended approach.')
add_body('Four verification methods are used throughout this document: Inspection (I) — reviewing code, configuration, or documentation for compliance; Analysis (A) — evaluating properties through models or reasoning; Demonstration (D) — showing that a function works in a live scenario; and Test (T) — executing defined test cases and comparing outcomes to expected results.')
tbl_caption('Table 41. Verification and validation plan by requirement group')
add_table(['Requirement group','Primary V&V method','Expected evidence','Timing'],[
    ['Authentication (SYS-FR-001 to 009)','Test (T)','Vitest + Supertest unit and integration tests covering registration, login, role enforcement, session expiry, brute-force lockout, and CSRF protection pass with no failures.','During implementation'],
    ['Service Catalogue (SYS-FR-010 to 013)','Demonstration (D)','Walk-through showing all four modules listed, service details page displaying sample fee labelled as sample value, and admin able to disable a service.','During prototype review'],
    ['Application Management (SYS-FR-014 to 026)','Test (T) + Demonstration (D)','Automated tests verifying all valid status transitions succeed and all invalid transitions return an error. Live walk-through of full application lifecycle from Draft to Completed.','During implementation and review'],
    ['Module-specific forms (SYS-FR-027 to 045)','Demonstration (D)','Each of the four prototype services demonstrated end-to-end: form submission, officer review, approval, output generation.','During prototype review'],
    ['Document upload (SYS-FR-046 to 050)','Test (T)','Tests confirming acceptance of valid file types and rejection of invalid types and oversized files. Demonstration of officer viewing uploaded files.','During implementation'],
    ['Payment and Tax (SYS-FR-051 to 057)','Demonstration (D)','Simulated payment walk-through generating a sample receipt. Tax obligations page visible with sample data label. Tax payment updating obligation status.','During prototype review'],
    ['Notifications (SYS-FR-058 to 061)','Test (T)','Database records confirm notifications are created at each defined transition. Demonstration of unread count badge and mark-as-read.','During implementation'],
    ['Officer and Admin dashboards (SYS-FR-062 to 074)','Demonstration (D)','Walk-through of officer queue, filtering, review actions, and admin user management.','During prototype review'],
    ['Performance (SYS-NFR-001 to 002)','Test (T)','Response time measured under simulated 10-user load on the development machine. Results recorded with measurement conditions stated.','During testing phase'],
    ['Security controls (SYS-NFR-003 to 008)','Inspection (I) + Test (T)','Code inspection confirming HTTPS config, HttpOnly cookies, Helmet headers, rate limiting, Zod validation. Penetration test of authentication endpoints.','During implementation and testing'],
    ['Usability (SYS-NFR-009 to 011)','Demonstration (D)','Task scenario with a first-time user completing New Business Registration. Observer records time and errors. All form fields have labels; error messages inspected.','During evaluation'],
    ['Data integrity (SYS-NFR-018)','Test (T)','Test that deliberately fails mid-transaction confirms rollback; no partial records in database.','During implementation'],
    ['Privacy (SYS-NFR-019 to 020)','Test (T) + Inspection (I)','Tests confirm Citizen A cannot retrieve Citizen B\'s application data. File path inspection confirms no public URL exposes uploaded files.','During testing phase'],
    ['Stakeholder validation (V-1, V-2)','Validation','Questionnaire and interview results (if validation activities are carried out) compared against stakeholder needs. Discrepancies recorded and requirements updated.','After stakeholder validation activities'],
], col_widths=[1.6,1.3,2.9,0.95])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 23 – RISKS, CONSTRAINTS, OPEN ISSUES
# ═════════════════════════════════════════════════════════════════════════════
add_h1('23. Requirements Risks, Constraints, and Open Issues')
add_body('The following risks, constraints, and open issues affect the requirements and must be managed throughout the project. They connect directly to the Phase 1 assumptions and verification items.')
tbl_caption('Table 42. Requirements risks, constraints, and open issues')
add_table(['Item','Type','Description','Phase 1 reference','Response'],[
    ['RI-1','Risk','Official Adama government procedures, required documents, and fees for each service are unknown. Requirements reference sample values. If official values become available, specific form fields and fee amounts may need revision.','V-4, A-5','Use sample values clearly labelled. Mark all procedure-specific requirements as subject to revision after V-4 is resolved.'],
    ['RI-2','Risk','Stakeholder validation activities (interviews, questionnaires) have not been carried out. Requirements may not reflect actual user priorities.','V-1, V-2, D9','Requirements are preliminary. Plan a requirements review meeting after validation activities are completed.'],
    ['RI-3','Risk','Official names and responsibilities of the four proposed service offices are unverified. The module-to-office mapping in requirements may change.','A-12, V-7','Use proposed office names with a note that they are working labels. Update if official names are confirmed.'],
    ['RI-4','Constraint','Ethiopian data protection and e-service regulations relevant to the prototype have not been reviewed. Privacy and security requirements may need strengthening in a real deployment.','V-3','Prototype security requirements are designed conservatively. Flag for legal review before any real deployment.'],
    ['RI-5','Risk','Scope growth: adding features beyond the agreed four first-prototype services and the shared platform may prevent completion within the academic period.','D1, D5, Section 9.3','Apply change control. Any addition must be approved against the MoSCoW priority. Won\'t Have items are frozen.'],
    ['RI-6','Constraint','External government and banking integrations must remain simulated. Any requirement that depends on real external data is out of scope.','D3, D6','Simulated data sources and payment are defined. Interface stubs are marked in code for future integration.'],
    ['RI-7','Open issue','The language of the user interface is assumed to be English [A-7]. If Amharic or Oromo language support is required, a significant number of UI requirements would be affected.','A-7','Confirm interface language requirement with the instructor before implementation begins.'],
    ['RI-8','Open issue','The acceptable file storage mechanism for uploaded documents in a deployed environment has not been confirmed. The prototype uses local filesystem.','A-9','Confirm with instructor. Prototype uses local filesystem with an environment-variable path.'],
    ['RI-9','Risk','The team may not have full skill coverage for all selected technologies at the start of implementation.','A-10','Plan a skills assessment and allocate training or pairing early in the implementation phase.'],
    ['RI-10','Constraint','No real personal, land, business, or tax records may be used. All prototype data is sample data. Requirements involving these data must clearly specify that sample values are used.','A-4, A-8','All requirements referencing personal or government records include the label [sample data].'],
], col_widths=[0.5,0.7,2.7,1.0,1.9])

# ═════════════════════════════════════════════════════════════════════════════
#  SECTION 24 – PHASE 2 SUMMARY
# ═════════════════════════════════════════════════════════════════════════════
add_h1('24. Phase 2 Summary and Outputs')
add_body('Phase 2 has completed the Requirements Engineering work for the Adama E-Government Service Platform prototype. The following outputs have been produced:')
for i in [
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
    add_bullet(i)
add_body('All requirements are preliminary and subject to revision after stakeholder validation activities V-1 and V-2 have been completed and after instructor review. Items marked with assumption or verification references must be resolved before detailed design begins.')
add_body('These outputs feed directly into Phase 3: Conceptual Design. The design phase will use the functional requirements to define system architecture, the data requirements to produce an entity-relationship diagram and schema, the interface requirements to design API contracts, and the non-functional requirements to select design patterns, security mechanisms, and performance strategies. Phase 3 shall not begin until this combined Phase 1 and Phase 2 report has been reviewed and approved.')
page_break()

# ═════════════════════════════════════════════════════════════════════════════
#  REFERENCES
# ═════════════════════════════════════════════════════════════════════════════
add_h1('References')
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
    p = add_body(ref, sa=4, ls=1.2)
    p.paragraph_format.left_indent       = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)

# ═════════════════════════════════════════════════════════════════════════════
#  SAVE
# ═════════════════════════════════════════════════════════════════════════════
doc.save(OUT_FILE)
print(f'SUCCESS\nSaved: {OUT_FILE}')
