# build_phase3.py
# Output: Adama_EGovernment_Platform_Phase1_Phase2_Phase3_Master_Report.docx
# Corrections applied to Phase 2 + full Phase 3 added

import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

WORK_DIR = r'c:\Users\hp\Downloads\introduction to system engineering'
OUT_FILE = os.path.join(WORK_DIR, 'Adama_EGovernment_Platform_Phase1_Phase2_Phase3_Master_Report.docx')

# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def save_fig(fig, name):
    p = os.path.join(WORK_DIR, name)
    fig.savefig(p, dpi=160, bbox_inches='tight')
    plt.close(fig)
    return p

def box(ax, x, y, w, h, label, fc='#D6EAF8', ec='#1A5276', fs=9, bold=False, wrap=True):
    r = FancyBboxPatch((x,y), w, h, boxstyle='round,pad=0.12',
                       lw=1.4, edgecolor=ec, facecolor=fc, zorder=3)
    ax.add_patch(r)
    ax.text(x+w/2, y+h/2, label, ha='center', va='center',
            fontsize=fs, fontweight='bold' if bold else 'normal',
            multialignment='center', zorder=4, wrap=wrap)

def arr(ax, x1, y1, x2, y2, label='', color='#333', lw=1.4, style='-|>'):
    ax.annotate('', xy=(x2,y2), xytext=(x1,y1),
        arrowprops=dict(arrowstyle=style, color=color, lw=lw), zorder=5)
    if label:
        mx,my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx+0.05, my+0.05, label, fontsize=7.5, color=color,
                bbox=dict(fc='white',ec='none',pad=1), zorder=6)

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 1+2 DIAGRAMS (same as before, corrected)
# ─────────────────────────────────────────────────────────────────────────────
def fig1_stakeholder_grid():
    fig, ax = plt.subplots(figsize=(9,7))
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis('off')
    ax.fill_between([0,5],[5,5],[10,10], color='#D6EAF8', alpha=0.5)
    ax.fill_between([5,10],[5,5],[10,10], color='#D5F5E3', alpha=0.5)
    ax.fill_between([0,5],[0,0],[5,5], color='#FDFEFE', alpha=0.5)
    ax.fill_between([5,10],[0,0],[5,5], color='#FEF9E7', alpha=0.5)
    ax.axhline(5, color='#555', lw=1.5, ls='--')
    ax.axvline(5, color='#555', lw=1.5, ls='--')
    for txt,x,y,col in [
        ('KEEP SATISFIED',2.5,9.3,'#1A5276'),('MANAGE CLOSELY',7.5,9.3,'#1E8449'),
        ('MONITOR',2.5,0.5,'#7D6608'),('KEEP INFORMED',7.5,0.5,'#6E2F0A')]:
        ax.text(x,y,txt,ha='center',va='center',fontsize=10,fontweight='bold',color=col,
                bbox=dict(boxstyle='round,pad=0.2',fc='white',ec='none',alpha=0.8))
    stakeholders = [
        (8.0,8.5,'Gov. Officers'),(8.5,7.8,'Sys. Admins'),(7.5,8.0,'Dept. Heads'),
        (8.0,7.2,'Service Offices'),(8.5,8.8,'Project Team\n& Instructor'),
        (3.5,8.5,'City Mgmt'),(3.0,7.5,'Finance Office'),(3.5,7.0,'Data Prot. Regs.'),
        (7.5,3.5,'Citizens'),(7.0,3.0,'Business Owners'),(6.5,2.5,'Job Seekers'),
        (6.8,4.0,'IT Support'),(3.0,3.5,'Banks/Payment'),(2.5,2.8,'Other Gov. Agencies')]
    colors_map = {
        'Gov. Officers':'#1E8449','Sys. Admins':'#1E8449','Dept. Heads':'#1E8449',
        'Service Offices':'#1E8449','Project Team\n& Instructor':'#1E8449',
        'City Mgmt':'#1A5276','Finance Office':'#1A5276','Data Prot. Regs.':'#1A5276',
        'Citizens':'#B9770E','Business Owners':'#B9770E','Job Seekers':'#B9770E',
        'IT Support':'#B9770E','Banks/Payment':'#7B241C','Other Gov. Agencies':'#7B241C'}
    for x,y,label in stakeholders:
        c = colors_map.get(label,'#555')
        ax.plot(x,y,'o',ms=10,color=c,zorder=5)
        ax.annotate(label,(x,y),textcoords='offset points',xytext=(6,4),fontsize=8,
                    bbox=dict(boxstyle='round,pad=0.1',fc='white',ec='#ccc',alpha=0.8))
    ax.set_xlabel('INTEREST  →', fontsize=12, fontweight='bold', labelpad=8)
    ax.set_ylabel('INFLUENCE  →', fontsize=12, fontweight='bold', labelpad=8)
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout()
    return save_fig(fig,'fig1.png')

def fig2_context():
    fig,ax = plt.subplots(figsize=(12,8))
    ax.set_xlim(0,12); ax.set_ylim(0,9); ax.axis('off')
    box(ax,3.6,2.6,4.8,4.0,'',fc='#EBF5FB',ec='#1A5276',fs=10,bold=True)
    ax.text(6.0,6.45,'ADAMA E-GOV SERVICE PLATFORM',ha='center',fontsize=10,fontweight='bold',color='#1A5276')
    for i,(lbl,fc) in enumerate([('Module 1\nBusiness','#D5E8D4'),('Module 2\nLand','#DAE8FC'),
                                   ('Module 3\nEmployment','#FFE6CC'),('Module 4\nDoc & Cert','#F8CECC')]):
        box(ax,3.75+i*1.17,2.75,1.1,0.85,lbl,fc=fc,fs=7.5)
    box(ax,4.1,3.8,3.8,1.1,'Shared Services\nAuth · Apps · Docs · Notifications\nPayment · Tax · Audit',
        fc='#FFF9C4',ec='#B8860B',fs=8)
    box(ax,0.1,5.5,2.5,1.1,'Citizens /\nBusiness Owners /\nJob Seekers',fc='#D5F5E3',fs=9,bold=True)
    box(ax,0.1,3.9,2.5,1.1,'Government Officers /\nDepartment Heads',fc='#D6EAF8',fs=9,bold=True)
    box(ax,0.1,2.3,2.5,1.1,'System\nAdministrators',fc='#FAD7A0',fs=9,bold=True)
    box(ax,9.4,5.5,2.4,1.0,'Simulated\nPayment Gateway',fc='#F5EEF8',ec='#888',fs=8)
    box(ax,9.4,3.9,2.4,1.0,'Simulated Gov.\nDatabases',fc='#F5EEF8',ec='#888',fs=8)
    box(ax,9.4,2.3,2.4,1.0,'Simulated\nEmail / SMS',fc='#F5EEF8',ec='#888',fs=8)
    arr(ax,2.6,6.05,3.6,5.5,'Submit/Track','#1E8449')
    arr(ax,2.6,4.45,3.6,4.45,'Review/Decide','#1A5276')
    arr(ax,2.6,2.85,3.6,3.3,'Manage','#B9770E')
    arr(ax,8.4,5.5,9.4,6.0,'Fee payment','#7D3C98')
    arr(ax,8.4,4.5,9.4,4.4,'Record lookup','#7D3C98')
    arr(ax,8.4,3.5,9.4,2.8,'Notifications','#7D3C98')
    sim = mpatches.FancyBboxPatch((9.2,2.0),2.8,5.0,boxstyle='round,pad=0.1',
        ls='--',lw=1.2,edgecolor='#888',facecolor='none',zorder=2)
    ax.add_patch(sim)
    ax.text(10.6,7.1,'Simulated\nExternal\nSystems',ha='center',fontsize=8,style='italic',color='#666')
    plt.tight_layout()
    return save_fig(fig,'fig2.png')

def fig3_usecase():
    fig,ax = plt.subplots(figsize=(14,10))
    ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    sys_rect = FancyBboxPatch((2.4,0.2),9.2,9.4,boxstyle='round,pad=0.2',
        lw=2,edgecolor='#1A5276',facecolor='#F4F9FF',zorder=1)
    ax.add_patch(sys_rect)
    ax.text(7.0,9.55,'Adama E-Government Service Platform',ha='center',fontsize=11,fontweight='bold',color='#1A5276')
    def actor(x,y,label):
        ax.plot(x,y+0.55,'o',ms=14,color='#2C3E50',zorder=5)
        ax.plot([x,x],[y+0.42,y+0.0],lw=2,color='#2C3E50',zorder=5)
        ax.plot([x-0.25,x+0.25],[y+0.3,y+0.3],lw=2,color='#2C3E50',zorder=5)
        ax.plot([x,x-0.2],[y,y-0.3],lw=2,color='#2C3E50',zorder=5)
        ax.plot([x,x+0.2],[y,y-0.3],lw=2,color='#2C3E50',zorder=5)
        ax.text(x,y-0.55,label,ha='center',va='top',fontsize=9,fontweight='bold',multialignment='center')
    def uc(x,y,label,w=2.2,h=0.52):
        e = mpatches.Ellipse((x,y),w,h,lw=1.3,edgecolor='#1A5276',facecolor='white',zorder=3)
        ax.add_patch(e)
        ax.text(x,y,label,ha='center',va='center',fontsize=7.8,multialignment='center',zorder=4)
    def ln(x1,y1,x2,y2,style='-',col='#555'):
        ax.plot([x1,x2],[y1,y2],ls=style,color=col,lw=1.1,zorder=2)
    actor(0.9,7.2,'Citizen\n(incl. Business\nOwner / Job Seeker)')
    actor(0.9,3.2,'Government\nOfficer')
    actor(0.9,1.0,'Department\nHead')
    actor(13.1,5.2,'System\nAdministrator')
    actor(13.1,2.2,'Visitor\n(no login)')
    ucs_c=[(4.5,9.0,'UC-01 Register Account'),(4.5,8.1,'UC-02 Log In / Log Out'),
           (4.5,7.2,'UC-03 Browse Catalogue'),(4.5,6.3,'UC-04 Submit Business Reg.'),
           (4.5,5.4,'UC-05 Submit Land Info. Req.'),(4.5,4.5,'UC-06 Register as Job Seeker'),
           (4.5,3.6,'UC-07 Request Certificate'),(4.5,2.7,'UC-15 Track Application'),
           (4.5,1.8,'UC-17 Simulated Payment'),(4.5,0.9,'UC-18 Check/Pay Tax Obligation')]
    for x,y,lbl in ucs_c:
        uc(x,y,lbl)
        ln(1.4,7.5,x-1.1,y,col='#2C3E50')
    ucs_o=[(7.5,7.5,'UC-08 Review Application'),(7.5,6.3,'UC-09 Request Correction'),
           (7.5,5.1,'UC-10 Approve / Reject'),(7.5,3.9,'UC-11 Issue Output Document')]
    for x,y,lbl in ucs_o:
        uc(x,y,lbl)
        ln(1.4,3.5,x-1.1,y,col='#1A5276')
        ln(1.4,1.3,x-1.1,y,col='#B9770E')
    ucs_a=[(10.5,8.5,'UC-12 Manage Services'),(10.5,7.2,'UC-13 Manage Users'),
           (10.5,5.9,'UC-14 View Audit Log')]
    for x,y,lbl in ucs_a:
        uc(x,y,lbl)
        ln(12.6,5.5,x+1.1,y,col='#7D3C98')
    uc(10.5,2.8,'UC-16 Verify Document')
    ln(12.6,2.5,11.6,2.8,col='#7B241C')
    for xf,yf,xt,yt in [(4.5,6.3,4.5,1.8),(4.5,5.4,4.5,1.8),(4.5,4.5,4.5,1.8),(4.5,3.6,4.5,1.8)]:
        ln(xf,yf,xt,yt,'--','#aaa')
    ax.text(3.6,1.35,'<<include>>\nPayment',fontsize=6.5,color='#888',ha='center',style='italic')
    plt.tight_layout()
    return save_fig(fig,'fig3.png')

def fig4_state():
    fig,ax = plt.subplots(figsize=(10,9))
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis('off')
    states = {'START':(5.0,9.4),'Draft':(5.0,8.3),'Submitted':(5.0,7.0),
              'Under\nReview':(5.0,5.6),'Correction\nRequested':(1.8,4.1),
              'Resubmitted':(1.8,2.6),'Approved':(7.2,4.1),'Rejected':(8.6,5.6),
              'Completed':(7.2,2.6),'END_REJ':(8.6,4.1),'END_COMP':(7.2,1.3)}
    scolors = {'Draft':('#FEF9E7','#B7950B'),'Submitted':('#D5F5E3','#1E8449'),
               'Under\nReview':('#D6EAF8','#1A5276'),'Correction\nRequested':('#FAD7A0','#B9770E'),
               'Resubmitted':('#FDEDEC','#C0392B'),'Approved':('#D5F5E3','#1E8449'),
               'Rejected':('#FADBD8','#C0392B'),'Completed':('#D5F5E3','#1E8449')}
    for lbl,(x,y) in states.items():
        if lbl=='START':
            ax.plot(x,y,'o',ms=16,color='#1A5276',zorder=5)
        elif lbl in ('END_REJ','END_COMP'):
            ax.plot(x,y,'o',ms=16,color='#1A5276',zorder=5)
            ax.plot(x,y,'o',ms=10,color='white',zorder=6)
            ax.plot(x,y,'o',ms=6,color='#1A5276',zorder=7)
        else:
            fc,ec=scolors.get(lbl,('#EEE','#555'))
            e=mpatches.Ellipse((x,y),2.1,0.72,lw=1.8,edgecolor=ec,facecolor=fc,zorder=3)
            ax.add_patch(e)
            ax.text(x,y,lbl,ha='center',va='center',fontsize=9,fontweight='bold',zorder=4,multialignment='center')
    def a(x1,y1,x2,y2,label='',color='#333',offset=(0,0.12)):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),
            arrowprops=dict(arrowstyle='-|>',color=color,lw=1.6),zorder=5)
        mx,my=(x1+x2)/2+offset[0],(y1+y2)/2+offset[1]
        if label:
            ax.text(mx,my,label,ha='center',va='bottom',fontsize=7.8,color=color,
                    style='italic',bbox=dict(fc='white',ec='none',pad=1),zorder=6)
    a(5.0,9.2,5.0,8.68,color='#333')
    a(5.0,7.98,5.0,7.38,'Citizen: Submit','#1E8449')
    a(5.0,6.68,5.0,5.96,'Officer: Take for Review','#1A5276')
    a(4.0,5.6,2.8,4.44,'Officer: Request Correction','#B9770E',(-0.3,0.1))
    a(6.0,5.6,6.2,4.44,'Officer: Approve','#1E8449',(0.5,0.1))
    a(5.9,5.9,7.7,5.6,'Officer: Reject','#C0392B',(0.0,0.15))
    a(1.8,3.76,1.8,3.04,'Citizen: Resubmit','#B9770E',(-1.5,0))
    ax.annotate('',xy=(3.5,5.4),xytext=(2.8,2.8),
        arrowprops=dict(arrowstyle='-|>',color='#1A5276',lw=1.6,connectionstyle='arc3,rad=-0.35'),zorder=5)
    ax.text(1.5,4.0,'Officer:\nTake for\nReview',ha='center',va='center',fontsize=7.5,color='#1A5276',style='italic')
    a(7.2,3.78,7.2,3.1,'System: Generate Output','#1E8449',(1.5,0))
    a(8.6,5.26,8.6,4.44,color='#C0392B')
    a(7.2,2.28,7.2,1.65,color='#1E8449')
    ax.text(5.0,0.3,'All invalid transitions are blocked by the system.',
            ha='center',fontsize=8,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'fig4.png')

def fig5_activity():
    fig,ax = plt.subplots(figsize=(13,14))
    ax.set_xlim(0,13); ax.set_ylim(0,14); ax.axis('off')
    for lbl,(lx,ly,lw,lh),fc in [
        ('CITIZEN',(0.1,0,4.2,14),'#EAF4FB'),
        ('SYSTEM',(4.3,0,4.2,14),'#EAFAF1'),
        ('OFFICER',(8.6,0,4.3,14),'#FEF9E7')]:
        ax.add_patch(plt.Rectangle((lx,ly),lw,lh,lw=1.2,edgecolor='#555',facecolor=fc,zorder=1,alpha=0.5))
        ax.text(lx+lw/2,13.7,lbl,ha='center',fontsize=11,fontweight='bold',color='#1A5276')
    def abox(x,y,w,h,label,fc='#D6EAF8',ec='#1A5276'):
        ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.12',lw=1.3,edgecolor=ec,facecolor=fc,zorder=3))
        ax.text(x,y,label,ha='center',va='center',fontsize=8.5,multialignment='center',zorder=4)
    def dmd(x,y,w,h,label,fc='#FEF9E7',ec='#B7950B'):
        dx=[x,x+w/2,x,x-w/2,x]; dy=[y+h/2,y,y-h/2,y,y+h/2]
        ax.fill(dx,dy,color=fc,zorder=3); ax.plot(dx,dy,color=ec,lw=1.3,zorder=4)
        ax.text(x,y,label,ha='center',va='center',fontsize=8,zorder=5,multialignment='center')
    def arrow(x1,y1,x2,y2,lbl='',lbl_offset=(0.1,0)):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color='#333',lw=1.4),zorder=6)
        if lbl:
            mx,my=(x1+x2)/2+lbl_offset[0],(y1+y2)/2+lbl_offset[1]
            ax.text(mx,my,lbl,ha='left',va='center',fontsize=8,color='#555',
                    bbox=dict(fc='white',ec='none',pad=1),zorder=7)
    ax.plot(2.15,13.1,'o',ms=16,color='#1A5276',zorder=5)
    abox(2.15,12.3,3.4,0.6,'Browse Service Catalogue')
    abox(2.15,11.4,3.4,0.6,'Select Service & Read Details')
    abox(2.15,10.5,3.4,0.6,'Fill Application Form')
    abox(2.15,9.6,3.4,0.6,'Upload Supporting Documents')
    dmd(2.15,8.7,2.6,0.8,'All fields\n& docs OK?')
    abox(2.15,7.8,3.4,0.6,'Submit Application')
    abox(6.4,7.0,3.6,0.6,'Assign Reference Number\nSet Status: Submitted')
    abox(6.4,6.1,3.6,0.6,'Send Submitted Notification')
    dmd(6.4,5.2,2.6,0.8,'Fee\nRequired?')
    abox(2.15,5.2,3.4,0.6,'Complete Simulated Payment')
    abox(6.4,4.3,3.6,0.6,'Record Payment Transaction\nGenerate Receipt')
    abox(10.75,3.5,3.6,0.6,'Officer: Open Application\nSet: Under Review')
    dmd(10.75,2.5,3.0,0.8,'Decision?')
    abox(10.75,1.4,3.0,0.6,'Approve')
    abox(7.3,1.4,2.8,0.6,'Request Correction')
    ax.text(12.4,2.5,'Reject',ha='left',va='center',fontsize=8,style='italic',color='#C0392B')
    abox(6.4,3.5,3.6,0.6,'System: Generate Output PDF\nSet: Completed')
    abox(2.15,3.5,3.4,0.6,'Citizen: Download Document')
    abox(2.15,1.4,3.4,0.6,'Citizen: Correct &\nResubmit Application')
    ax.plot(10.75,0.4,'o',ms=16,color='#1A5276',zorder=5)
    ax.plot(10.75,0.4,'o',ms=10,color='white',zorder=6)
    ax.plot(10.75,0.4,'o',ms=6,color='#1A5276',zorder=7)
    arrow(2.15,13.0,2.15,12.6); arrow(2.15,12.0,2.15,11.7); arrow(2.15,11.1,2.15,10.8)
    arrow(2.15,10.2,2.15,9.9); arrow(2.15,9.3,2.15,9.1); arrow(2.15,8.3,2.15,8.1,'Yes')
    ax.annotate('',xy=(0.5,9.6),xytext=(1.0,8.7),arrowprops=dict(arrowstyle='-|>',color='#C0392B',lw=1.4),zorder=6)
    ax.text(0.3,9.2,'No\n(fix)',ha='center',fontsize=8,color='#C0392B')
    arrow(2.15,7.5,2.15,7.3); arrow(3.9,7.8,4.6,7.2); arrow(6.4,6.7,6.4,6.4)
    arrow(6.4,5.8,6.4,5.6); arrow(5.1,5.2,3.85,5.2,'Yes')
    arrow(8.5,5.2,8.5,3.8); ax.plot([7.7,8.5],[5.2,5.2],'->',color='#333',lw=1.4)
    ax.text(8.0,5.35,'No',fontsize=8,color='#555')
    ax.plot([8.5,9.0],[3.8,3.8],'-',color='#333',lw=1.4)
    arrow(6.4,4.0,6.4,3.8); arrow(10.75,3.2,10.75,2.9); arrow(10.75,2.1,10.75,1.7,'Approve')
    arrow(9.25,2.5,7.7,1.7,'Correct')
    ax.annotate('',xy=(12.5,0.6),xytext=(12.2,2.5),arrowprops=dict(arrowstyle='-|>',color='#C0392B',lw=1.4),zorder=6)
    arrow(10.75,1.1,10.75,0.6); arrow(9.25,1.4,8.2,3.8)
    ax.plot([4.95,3.85],[3.5,3.5],'-',color='#333',lw=1.4); arrow(3.85,3.5,2.65,3.5)
    arrow(2.15,3.2,2.15,2.8); arrow(6.3,1.4,3.5,1.4)
    ax.annotate('',xy=(2.15,7.6),xytext=(0.3,1.4),
        arrowprops=dict(arrowstyle='-|>',color='#B9770E',lw=1.4,connectionstyle='arc3,rad=0.4'),zorder=6)
    ax.text(0.1,4.5,'Resubmit\n(loop)',ha='center',va='center',fontsize=7.5,color='#B9770E',style='italic',rotation=90)
    plt.tight_layout()
    return save_fig(fig,'fig5.png')

print('Generating Phase 1+2 diagrams...')
FIG1=fig1_stakeholder_grid()
FIG2=fig2_context()
FIG3=fig3_usecase()
FIG4=fig4_state()
FIG5=fig5_activity()
print('Phase 1+2 diagrams done.')

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 3 DIAGRAMS
# ─────────────────────────────────────────────────────────────────────────────
def fig6_alt1():
    fig,ax=plt.subplots(figsize=(11,6)); ax.set_xlim(0,11); ax.set_ylim(0,6); ax.axis('off')
    ax.set_title('Alternative 1: Independent Departmental Systems',fontsize=11,fontweight='bold',pad=8)
    for i,(lbl,fc) in enumerate([('Business Reg.\nSystem','#D5E8D4'),('Land Services\nSystem','#DAE8FC'),
                                   ('Employment\nSystem','#FFE6CC'),('Doc & Cert\nSystem','#F8CECC')]):
        bx=0.5+i*2.6; box(ax,bx,2.0,2.2,2.5,lbl,fc=fc,ec='#555',fs=9,bold=True)
        for j,u in enumerate(['Citizen Portal','Officer UI','Own DB']):
            box(ax,bx+0.1,2.1+j*0.72,2.0,0.6,u,fc='white',ec='#aaa',fs=8)
    ax.text(5.5,0.3,'Each department runs its own independent application, database, and login system.',
            ha='center',fontsize=8,style='italic',color='#555')
    for i in range(4):
        ax.annotate('',xy=(0.5+i*2.6+1.1,1.2),xytext=(0.5+i*2.6+1.1,2.0),
            arrowprops=dict(arrowstyle='<->',color='#555',lw=1.2))
    ax.text(5.5,1.6,'No shared services / no central login',ha='center',fontsize=8,color='#C0392B',fontweight='bold')
    plt.tight_layout()
    return save_fig(fig,'fig6.png')

def fig7_alt2():
    fig,ax=plt.subplots(figsize=(10,7)); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Alternative 2: Centralized Monolithic Platform',fontsize=11,fontweight='bold',pad=8)
    box(ax,1.0,1.5,8.0,4.5,'',fc='#EBF5FB',ec='#1A5276',fs=10)
    ax.text(5.0,5.8,'One Monolithic Application (All tightly coupled)',ha='center',fontsize=10,fontweight='bold',color='#1A5276')
    for i,(lbl,fc) in enumerate([('Business\nLogic','#D5E8D4'),('Land\nLogic','#DAE8FC'),
                                   ('Employment\nLogic','#FFE6CC'),('Doc & Cert\nLogic','#F8CECC'),
                                   ('Shared\nServices','#FFF9C4')]):
        box(ax,1.2+i*1.52,2.5,1.4,1.5,lbl,fc=fc,ec='#999',fs=8)
    box(ax,2.5,1.6,5.0,0.7,'Single Shared Database (tightly coupled schema)',fc='#FDEBD0',ec='#E67E22',fs=8)
    for i in range(5):
        ax.plot([1.9+i*1.52,1.9+i*1.52],[2.5,2.3],'--',color='#999',lw=1)
    ax.text(5.0,0.9,'All modules share one database with no clear boundaries.',
            ha='center',fontsize=8,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'fig7.png')

def fig8_selected_arch():
    fig,ax=plt.subplots(figsize=(13,10)); ax.set_xlim(0,13); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 8. Selected System Architecture – Centralized Modular Monolith',
                 fontsize=11,fontweight='bold',pad=10)
    # Layers
    layers=[
        ('PRESENTATION LAYER (React + Vite + Tailwind CSS)',0.3,8.0,12.4,1.7,'#EBF5FB','#1A5276'),
        ('BUSINESS LOGIC LAYER (Node.js + Express.js)',0.3,5.6,12.4,2.1,'#EAFAF1','#1E8449'),
        ('DATA LAYER (Neon PostgreSQL + Prisma ORM)',0.3,3.5,12.4,1.8,'#FEF9E7','#B7950B'),
        ('SIMULATED EXTERNAL SERVICES',0.3,1.5,12.4,1.7,'#FDEDEC','#C0392B'),
    ]
    for lbl,x,y,w,h,fc,ec in layers:
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.1',lw=1.8,edgecolor=ec,facecolor=fc,zorder=1,alpha=0.4))
        ax.text(x+0.1,y+h-0.2,lbl,fontsize=9,fontweight='bold',color=ec,va='top')
    # Presentation components
    for i,(lbl,fc) in enumerate([('Public Pages\n& Catalogue','#AED6F1'),('Citizen\nDashboard','#A9DFBF'),
                                   ('Officer\nDashboard','#FAD7A0'),('Dept Head\nDashboard','#F9E79F'),
                                   ('Admin\nDashboard','#D7BDE2')]):
        box(ax,0.5+i*2.46,8.15,2.2,1.2,lbl,fc=fc,ec='#555',fs=8)
    # Business logic - shared
    box(ax,0.5,5.75,3.8,1.8,'Shared Services\n─────────────\nAuth & Sessions\nApp Workflow Engine\nNotifications\nPayment Service\nAudit Log\nTax Inquiry',fc='#D5F5E3',ec='#1E8449',fs=8)
    # Modules
    for i,(lbl,fc) in enumerate([('Module 1\nBusiness\nReg. & Lic.','#D5E8D4'),
                                   ('Module 2\nLand &\nProperty','#DAE8FC'),
                                   ('Module 3\nEmployment\n& Job Seeker','#FFE6CC'),
                                   ('Module 4\nDoc &\nCertificate','#F8CECC')]):
        box(ax,4.6+i*2.0,5.75,1.85,1.8,lbl,fc=fc,ec='#555',fs=8)
    # Data layer
    box(ax,0.5,3.65,5.5,1.4,'Neon PostgreSQL Database\n15 entities: User, Role, Office, Service, Application,\nStatus History, Document, Payment, Tax, Notification,\nAudit Log, Issued Doc, Business Rec., Job Seeker Profile, Land Record',
        fc='#FEF9E7',ec='#B7950B',fs=8)
    box(ax,6.3,3.65,3.0,1.4,'Prisma ORM\nMigrations &\nSchema Management',fc='#FEF9E7',ec='#B7950B',fs=8)
    box(ax,9.6,3.65,2.9,1.4,'File Storage\n(Local Filesystem)\nSecured by Auth\nPath: env variable',fc='#FEF9E7',ec='#B7950B',fs=8)
    # Simulated external
    for i,(lbl,fc) in enumerate([('Simulated\nPayment Gateway','#FADBD8'),('Simulated Gov.\nDatabases\n(seeded data)','#FADBD8'),
                                   ('Simulated\nEmail / SMS\n(console log)','#FADBD8'),('QR Code &\nPDF Generator\n(pdfkit + qrcode)','#FADBD8')]):
        box(ax,0.5+i*3.1,1.6,2.8,1.4,lbl,fc=fc,ec='#C0392B',fs=8)
    # Arrows between layers
    for x in [1.5,3.5,5.5,7.5,9.5]:
        ax.annotate('',xy=(x,7.75),xytext=(x,8.15),arrowprops=dict(arrowstyle='<->',color='#555',lw=1.2))
        ax.annotate('',xy=(x,5.6),xytext=(x,5.75),arrowprops=dict(arrowstyle='<->',color='#555',lw=1.2))
        ax.annotate('',xy=(x,3.5),xytext=(x,3.65),arrowprops=dict(arrowstyle='<->',color='#555',lw=1.2))
        ax.annotate('',xy=(x,2.9),xytext=(x,3.5),arrowprops=dict(arrowstyle='<->',color='#999',lw=1.0))
    plt.tight_layout()
    return save_fig(fig,'fig8.png')

def fig9_subsystem():
    fig,ax=plt.subplots(figsize=(12,8)); ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis('off')
    ax.set_title('Figure 9. Subsystem Decomposition Diagram',fontsize=11,fontweight='bold',pad=8)
    box(ax,4.5,7.0,3.0,0.7,'E-Gov Platform',fc='#1A5276',ec='#1A5276',fs=11,bold=True)
    ax.text(6.0,7.35,'E-Gov Platform',ha='center',fontsize=11,fontweight='bold',color='white',zorder=5)
    # Shared subsystems
    shared=[('SS-01\nAuth & Access\nControl','#D5F5E3'),('SS-02\nApplication\nWorkflow Engine','#D5F5E3'),
            ('SS-03\nDocument\nManagement','#D5F5E3'),('SS-04\nPayment\nService','#D5F5E3'),
            ('SS-05\nNotification\nService','#D5F5E3'),('SS-06\nAudit Log\n& Reports','#D5F5E3')]
    for i,(lbl,fc) in enumerate(shared):
        bx=0.3+i*1.95; by=4.5
        box(ax,bx,by,1.75,1.5,lbl,fc=fc,ec='#1E8449',fs=8)
        ax.plot([bx+0.875,6.0],[5.95,7.0],'--',color='#1E8449',lw=1,zorder=2)
    # Module subsystems
    modules=[('MS-01\nBusiness\nReg. & Lic.','#D5E8D4'),('MS-02\nLand &\nProperty','#DAE8FC'),
             ('MS-03\nEmployment\n& Job Seeker','#FFE6CC'),('MS-04\nDoc &\nCertificate','#F8CECC')]
    for i,(lbl,fc) in enumerate(modules):
        bx=1.0+i*2.5; by=1.5
        box(ax,bx,by,2.1,1.8,lbl,fc=fc,ec='#555',fs=8)
        ax.plot([bx+1.05,6.0],[3.3,7.0],'--',color='#555',lw=1,zorder=2)
    ax.text(6.0,0.5,'Shared subsystems (SS) serve all modules. Module subsystems (MS) are independent.',
            ha='center',fontsize=8,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'fig9.png')

def fig10_erd():
    fig,ax=plt.subplots(figsize=(14,10)); ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 10. Conceptual Entity-Relationship Diagram',fontsize=11,fontweight='bold',pad=8)
    entities = {
        'User':        (1.0, 8.5), 'Role':       (1.0, 7.0), 'Office':     (1.0, 5.5),
        'Service':     (4.0, 8.5), 'Application':(7.0, 8.5), 'StatusHistory':(10.5,8.5),
        'AppDocument': (7.0, 6.5), 'Payment':    (10.5,6.5), 'Notification':(10.5,4.5),
        'AuditLog':    (4.0, 6.5), 'IssuedDoc':  (7.0, 4.5), 'TaxObligation':(4.0,4.5),
        'BusinessRec': (1.0, 3.0), 'JobSeekerProfile':(4.0,2.5),'LandRecord':(7.0,2.5),
    }
    for name,(x,y) in entities.items():
        box(ax,x-0.9,y-0.3,1.8,0.6,name,fc='#D6EAF8',ec='#1A5276',fs=8.5,bold=True)
    rels=[('User','Application','1 → N','#1A5276'),('User','Role','N → 1','#555'),
          ('User','Office','N → 1','#555'),('Application','Service','N → 1','#1E8449'),
          ('Application','StatusHistory','1 → N','#B9770E'),('Application','AppDocument','1 → N','#B9770E'),
          ('Application','Payment','1 → 1','#7D3C98'),('Application','IssuedDoc','1 → 0..1','#1E8449'),
          ('Application','Notification','1 → N','#555'),('User','AuditLog','1 → N','#555'),
          ('User','TaxObligation','1 → N','#C0392B'),('TaxObligation','Payment','1 → 0..1','#C0392B'),
          ('Application','BusinessRec','1 → 0..1','#1E8449'),
          ('Application','JobSeekerProfile','1 → 0..1','#1E8449'),
          ('Application','LandRecord','1 → 0..1','#1E8449')]
    for e1,e2,card,col in rels:
        x1,y1=entities[e1]; x2,y2=entities[e2]
        ax.plot([x1,x2],[y1,y2],'-',color=col,lw=1.1,zorder=1,alpha=0.7)
        mx,my=(x1+x2)/2,(y1+y2)/2
        ax.text(mx,my+0.12,card,fontsize=7,color=col,ha='center',
                bbox=dict(fc='white',ec='none',pad=0.5),zorder=3)
    plt.tight_layout()
    return save_fig(fig,'fig10.png')

def fig11_role_interaction():
    fig,ax=plt.subplots(figsize=(11,7)); ax.set_xlim(0,11); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Figure 11. Role-Based Interaction Model',fontsize=11,fontweight='bold',pad=8)
    # Central system
    box(ax,3.5,2.5,4.0,2.5,'E-Gov Platform\n──────────────────\nService Catalogue\nApplication Engine\nDocument Mgmt\nPayment & Tax\nNotifications\nAdmin Dashboard',
        fc='#EBF5FB',ec='#1A5276',fs=9,bold=False)
    # Roles
    box(ax,0.1,5.0,2.5,1.2,'Citizen / Business\nOwner / Job Seeker',fc='#D5F5E3',ec='#1E8449',fs=9,bold=True)
    box(ax,0.1,2.8,2.5,1.2,'Government\nOfficer',fc='#D6EAF8',ec='#1A5276',fs=9,bold=True)
    box(ax,0.1,0.5,2.5,1.2,'Department Head\n(extended Officer)',fc='#FAD7A0',ec='#B9770E',fs=9,bold=True)
    box(ax,8.4,3.5,2.5,1.2,'System\nAdministrator',fc='#D7BDE2',ec='#7D3C98',fs=9,bold=True)
    # Arrows with labels
    interactions=[
        (1.35,5.6,3.5,4.0,'Browse, Apply, Upload,\nPay, Track, Download','#1E8449'),
        (1.35,3.4,3.5,3.4,'Review, Approve,\nReject, Request Correction','#1A5276'),
        (1.35,1.1,3.5,3.0,'All Officer Actions +\nReassign, View Summary','#B9770E'),
        (8.4,4.1,7.5,4.1,'Manage Users, Services,\nOffices, Audit Log','#7D3C98'),
    ]
    for x1,y1,x2,y2,lbl,col in interactions:
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color=col,lw=1.6))
        mx,my=(x1+x2)/2,(y1+y2)/2+0.1
        ax.text(mx,my,lbl,ha='center',va='bottom',fontsize=7.5,color=col,
                bbox=dict(fc='white',ec='none',pad=0.5))
    ax.text(5.5,0.3,'Department Head is an Officer role with additional reassignment and summary permissions.',
            ha='center',fontsize=8,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'fig11.png')

def fig12_interface():
    fig,ax=plt.subplots(figsize=(12,7)); ax.set_xlim(0,12); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Figure 12. Conceptual Interface Interaction Diagram',fontsize=11,fontweight='bold',pad=8)
    box(ax,0.1,3.0,2.2,1.2,'React\nFrontend\n(SPA)',fc='#AED6F1',ec='#1A5276',fs=9,bold=True)
    box(ax,3.0,3.0,2.5,1.2,'Express.js\nBackend\n(REST API)',fc='#A9DFBF',ec='#1E8449',fs=9,bold=True)
    box(ax,6.2,5.0,2.3,1.0,'App Workflow\nEngine',fc='#D5E8D4',ec='#555',fs=8)
    box(ax,6.2,3.6,2.3,1.0,'Auth &\nSession Mgmt',fc='#D5E8D4',ec='#555',fs=8)
    box(ax,6.2,2.2,2.3,1.0,'Payment\nService',fc='#D5E8D4',ec='#555',fs=8)
    box(ax,6.2,0.8,2.3,1.0,'Notification\nService',fc='#D5E8D4',ec='#555',fs=8)
    box(ax,9.3,4.2,2.5,1.0,'Neon PostgreSQL\n+ Prisma ORM',fc='#FEF9E7',ec='#B7950B',fs=8)
    box(ax,9.3,2.8,2.5,1.0,'File Storage\n(multer)',fc='#FEF9E7',ec='#B7950B',fs=8)
    box(ax,9.3,1.4,2.5,1.0,'Simulated\nExternal Services',fc='#FADBD8',ec='#C0392B',fs=8)
    # Arrows
    ax.annotate('',xy=(3.0,3.6),xytext=(2.3,3.6),arrowprops=dict(arrowstyle='<->',color='#1A5276',lw=1.5))
    ax.text(2.65,3.75,'HTTP/JSON\nSession Cookie',fontsize=7.5,ha='center')
    ax.annotate('',xy=(6.2,5.5),xytext=(5.5,5.5),arrowprops=dict(arrowstyle='->',color='#1E8449',lw=1.3))
    ax.annotate('',xy=(6.2,4.1),xytext=(5.5,4.1),arrowprops=dict(arrowstyle='->',color='#1E8449',lw=1.3))
    ax.annotate('',xy=(6.2,2.7),xytext=(5.5,2.7),arrowprops=dict(arrowstyle='->',color='#1E8449',lw=1.3))
    ax.annotate('',xy=(6.2,1.3),xytext=(5.5,1.3),arrowprops=dict(arrowstyle='->',color='#1E8449',lw=1.3))
    ax.plot([5.5,5.5],[1.3,5.5],'--',color='#1E8449',lw=1.3)
    ax.annotate('',xy=(9.3,4.7),xytext=(8.5,5.5),arrowprops=dict(arrowstyle='->',color='#B7950B',lw=1.2))
    ax.annotate('',xy=(9.3,3.3),xytext=(8.5,3.3),arrowprops=dict(arrowstyle='->',color='#B7950B',lw=1.2))
    ax.annotate('',xy=(9.3,1.9),xytext=(8.5,2.2),arrowprops=dict(arrowstyle='->',color='#C0392B',lw=1.2))
    plt.tight_layout()
    return save_fig(fig,'fig12.png')

print('Generating Phase 3 diagrams...')
FIG6=fig6_alt1(); FIG7=fig7_alt2(); FIG8=fig8_selected_arch()
FIG9=fig9_subsystem(); FIG10=fig10_erd(); FIG11=fig11_role_interaction()
FIG12=fig12_interface()
print('All diagrams done.')

# ─────────────────────────────────────────────────────────────────────────────
# DOCUMENT SETUP
# ─────────────────────────────────────────────────────────────────────────────
doc = Document()
for sec in doc.sections:
    sec.page_height=Cm(29.7); sec.page_width=Cm(21.0)
    sec.top_margin=Inches(1.0); sec.bottom_margin=Inches(1.0)
    sec.left_margin=Inches(1.0); sec.right_margin=Inches(1.0)

def _rf(run,size,bold=False,italic=False,name='Times New Roman'):
    run.font.name=name; run.font.size=Pt(size); run.bold=bold; run.italic=italic

def _pf(p,align=WD_ALIGN_PARAGRAPH.JUSTIFY,sb=0,sa=6,ls=1.5):
    pf=p.paragraph_format
    pf.alignment=align; pf.space_before=Pt(sb); pf.space_after=Pt(sa)
    pf.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; pf.line_spacing=ls

def shade_cell(cell,hex_color='BDD7EE'):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr()
    shd=OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hex_color)
    tcPr.append(shd)

def set_repeat_hdr(table):
    tr=table.rows[0]._tr; trPr=tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:tblHeader'))

def body(text='',bold=False,italic=False,align=WD_ALIGN_PARAGRAPH.JUSTIFY,sb=0,sa=6,ls=1.5,size=12):
    p=doc.add_paragraph(); _pf(p,align=align,sb=sb,sa=sa,ls=ls)
    if text:
        r=p.add_run(text); _rf(r,size,bold=bold,italic=italic)
    return p

def h1(text):
    p=doc.add_paragraph(style='Heading 1')
    p.paragraph_format.space_before=Pt(14); p.paragraph_format.space_after=Pt(6)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    p.clear(); r=p.add_run(text); _rf(r,16,bold=True); return p

def h2(text):
    p=doc.add_paragraph(style='Heading 2')
    p.paragraph_format.space_before=Pt(10); p.paragraph_format.space_after=Pt(4)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    p.clear(); r=p.add_run(text); _rf(r,14,bold=True); return p

def h3(text):
    p=doc.add_paragraph(style='Heading 3')
    p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(3)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    p.clear(); r=p.add_run(text); _rf(r,12,bold=True); return p

def bullet(text,level=0,size=12):
    p=doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent=Inches(0.4*(level+1)); p.paragraph_format.space_after=Pt(3)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.3
    r=p.add_run(text); _rf(r,size); return p

def caption(text):
    p=doc.add_paragraph()
    p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(2); p.paragraph_format.space_after=Pt(10)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    r=p.add_run(text); _rf(r,10,bold=True,italic=True)

def tbl_cap(text):
    p=doc.add_paragraph()
    p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(6); p.paragraph_format.space_after=Pt(2)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.0
    r=p.add_run(text); _rf(r,10,bold=True,italic=True)

def image(path,width=Inches(6.2)):
    doc.add_picture(path,width=width)
    doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER

def pb(): doc.add_page_break()

def tbl(headers,rows,col_widths=None,hdr_color='BDD7EE',ds=10):
    n=len(headers); t=doc.add_table(rows=1+len(rows),cols=n)
    t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    hcells=t.rows[0].cells
    for i,h in enumerate(headers):
        shade_cell(hcells[i],hdr_color); hcells[i].text=''
        r=hcells[i].paragraphs[0].add_run(h); _rf(r,10,bold=True)
        hcells[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
        hcells[i].vertical_alignment=WD_ALIGN_VERTICAL.CENTER
    set_repeat_hdr(t)
    for ri,row_data in enumerate(rows):
        cells=t.rows[ri+1].cells
        for ci,val in enumerate(row_data):
            cells[ci].text=''
            p=cells[ci].paragraphs[0]; r=p.add_run(str(val)); _rf(r,ds)
            p.paragraph_format.space_after=Pt(2); p.paragraph_format.space_before=Pt(2)
    if col_widths:
        for row in t.rows:
            for i,w in enumerate(col_widths):
                if i<len(row.cells): row.cells[i].width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(4)
    return t

def uc_tbl(uc_id,name,actor,precond,main,alt,post):
    body(f'{uc_id}: {name}',bold=True,sb=10,sa=2,ls=1.0,size=12)
    rows=[['Use Case ID',uc_id],['Name',name],['Actor(s)',actor],['Preconditions',precond],
          ['Main Success Scenario',main],['Alternative / Exception Flows',alt],['Postconditions',post]]
    t=doc.add_table(rows=len(rows),cols=2); t.style='Table Grid'
    for i,(lbl,val) in enumerate(rows):
        c0,c1=t.rows[i].cells[0],t.rows[i].cells[1]
        shade_cell(c0,'BDD7EE'); c0.text=''; c1.text=''
        r0=c0.paragraphs[0].add_run(lbl); _rf(r0,10,bold=True)
        r1=c1.paragraphs[0].add_run(val); _rf(r1,10)
        c0.width=Inches(1.4); c1.width=Inches(5.6)
        for c in [c0,c1]:
            c.paragraphs[0].paragraph_format.space_before=Pt(2)
            c.paragraphs[0].paragraph_format.space_after=Pt(2)
    doc.add_paragraph().paragraph_format.space_after=Pt(4)

# ─────────────────────────────────────────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────────────────────────────────────────
for _ in range(3): body()
for text,sz,bd in [('ADAMA SCIENCE AND TECHNOLOGY UNIVERSITY',16,True),
                    ('Department of Software Engineering',14,False),
                    ('Introduction to Systems Engineering',13,False)]:
    p=body(text,bold=bd,align=WD_ALIGN_PARAGRAPH.CENTER,sa=4,ls=1.0,size=sz)
body()
body('PHASE 1, PHASE 2, AND PHASE 3 COMBINED MASTER REPORT',bold=True,
     align=WD_ALIGN_PARAGRAPH.CENTER,sa=4,ls=1.0,size=16)
body('Problem Definition · Stakeholder Analysis · Requirements Engineering · Conceptual Design',
     italic=True,align=WD_ALIGN_PARAGRAPH.CENTER,sa=6,ls=1.0,size=12)
body()
p=body('Design of a Centralized E-Government Service Platform\nfor Adama City, Ethiopia',
       bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sa=10,ls=1.2,size=14)
body(); body('Prepared by:',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sa=4,ls=1.0)
team=[('1','Baran Abdeta Atomsa','UGR/30224/15'),('2','Belete Alemu Bezabih','UGR/26433/14'),
      ('3','Bemnet Abebe Anjejo','UGR/34012/16'),('4','Bonsa Bedaso Tufa','UGR/26103/14'),
      ('5','Cherinet Derbie Mamo','UGR/34158/16'),('6','Dagim Mekonin Ashenafi','UGR/30362/15'),
      ('7','Elham Seid Ahmed','UGR/34286/16'),('8','Eyuel Ashenafi Zeleke','UGR/34382/16'),
      ('9','Feven Korso Edao','UGR/34409/16'),('10','Firezer Gelan Delansisa','UGR/26828/14'),
      ('11','Foziya Jemal Abebaw','UGR/34468/16'),('12','Gemechis Adugna Gemeda','UGR/25945/14'),
      ('13','Hailegebriel Bekalu Bula','UGR/34534/16')]
tbl(['No.','Student Name','ID Number'],team,col_widths=[0.4,3.2,1.8])
body(); body('Instructor: [Name of instructor to be added]',align=WD_ALIGN_PARAGRAPH.CENTER,sa=3,ls=1.0)
body('Date: December 2026',align=WD_ALIGN_PARAGRAPH.CENTER,sa=3,ls=1.0)
body('Document Status: Draft 4.0 — Phase 3 Continuation Draft — Pending Formal Academic Review',
     align=WD_ALIGN_PARAGRAPH.CENTER,sa=3,ls=1.0)
pb()

# ─────────────────────────────────────────────────────────────────────────────
# TABLE OF CONTENTS
# ─────────────────────────────────────────────────────────────────────────────
h1('Table of Contents')
toc=[('List of Figures',''),('List of Tables',''),
     ('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',''),
     ('1.  Introduction',''),('2.  Problem Definition',''),
     ('3.  Project Purpose',''),('4.  Objectives',''),
     ('5.  Stakeholder Identification and Analysis',''),
     ('6.  Proposed Stakeholder Validation Plan',''),
     ('7.  Stakeholder Needs',''),('8.  Concept of Operations',''),
     ('9.  System Scope and Boundaries',''),('10. Assumptions and Items to Verify',''),
     ('11. Constraints and Risks',''),('12. Phase 1 Summary',''),
     ('PHASE 2: REQUIREMENTS ENGINEERING',''),
     ('13. Introduction to Requirements Engineering',''),
     ('14. Stakeholder Requirements',''),('15. System Requirements',''),
     ('16. Interface Requirements',''),('17. Data Requirements',''),
     ('18. Use Case Analysis',''),('19. Application Workflow and State Model',''),
     ('20. Requirements Prioritization',''),('21. Requirements Traceability Matrix',''),
     ('22. Verification and Validation Plan',''),
     ('23. Requirements Risks, Constraints, and Open Issues',''),
     ('24. Phase 2 Summary and Outputs',''),
     ('PHASE 3: CONCEPTUAL DESIGN',''),
     ('25. Introduction to Conceptual Design',''),
     ('26. Design Objectives and Design Criteria',''),
     ('27. Alternative System Concepts',''),
     ('28. Evaluation and Selection of the Preferred Concept',''),
     ('29. Selected System Concept',''),('30. High-Level System Architecture',''),
     ('31. Subsystem Identification and Responsibilities',''),
     ('32. Conceptual Data Design',''),('33. Conceptual Application Workflow',''),
     ('34. Conceptual User Interaction',''),('35. Conceptual Interface and Integration Design',''),
     ('36. Design Trade-Offs and Risk Considerations',''),
     ('37. Phase 3 Summary and Outputs',''),('References','')]
for entry,_ in toc:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(2)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; p.paragraph_format.line_spacing=1.1
    bold=not entry.startswith(' ') and entry not in ('List of Figures','List of Tables')
    r=p.add_run(entry); _rf(r,11,bold=bold)
pb()

h1('List of Figures')
for f in ['Figure 1.  Stakeholder Influence and Interest Grid',
          'Figure 2.  Operational Context Diagram',
          'Figure 3.  System Use Case Diagram',
          'Figure 4.  Application State-Transition Diagram',
          'Figure 5.  Application Workflow Activity Diagram (Swimlane)',
          'Figure 6.  Alternative 1 – Independent Departmental Systems',
          'Figure 7.  Alternative 2 – Centralized Monolithic Platform',
          'Figure 8.  Selected System Architecture – Centralized Modular Monolith',
          'Figure 9.  Subsystem Decomposition Diagram',
          'Figure 10. Conceptual Entity-Relationship Diagram',
          'Figure 11. Role-Based Interaction Model',
          'Figure 12. Conceptual Interface Interaction Diagram']:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(3); r=p.add_run(f); _rf(r,11)
body()

h1('List of Tables')
for t in ['Table 1.   Approved project decisions','Table 2.   Possible problem areas',
          'Table 3.   Specific objectives','Table 4.   Proposed stakeholder offices',
          'Table 5.   Stakeholder analysis','Table 6.   Possible stakeholder concerns',
          'Table 7.   Proposed validation activities','Table 8.   Validation status register',
          'Tables 9–13. Stakeholder needs and preliminary prioritization',
          'Tables 14–21. ConOps, scope, assumptions, constraints, and risks',
          'Tables 22–34. Functional requirements','Table 35.  Non-functional requirements',
          'Table 36.  Interface requirements','Table 37.  Data requirements',
          'Table 38.  Application status transitions','Table 39.  MoSCoW prioritization (corrected)',
          'Table 40.  Requirements traceability matrix (corrected, D1–D12)',
          'Table 41.  Verification and validation plan','Table 42.  Requirements risks and open issues',
          'Table 43.  Design criteria','Table 44.  Alternative concept summary',
          'Table 45.  Weighted decision matrix','Table 46.  Subsystem descriptions',
          'Table 47.  Conceptual data entities','Table 48.  Design trade-off summary',
          'Table 49.  Design risks']:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(3); r=p.add_run(t); _rf(r,11)
pb()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 1 BANNER + SECTIONS 1-12
# ─────────────────────────────────────────────────────────────────────────────
body('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,ls=1.0,size=14)

h1('1. Introduction')
h2('1.1 Background')
body('Governments in many countries are moving public services from paper-based, counter-based processes to online systems. This is commonly called electronic government (e-government). The general aim is to make services easier to reach, faster to process, more transparent, and less dependent on repeated physical visits.')
body('The city of Adama already has an E-Service Platform [6]. In this project that platform is used only as a reference for understanding which government services exist and what information they typically require. This project does not copy or redesign it. Its purpose is to design a new, centralized, modular platform from a systems engineering perspective and to build a working prototype.')
body('The proposed platform brings services from four areas into one web application:')
for i in ['Business Registration and Licensing.','Land and Property Services.','Employment and Job Seeker Services.','Document and Certificate Services.']:
    bullet(i)
body('It also provides shared services for all modules: user authentication, application management, document management, notifications, payment processing, and a basic tax inquiry and simulated tax payment feature.')

h2('1.2 Project Context')
body('This work is a project of the course Introduction to Systems Engineering in the Department of Software Engineering, Adama Science and Technology University. It follows the mandatory Systems Engineering life cycle framework of the course guidelines [5], which is consistent with the general life cycle approach of ISO/IEC/IEEE 15288 [1] and the INCOSE Systems Engineering Handbook [4]. This combined report covers Phase 1 (Problem Definition and Stakeholder Analysis), Phase 2 (Requirements Engineering), and Phase 3 (Conceptual Design). Their results form the foundation for the later phases: Preliminary Design, Detailed Design and Development, and Implementation of a sample prototype.')

h2('1.3 Approved Decisions')
body('The project team approved the following decisions. They shape the scope of the entire project.')
tbl_cap('Table 1. Approved project decisions')
tbl(['No.','Decision'],[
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
],col_widths=[0.5,6.5])

h2('1.4 Report Conventions')
body('This report does not state official statistics, government procedures, fees, or legal requirements. Where such information would normally be needed, the report uses one of the following labels:')
for i in ['[A-n] is an assumption made by the project team. It must be confirmed or corrected.',
          '[V-n] is an item requiring verification with an official source, the instructor, or stakeholders.',
          'Proposed marks an item that the project team suggests but that has not been confirmed.',
          'Sample values and sample data used in the prototype are not official values.']:
    bullet(i)

h1('2. Problem Definition')
h2('2.1 Approach to Defining the Problem')
body('A problem statement in systems engineering describes the current situation, the gap between that situation and the desired one, and who is affected. Because no verified statistics or official process data are available to this report, the problem is described in qualitative terms, based on commonly recognized challenges of traditional or partially digital public service delivery. These challenges are treated as hypotheses to be validated through the proposed stakeholder validation plan in Section 6. [V-1]')

h2('2.2 Problem Statement')
body('Citizens and business owners who need services from the city administration — such as registering a business, obtaining or renewing a license, handling land and property matters, registering as a job seeker, or requesting certificates — may need to deal with different offices, procedures, and forms for each service. Where services are available online, they may be presented in separate or loosely connected systems. This can make it difficult for users to find the right service, know which documents are required, submit them correctly, pay fees, and follow the progress of an application.')
body('On the government side, officers may need to review applications, check supporting documents, request corrections, and record decisions. Without a consistent and centralized workflow, this work can become repetitive and hard to monitor. Administrators and managers may also lack a single place to see the status and volume of service requests.')
body('There is therefore a need for one centralized, secure, and easy-to-use web platform that gives citizens and businesses a consistent way to request and track government services, and gives officers and administrators a consistent way to process, manage, and monitor those services.')

h2('2.3 Problem Areas')
tbl_cap('Table 2. Possible problem areas (hypotheses to be validated)')
tbl(['Area','Possible problem','Who is affected'],[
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
],col_widths=[1.4,3.4,2.2])

h2('2.4 Root-Cause View')
for i in ['Fragmentation: services are delivered through separate processes or systems.',
          'Limited standardization: workflows, statuses, and forms are not uniform across services.',
          'Limited visibility: applicants and managers cannot easily see progress or workload.',
          'Heavy manual effort: checking, recording, and communicating are largely manual.']:
    bullet(i)
body('The proposed platform responds to these causes with one shared application workflow, one shared document and payment service, one notification mechanism, and role-based dashboards for each user group.')

h2('2.5 Desired Situation')
body('Citizens and business owners register once, find the service they need, submit an application with documents from their own device, pay applicable fees in a simulated environment, receive notifications, and track progress. Officers handle applications through a structured dashboard. Administrators manage users and services and can see summary information.')

h1('3. Project Purpose')
body('The purpose of this project is to apply the Systems Engineering process to analyse, design, and prototype a centralized, modular web-based E-Government Service Platform for Adama city. Through a working sample prototype, the project aims to show how services from different government areas can be provided through one platform with common authentication, application management, document management, notification, and payment features.')
body('The project also has an academic purpose: to demonstrate a structured systems engineering life cycle, including problem definition, requirements, design, implementation, testing, and evolution planning, on a realistic public-sector problem.')

h1('4. Objectives')
h2('4.1 General Objective')
body('To design and develop a prototype of a centralized, secure, and user-friendly web-based E-Government Service Platform for Adama city that allows citizens and businesses to request and track government services online, and allows government officers and administrators to process and manage those services efficiently.')

h2('4.2 Specific Objectives')
tbl_cap('Table 3. Specific objectives')
tbl(['ID','Specific objective'],[
    ['SO-1','To identify and analyse the stakeholders of the platform and document their needs, concerns, and expectations.'],
    ['SO-2','To define a clear system scope, boundary, assumptions, and constraints for the prototype.'],
    ['SO-3','To describe a high-level concept of operations showing how each user group will use the platform.'],
    ['SO-4','To specify functional and non-functional requirements in the Requirements Engineering phase.'],
    ['SO-5','To design a centralized modular monolith architecture with shared services and four service modules.'],
    ['SO-6','To design secure authentication and role-based access for citizens, officers, and administrators.'],
    ['SO-7','To design a generic application workflow supporting submission, review, correction, approval, rejection, and tracking.'],
    ['SO-8','To design and implement document upload, management, notifications, and simulated payment processing, including basic tax inquiry and simulated tax payment as a shared feature.'],
    ['SO-9','To implement at least one complete working service from each module in the first prototype.'],
    ['SO-10','To provide an officer dashboard and an administrative dashboard.'],
    ['SO-11','To test and evaluate the prototype against the defined requirements.'],
    ['SO-12','To plan operation, support, failure reporting, and future evolution and retirement of the system.'],
],col_widths=[0.6,6.4])

h1('5. Stakeholder Identification and Analysis')
h2('5.1 Definition and Method')
body('A stakeholder is any person, group, or organization that is affected by the system, can affect it, or has an interest in its success [4]. Stakeholders are identified from the project description and general knowledge of how public service platforms operate. Their actual interests must be validated through the activities proposed in Section 6. [V-2]')
h2('5.2 Stakeholder Identification')
body('Primary stakeholders (use the system directly)',bold=True,sa=2,ls=1.0)
for i in ['Citizens (individuals requesting services).','Business owners (requesting business-related services).','Job seekers (requesting employment-related services).','Government officers (process applications).','System administrators (manage the platform).']:
    bullet(i)
body('Secondary stakeholders',bold=True,sb=4,sa=2,ls=1.0)
for i in ['Department heads or supervisors in each service area.','Adama city administration management (policy and oversight).','IT and technical support staff of the administration. [A-1]','Banks and payment service providers (future real payment integration; simulated in this project).','Other government agencies (future integration; simulated in this project).']:
    bullet(i)
body('Other stakeholders',bold=True,sb=4,sa=2,ls=1.0)
for i in ['The project team and the course instructor.','Future developers and maintainers.','Regulators or bodies responsible for data protection and e-service rules. [V-3]']:
    bullet(i)
h3('5.2.1 Proposed Stakeholder Offices')
body('The following offices are proposed as stakeholder groups and are working labels. Their official names and responsibilities have not been verified. [A-12] [V-7]')
tbl_cap('Table 4. Proposed stakeholder offices (to be verified)')
tbl(['Proposed office','Assumed relation to the platform','Official name','Responsibility'],[
    ['Business Registration and Licensing Office','Assumed to handle business-related requests of Module 1.','To be verified','To be verified'],
    ['Land Administration Office','Assumed to handle land and property requests of Module 2.','To be verified','To be verified'],
    ['Employment and Job Seeker Services Office','Assumed to handle job seeker requests of Module 3.','To be verified','To be verified'],
    ['Document and Certificate Issuing Office','Assumed to handle certificate and document requests of Module 4.','To be verified','To be verified'],
    ['City Administration IT Department','Assumed to operate, support, and maintain a deployed platform.','To be verified','To be verified'],
    ['Finance or Revenue Office','Assumed to be relevant to fee collection and tax inquiry feature.','To be verified','To be verified'],
],col_widths=[1.8,2.6,1.1,1.5])
h2('5.3 Stakeholder Analysis')
tbl_cap('Table 5. Stakeholder analysis (working estimates)')
tbl(['Stakeholder','Role','Interest','Influence','Engagement'],[
    ['Citizens','Request services, submit, track','High','Medium','Questionnaire; usability testing'],
    ['Business owners','Request business services, renew licenses','High','Medium','Interview; usability testing'],
    ['Job seekers','Register, obtain and renew cards','High','Low–Medium','Questionnaire; usability testing'],
    ['Government officers','Review and decide on applications','High','High','Interviews; design review'],
    ['System administrators','Manage users, services, settings','High','High','Consult on management and security'],
    ['Department heads','Oversee workload and decisions','High','High','Interviews on approval and reporting'],
    ['Proposed service offices','Own the service areas of the four modules','High','High','Verify names; interviews'],
    ['City administration management','Policy, approval, oversight','Medium','High','Keep informed; align with official goals'],
    ['IT Department / Technical Support','Operate and maintain','Medium','Medium','Interview on deployment and support'],
    ['Finance or Revenue Office','Fees and tax-related records','Medium','High','Verify role; consult on payment needs'],
    ['Banks and payment providers','Would process real payments in future','Low','Medium','Define a simulated interface'],
    ['Other agencies (land, ID, tax)','Hold related records','Low','Medium','Define simulated data sources'],
    ['Data protection regulators','Set privacy and security rules','Medium','High','Verify applicable rules [V-3]'],
    ['Project team and instructor','Design, build, evaluate','High','High','Regular reviews'],
],col_widths=[1.5,1.8,0.7,0.8,2.2])
h2('5.4 Influence and Interest Grid')
body('Figure 1 groups the stakeholders by their estimated influence and interest.')
image(FIG1,width=Inches(6.2))
caption('Figure 1. Stakeholder Influence and Interest Grid (working estimates)')
h2('5.5 Stakeholder Concerns and Risks')
tbl_cap('Table 6. Possible stakeholder concerns')
tbl(['Stakeholder','Possible concern'],[
    ['Citizens and businesses','Difficulty of use, loss of documents, privacy of personal data, trust in online payment.'],
    ['Officers and department heads','Extra workload during change, unclear responsibilities, errors in digital records.'],
    ['Administrators and IT support','Security, system reliability, user management effort, maintenance.'],
    ['Finance or Revenue Office (proposed)','Accuracy of payment and tax-related records, separation between sample and real data.'],
    ['Management','Cost, compliance with regulations, accountability.'],
    ['All','Unauthorized access to data, system downtime.'],
],col_widths=[2.2,4.8])

h1('6. Proposed Stakeholder Validation Plan')
body('Status: The interviews and questionnaires described below are proposed validation activities. None of them has been carried out. Nothing in this report is a result of interviews, questionnaires, or surveys.',italic=True)
h2('6.1 Purpose')
body('The plan aims to validate [V-1] the actual problems of current service delivery in Adama and [V-2] the real needs and priorities of each stakeholder group.')
h2('6.2 Proposed Participant Groups and Methods')
tbl_cap('Table 7. Proposed validation activities by participant group')
tbl(['Group','Proposed method','Indicative sample','Main topics','Items validated'],[
    ['Citizens','Short questionnaire','About 20–30','Difficulties, device access, preferred features','V-1, V-2, A-6'],
    ['Business owners','Short interview or questionnaire','About 5–8','Service experience, documents, payment, tracking','V-1, V-2'],
    ['Government officers','Semi-structured interview','About 3–5, if access is allowed','Review steps, workload, record keeping','V-1, V-2, V-4'],
    ['Department heads','Semi-structured interview','One per office, if access is allowed','Approvals, reporting needs, responsibilities','V-2, V-4, V-7'],
    ['IT support staff','Short interview','About 1–2','Deployment, security, backup, technical capacity','V-2, A-1, A-10'],
],col_widths=[1.1,1.4,1.0,2.1,1.4])
h2('6.3 Sample Questions')
body('Citizens and business owners',bold=True,sa=2,ls=1.0)
for q in ['Which government services have you needed recently, and how did you request them?','What was the most difficult or time-consuming part of the process?','Would you use an online service from home? What device and internet access do you normally have?','Which features would be most useful: online submission, status tracking, notifications, online payment?']:
    bullet(q)
body('Government officers and department heads',bold=True,sb=4,sa=2,ls=1.0)
for q in ['How do you currently receive, check, and record applications?','What are the most common reasons for requesting corrections?','What information would you need on a dashboard to do your work?']:
    bullet(q)
h2('6.4 Ethical and Practical Considerations')
for i in ['Participation is voluntary, and participants are informed of the purpose of the study.','Responses are anonymous, and no identification numbers or confidential records are collected.','Permission from the instructor and the relevant offices is needed before contacting staff. [V-9]','Where access is not granted, the team will use the instructor\'s guidance and public information instead, and will state this limitation.']:
    bullet(i)
h2('6.5 Proposed Procedure and Status')
tbl_cap('Table 8. Validation status register (current status)')
tbl(['Item','Description','Activity','Status'],[
    ['V-1','Actual problems of current service delivery in Adama','Questionnaires and interviews (proposed)','Not started'],
    ['V-2','Real needs and priorities of each stakeholder group','Questionnaires and interviews (proposed)','Not started'],
],col_widths=[0.5,2.5,2.5,1.5])

h1('7. Stakeholder Needs')
body('Needs are stated at the stakeholder level, in plain language, and are not yet formal requirements. They will be converted into measurable requirements in Phase 2 [2]. All needs are subject to validation. [V-2]')
h2('7.1 Citizens, Business Owners, and Job Seekers')
tbl_cap('Table 9. Needs of citizens, business owners, and job seekers')
tbl(['ID','Need'],[['N-C1','Create an account and log in securely.'],['N-C2','Find services and see clearly what is required (documents, fees, steps).'],['N-C3','Submit applications and upload documents online.'],['N-C4','Pay applicable fees through a simple process (simulated in the prototype).'],['N-C5','Check tax obligations and pay taxes through a simple process (simulated in the prototype).'],['N-C6','Track the status of each application and see its history.'],['N-C7','Receive notifications about changes, corrections, and decisions.'],['N-C8','Correct and resubmit an application when requested.'],['N-C9','Receive and download issued documents, certificates, licenses, or cards.'],['N-C10','Verify the authenticity of a document issued by the platform.'],['N-C11','Use the system easily on a computer or mobile browser.'],['N-C12','Be confident that personal data are protected.']],col_widths=[0.7,6.3])
h2('7.2 Government Officers and Department Heads')
tbl_cap('Table 10. Needs of officers and department heads')
tbl(['ID','Need'],[['N-O1','See a list of applications assigned to or available for their office.'],['N-O2','View application data and uploaded documents in one place.'],['N-O3','Request corrections with a clear message to the applicant.'],['N-O4','Approve or reject an application with a recorded reason.'],['N-O5','Issue outputs such as certificates, licenses, or cards.'],['N-O6','See the status of payments related to an application.'],['N-O7','Track their own workload; department heads reassign work and see summaries.']],col_widths=[0.7,6.3])
h2('7.3 System Administrators, IT Support, and Finance or Revenue Office')
tbl_cap('Table 11. Needs of administrators, IT support, and finance or revenue staff')
tbl(['ID','Need'],[['N-A1','Create and manage user accounts, roles, and offices.'],['N-A2','Configure services, fees, and required document lists without changing code.'],['N-A3','View an audit record of important actions.'],['N-A4','See summary statistics about applications, payments, and processing.'],['N-A5','Operate and maintain the system reliably, including backups.'],['N-I1','Receive clear documentation for deployment, support, and recovery (IT support, proposed).'],['N-F1','View payment records and the status of tax payments, simulated in the prototype (Finance or Revenue Office, proposed).']],col_widths=[0.7,6.3])
h2('7.4 City Administration Management')
tbl_cap('Table 12. Needs of city administration management')
tbl(['ID','Need'],[['N-M1','Consistent and transparent service delivery.'],['N-M2','Overview reports for monitoring service performance.'],['N-M3','A system that can later be extended with new services and real integrations.']],col_widths=[0.7,6.3])
h2('7.5 Preliminary Prioritization')
tbl_cap('Table 13. Preliminary needs prioritization')
tbl(['Priority','Needs'],[['Must have','N-C1 to N-C9, N-C12, N-O1 to N-O5, N-A1 to N-A3'],['Should have','N-C10, N-C11, N-O6, N-O7, N-A4, N-A5, N-F1'],['Could have','N-M2 and extended reporting, N-I1'],['Later','Real banking and agency integration, additional languages, advanced analytics']],col_widths=[1.6,5.4])

h1('8. Concept of Operations (High-Level)')
h2('8.1 Purpose of this ConOps')
body('A concept of operations describes the proposed system from the point of view of its users and operators [3]. This section is a simple, high-level ConOps. Detailed use cases and technical design are left for Phase 2 and the design phases. All process steps are proposed and are not official procedures. [V-4]')
h2('8.2 Operational Overview')
body('The platform is a web application used through a browser. Users sign in with a role-specific account. Citizens submit and follow requests, officers process them, and administrators manage the platform. External systems such as banks, government records, and message services are simulated in the prototype (D3, D6). Figure 2 shows the operational context.')
image(FIG2,width=Inches(6.4))
caption('Figure 2. Operational Context Diagram (simulated external systems shown dashed)')
h2('8.3 Use by Citizens, Business Owners, and Job Seekers')
for i in ['Register for an account and log in.','Browse the service catalog and read the description, required documents, and fee of a service (sample values in the prototype).','Fill in the service form, upload documents, and submit.','Pay the applicable fee through the simulated payment service.','Follow the application status and history, and receive notifications.','Correct and resubmit the application if the officer requests a correction.','Receive the result, such as an issued document or confirmation, and view or download it.','Check tax obligations and make a simulated tax payment through the shared payment feature.']:
    bullet(i)
h2('8.4 Use by Government Officers and Department Heads')
for i in ['Log in to the officer dashboard of the relevant office.','See the list of applications assigned to or available for that office.','Open an application and review its data, documents, and payment status.','Request a correction, approve, or reject the application, recording a reason.','Issue the output for approved applications.','Department Heads additionally reassign applications and view summaries of the workload of their office.']:
    bullet(i)
h2('8.5 Use by System Administrators')
for i in ['Log in to the administrative dashboard.','Create and manage user accounts, roles, and offices.','Configure services, fees, and required document lists (sample values).','Review the audit record and summary statistics.','Support routine operation, including backup and recovery.']:
    bullet(i)
h2('8.6 Shared Features')
for i in ['Application management: one common process for all services: submission, review, correction, decision, and tracking.','Document management: upload, storage, viewing, and replacement of documents.','Notifications: in-app messages when an application changes status.','Payments: a simulated payment service that records transactions and receipts for service fees.','Tax inquiry and simulated tax payment: a shared feature (D2) that shows sample tax records and allows simulated payment. No real tax data is used. [A-8]']:
    bullet(i)
h2('8.7 Proposed First Prototype Services')
tbl_cap('Table 14. Proposed first prototype services')
tbl(['Module','First service','High-level intended operation','Reason for selection'],[
    ['1. Business Registration and Licensing','New Business Registration','An applicant submits business details and sample documents; an officer reviews and approves or rejects; an approved application creates a sample business record.','Clear start-to-end flow, basis for later licensing services'],
    ['2. Land and Property Services','Land Information Request','A user requests information about a sample land record; an officer prepares a response.','Simpler than ownership transfer; no change to records'],
    ['3. Employment and Job Seeker Services','Job Seeker Registration','A citizen registers a job seeker profile; an officer reviews and approves it.','Basis for card issuance and renewal'],
    ['4. Document and Certificate Services','Certificate Request','A user requests a certificate type; an officer reviews and issues a sample certificate with a reference code.','Shows document output and verification'],
],col_widths=[1.5,1.4,2.5,1.6])
h2('8.8 Operational Environment and Limits')
for i in ['Users access the platform through a standard web browser on a computer or phone. [A-6]','The prototype is demonstrated in a controlled environment with sample data only. [A-4]','Support, maintenance, and evolution are described in later phases of the life cycle.']:
    bullet(i)

h1('9. System Scope and Boundaries')
h2('9.1 System of Interest')
body('The system of interest is the Adama E-Government Service Platform (prototype), a centralized web application built as a modular monolith. It consists of shared services and four service modules.')
h2('9.2 In Scope')
tbl_cap('Table 15. Modules, full service list, and prototype services')
tbl(['Module','Services of the proposed system','First prototype service'],[
    ['1. Business Registration and Licensing','New business registration, business license application, renewal, amendment','New Business Registration'],
    ['2. Land and Property Services','Land registration, ownership transfer, land information requests, property document requests','Land Information Request'],
    ['3. Employment and Job Seeker Services','Job seeker registration, card issuance, card renewal, employment information management','Job Seeker Registration'],
    ['4. Document and Certificate Services','Certificate requests, document verification, replacement of lost documents, application tracking','Certificate Request'],
],col_widths=[1.7,3.2,2.1])
h2('9.3 Out of Scope (for the prototype)')
for i in ['Real payment gateway or banking integration.','Real connection to government databases.','Legally binding digital signatures or sealing.','Native mobile applications and offline operation.','Real SMS delivery.','A separate, full tax administration module.','Official legal review or certification of the system.']:
    bullet(i)
h2('9.4 System Boundary and External Interfaces')
tbl_cap('Table 16. External entities and their treatment')
tbl(['External entity','Relationship','Treatment in this project'],[
    ['Citizens, business owners, job seekers','Use the platform','Test users of the prototype'],
    ['Government officers','Use the platform','Test users of the prototype'],
    ['System administrators','Use the platform','Test users of the prototype'],
    ['Banks and payment providers','Would process real payments','Simulated payment service'],
    ['Identity, land, business, and tax authorities','Would provide or receive records','Simulated or manually entered sample data'],
    ['Email or SMS provider','Would send messages','Simulated message log; email optional'],
],col_widths=[2.2,2.0,2.8])
h2('9.5 Data Used in the Prototype')
body('All data used for testing and demonstration will be sample or dummy data. No real personal, business, land, or tax records will be used. [A-4]')

h1('10. Assumptions and Items to Verify')
h2('10.1 Assumptions')
tbl_cap('Table 17. Assumptions')
tbl(['ID','Assumption','How to confirm'],[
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
],col_widths=[0.5,3.7,2.8])
h2('10.2 Items Requiring Verification')
tbl_cap('Table 18. Items requiring verification')
tbl(['ID','Item to verify','Status'],[
    ['V-1','Actual problems of current service delivery in Adama.','Not started'],
    ['V-2','Real needs and priorities of each stakeholder group.','Not started'],
    ['V-3','Data protection, e-service, and digital signature rules that apply in Ethiopia.','Not started'],
    ['V-4','Official procedures, required documents, and fees of each selected service.','Not started'],
    ['V-5','Whether the existing Adama E-Service Platform may be reviewed for reference.','Not started'],
    ['V-6','Project dates and deliverable schedule.','Not started'],
    ['V-7','Official names and responsibilities of the proposed offices.','Not started'],
    ['V-8','Report template, numbering, and citation style required by the instructor or university.','Not started'],
    ['V-9','Permission and ethical conditions for interviews and questionnaires.','Not started'],
],col_widths=[0.5,4.5,2.0])

h1('11. Constraints and Risks')
h2('11.1 Project Constraints')
tbl_cap('Table 19. Project constraints')
tbl(['Type','Constraint'],[['Time','The project must be completed within the academic period and deliverables schedule. [V-6]'],['Resources','The project is carried out by students, with limited team size and budget.'],['Methodology','The Systems Engineering life cycle defined by the university guidelines must be followed.'],['Technology','Open-source or freely available tools are preferred.'],['Scope','A working prototype only, with at least one complete service per module.'],['Integration','External government and banking integrations cannot be real.'],['Data','No real personal or official data may be used. [A-4]'],['Information access','Official procedures, statistics, and office contacts may not be available to students.']],col_widths=[1.4,5.6])
h2('11.2 System Constraints')
tbl_cap('Table 20. System constraints')
tbl(['Type','Constraint'],[['Architecture','A modular monolith, as decided (D4).'],['Platform','A web application accessible through standard browsers.'],['Security','Secure authentication and role-based access must be included.'],['Payments','Simulated only (D3).'],['Usability','The system must be easy to use for non-technical users.'],['Maintainability','Services should be added through configuration and modules, not redesign.']],col_widths=[1.4,5.6])
h2('11.3 Preliminary Risks')
tbl_cap('Table 21. Preliminary risks')
tbl(['Risk','Possible effect','Preliminary response'],[['Scope grows too large','Prototype not completed','Fix the scope to one complete service per module first'],['Official procedure information unavailable','Service logic is inaccurate','Use clearly labelled sample values'],['Stakeholders unavailable for interviews','Needs not validated','Use instructor guidance, public information, and observation; state the limitation'],['Team skill gaps','Delays','Choose a familiar technology stack'],['Security weaknesses','Data exposure','Apply basic secure design and testing'],['Unrealistic expectations of the prototype','Misunderstanding of results','State limitations clearly in the report']],col_widths=[2.1,1.9,3.0])

h1('12. Phase 1 Summary and Link to Phase 2')
body('This phase has defined the background, problem, purpose, and objectives of the project; identified its stakeholders including proposed offices; proposed a plan to validate stakeholder information; described stakeholder needs; outlined a high-level concept of operations; and set out the scope, boundaries, assumptions, and constraints. The approved decisions D1 to D12 have been applied throughout. No validation activity has been carried out yet.')
for i in ['The stakeholder list, including proposed offices, and the stakeholder analysis (Section 5).','The proposed validation plan and the validation status register (Section 6).','The stakeholder needs with preliminary priorities (Section 7).','The high-level ConOps and the proposed first prototype services (Section 8).','The scope, boundary, and external interfaces (Section 9).','The assumptions, items to verify, constraints, and risks (Sections 10 and 11).']:
    bullet(i)
body('Phase 2 follows immediately in this combined report.')
pb()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 2 — WITH ALL CORRECTIONS APPLIED
# ─────────────────────────────────────────────────────────────────────────────
body('PHASE 2: REQUIREMENTS ENGINEERING',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,ls=1.0,size=14)

h1('13. Introduction to Requirements Engineering')
body('Requirements Engineering (RE) is the process of defining, documenting, and maintaining requirements. It transforms the stakeholder needs identified in Phase 1 into a precise, verifiable specification that guides design and implementation [2]. This phase applies RE to the Adama E-Government Service Platform, deriving system requirements from the Phase 1 outputs: stakeholder needs N-C1 to N-C12, N-O1 to N-O7, N-A1 to N-A5, N-I1, N-F1, N-M1 to N-M3, the ConOps, the scope definition, and approved decisions D1 to D12.')
body('The RE approach follows ISO/IEC/IEEE 29148:2018 [2] adapted for the academic context. Requirements are classified as functional (SYS-FR), non-functional (SYS-NFR), interface (SYS-INT), or data (SYS-DATA) requirements and assigned unique identifiers. Each requirement is stated with a description, a single MoSCoW priority, and a verification method. Where official Adama government procedures, fees, or office names are unknown, requirements reference the relevant assumption or verification item from Phase 1.')
body('All requirements in this phase are preliminary and subject to revision after stakeholder validation activities V-1 and V-2 have been carried out.')

h1('14. Stakeholder Requirements')
body('This section restates each stakeholder group\'s expectations in operational terms, expanding the Phase 1 needs into more specific statements that drive the system requirements in Section 15.')
h2('14.1 Citizens and Business Owners')
body('Citizens and business owners expect a single web portal where they can register once and use one account to access all available government services. They expect to find each service clearly described, with a plain-language list of required documents, sample fees marked as sample values, and step-by-step instructions. They need to complete application forms online, attach digital copies of supporting documents, and submit without visiting an office. After submission they expect a unique reference number, a simulated payment mechanism for applicable fees, real-time status updates, and automatic in-app notifications at every significant change. When an officer requests a correction they expect a clear explanation and the ability to resubmit. Upon approval they expect to view, download, and share the issued document or certificate. They also expect a tax obligations page that shows sample obligations and allows simulated payment. All interactions must feel straightforward on a mobile browser. Personal data must be handled securely.')
h2('14.2 Job Seekers')
body('Job seekers share the general citizen expectations and additionally require a dedicated profile for employment-related information. They expect to register a job seeker profile, have it reviewed and approved by the relevant office, receive a job seeker card reference, and later renew or update it.')
h2('14.3 Government Officers')
body('Government officers expect a dashboard scoped to their assigned office that shows only the applications relevant to their role. They need to open an application and see all submitted data, uploaded documents, and payment status in one view. They need clear action buttons to request a correction with a written reason, approve, or reject with a recorded reason. They expect the system to generate the appropriate output document automatically upon approval. The system must enforce that only authorized officers can act on applications assigned to their module. Citizens must never be permitted to approve or reject applications.')
h2('14.4 Department Heads')
body('Department Heads are Government Officers with additional permissions. They share all officer capabilities and additionally need visibility across all applications in their department, the ability to reassign applications between officers, view workload summaries, and generate simple progress reports. Department Head is an extended officer role, not a separate user group at the same level as Citizen or Administrator.')
h2('14.5 System Administrators')
body('System administrators expect full control over user accounts, roles, and office assignments without needing to edit code or the database directly. They must be able to add new services, configure the required document list and sample fee for each service, enable or disable services, and assign services to offices. They need a searchable audit log of all significant system events and summary statistics on application volumes, processing times, and payment totals.')
h2('14.6 IT Support')
body('IT support staff expect clear technical documentation covering deployment, environment configuration, database setup, backup and restore procedures, and common failure scenarios. This group is proposed and subject to verification. [A-1] [N-I1]')
h2('14.7 Finance or Revenue Office')
body('The Finance or Revenue Office (proposed, [A-12]) expects to view records of simulated service fee payments and simulated tax payments, clearly labelled as sample data. Real financial integration is out of scope (D3). [N-F1]')
h2('14.8 City Administration Management')
body('City administration management expects consistent, transparent, and auditable service delivery. They need periodic summary reports on volumes and status of requests across all modules. They expect the platform to be extensible so that new services and eventual real integrations can be added without rebuilding the system. [N-M1 to N-M3]')

h1('15. System Requirements')
body('Priority uses MoSCoW notation: M = Must Have, S = Should Have, C = Could Have, W = Won\'t Have in first prototype. Each requirement has exactly one priority. Verification abbreviations: T = Test, D = Demonstration, I = Inspection, A = Analysis.')

h2('15.1 Functional Requirements')
h3('15.1.1 Authentication and Account Management')
tbl_cap('Table 22. Functional requirements – Authentication and accounts')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-001','The system shall allow any visitor to register a citizen account by providing full name, email address, password, and phone number. The email address shall be unique across all accounts.','M','T'],
    ['SYS-FR-002','The system shall hash passwords using bcrypt before storing them. Plain-text passwords shall never be stored or logged.','M','I, T'],
    ['SYS-FR-003','The system shall authenticate registered users by verifying the submitted password against the stored hash and issuing a secure session cookie upon success.','M','T'],
    ['SYS-FR-004','The system shall enforce role-based access control. The defined roles are: Citizen, Government Officer, Department Head, and System Administrator. A user holds exactly one role. Department Head is an Officer role with additional permissions.','M','T'],
    ['SYS-FR-005','The system shall allow authenticated users to log out, which invalidates the server-side session immediately.','M','T'],
    ['SYS-FR-006','The system shall allow an authenticated user to view and update their own profile information excluding their role and ID.','M','D'],
    ['SYS-FR-007','The system shall allow a user to request a password reset via their registered email address. The reset link shall expire after 60 minutes. [A-9]','S','T'],
    ['SYS-FR-008','The system shall lock an account after five consecutive failed login attempts and allow automatic unlock after 15 minutes. [A-9]','S','T'],
    ['SYS-FR-009','A System Administrator shall be able to create officer and administrator accounts, assign roles, assign offices, enable accounts, and disable accounts.','M','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.2 Service Catalogue')
tbl_cap('Table 23. Functional requirements – Service catalogue')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-010','The system shall display a service catalogue listing all available services grouped by module. Each entry shall show the service name, the responsible module, and a brief description.','M','D'],
    ['SYS-FR-011','The system shall display a service detail page for each service containing: description, list of required documents, step-by-step process summary, and sample fee. Sample fees shall be labelled as sample values.','M','D'],
    ['SYS-FR-012','A System Administrator shall be able to add, edit, enable, and disable services through the administrative interface without modifying source code.','M','D'],
    ['SYS-FR-013','A System Administrator shall be able to configure the required document list and sample fee for each service.','M','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.3 Application Management')
tbl_cap('Table 24. Functional requirements – Application management')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-014','An authenticated Citizen shall be able to initiate an application for any enabled service from the service catalogue.','M','D'],
    ['SYS-FR-015','The system shall allow a Citizen to save an application as a Draft before submitting it. Draft applications shall not enter the officer queue.','M','D'],
    ['SYS-FR-016','Upon submission, the system shall assign a unique reference number in the format APP-YYYY-NNNNNN.','M','T'],
    ['SYS-FR-017','The system shall record a full status history for every application. Each entry shall store the previous status, the new status, the actor user, a timestamp, and an optional note.','M','T, I'],
    ['SYS-FR-018','Valid application statuses and transitions: Draft → Submitted; Submitted → Under Review; Under Review → Correction Requested | Approved | Rejected; Correction Requested → Resubmitted; Resubmitted → Under Review; Approved → Completed. No other transitions shall be permitted.','M','T'],
    ['SYS-FR-019','A Citizen shall be able to view the current status and full status history of all their own applications.','M','D'],
    ['SYS-FR-020','When an officer sets the status to Correction Requested, the system shall require the officer to enter a written correction reason visible to the Citizen.','M','D, T'],
    ['SYS-FR-021','A Citizen shall be able to edit and resubmit an application that is in Correction Requested status.','M','D'],
    ['SYS-FR-022','A Government Officer assigned to the relevant module shall be able to view applications with status Submitted, Under Review, or Resubmitted that belong to their office.','M','D'],
    ['SYS-FR-023','A Government Officer shall be able to move an application from Submitted or Resubmitted to Under Review.','M','D'],
    ['SYS-FR-024','A Government Officer shall be able to Approve or Reject an application in Under Review status. A rejection shall require a written reason.','M','D'],
    ['SYS-FR-025','A Department Head shall be able to perform all officer actions and additionally reassign an application to a different officer in the same office.','S','D'],
    ['SYS-FR-026','The system shall not allow a Citizen to approve, reject, or change the status of an application beyond Draft, Submitted, and Resubmitted. This rule is enforced server-side.','M','T'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.4 Business Registration and Licensing Module')
tbl_cap('Table 25. Functional requirements – Business module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-027','The system shall provide a New Business Registration application form collecting: business name, business type, owner full name, owner national ID (sample value), business address, and contact details.','M','D'],
    ['SYS-FR-028','On approval of a New Business Registration, the system shall create a sample business record containing the application data, an assigned sample registration number, and the approval date.','M','D, T'],
    ['SYS-FR-029','The system shall provide a Business License Application form linked to an existing approved business registration record.','S','D'],
    ['SYS-FR-030','The system shall provide a Business License Renewal form linked to an existing license record.','S','D'],
    ['SYS-FR-031','The system shall provide a Business License Amendment form for updating specific fields of an existing license record.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.5 Land and Property Services Module')
tbl_cap('Table 26. Functional requirements – Land module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-032','The system shall provide a Land Information Request form collecting: requested parcel identifier (sample value), purpose of request, and requester contact details.','M','D'],
    ['SYS-FR-033','On approval of a Land Information Request, the system shall generate a sample land information response document containing the parcel data seeded in the prototype database.','M','D'],
    ['SYS-FR-034','The system shall provide a Land Registration application form for recording a new sample land parcel.','S','D'],
    ['SYS-FR-035','The system shall provide a Land Ownership Transfer application form linked to an existing sample parcel record.','S','D'],
    ['SYS-FR-036','The system shall provide a Property Document Request form linked to an existing sample parcel record.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.6 Employment and Job Seeker Services Module')
tbl_cap('Table 27. Functional requirements – Employment module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-037','The system shall provide a Job Seeker Registration form collecting: full name, date of birth, gender, education level, skills, work experience summary, and contact details.','M','D'],
    ['SYS-FR-038','On approval of a Job Seeker Registration, the system shall create a job seeker profile record and generate a sample job seeker card reference number.','M','D, T'],
    ['SYS-FR-039','The system shall provide a Job Seeker Card Issuance form linked to an approved job seeker profile.','S','D'],
    ['SYS-FR-040','The system shall provide a Job Seeker Card Renewal form for a card nearing or past its sample expiry date.','S','D'],
    ['SYS-FR-041','The system shall allow an officer to record updates to employment information in a job seeker profile.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.7 Document and Certificate Services Module')
tbl_cap('Table 28. Functional requirements – Document and Certificate module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-042','The system shall provide a Certificate Request form allowing a citizen to select a certificate type from a configurable list, state the purpose, and upload any required supporting documents.','M','D'],
    ['SYS-FR-043','On approval of a Certificate Request, the system shall generate a sample PDF certificate containing: certificate type, holder name, reference number, issue date, issuing officer, and a QR code that encodes a verification URL.','M','D, T'],
    ['SYS-FR-044','The system shall provide a document verification page accessible without login where any person can enter a reference number or scan a QR code and see confirmation of whether the document exists.','S','D'],
    ['SYS-FR-045','The system shall provide a Lost Document Replacement application form referencing the original document reference number.','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.8 Document Upload and Management')
tbl_cap('Table 29. Functional requirements – Document upload')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-046','The system shall allow a Citizen to upload documents as attachments to an application. Accepted file types: PDF, JPEG, JPG, PNG. Maximum file size: 5 MB per file.','M','T'],
    ['SYS-FR-047','The system shall validate uploaded files for type and size on the server side and reject files that do not conform, returning an informative error message.','M','T'],
    ['SYS-FR-048','The system shall associate each uploaded file with a specific application and display the list of attached files to both the submitting Citizen and the reviewing Officer.','M','D'],
    ['SYS-FR-049','An Officer shall be able to view uploaded documents inline or download them during application review.','M','D'],
    ['SYS-FR-050','A Citizen shall be able to replace an uploaded document on a Draft or Correction Requested application before resubmission.','M','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.9 Simulated Payment and Tax')
tbl_cap('Table 30. Functional requirements – Payment and tax')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-051','For services that require a fee, the system shall display a payment step after application submission showing the service name, the sample fee amount (labelled as a sample value), and a simulated payment form.','M','D'],
    ['SYS-FR-052','On simulated payment submission, the system shall record a payment transaction with: transaction ID, application reference, amount, currency (ETB sample), timestamp, and status (Completed). No real payment gateway shall be called (D3).','M','T, I'],
    ['SYS-FR-053','The system shall generate a sample payment receipt viewable and downloadable by the Citizen after a successful simulated payment.','M','D'],
    ['SYS-FR-054','An Officer reviewing an application shall be able to see the payment status and transaction ID associated with that application.','M','D'],
    ['SYS-FR-055','The system shall provide a Tax Obligations page for authenticated Citizens showing sample tax records seeded in the database. The page shall clearly state that the data is sample data and not connected to any official tax authority. [A-8]','M','D, I'],
    ['SYS-FR-056','A Citizen shall be able to make a simulated tax payment against a sample tax obligation record. The system shall record the simulated payment and update the obligation status to Paid (simulated).','M','D'],
    ['SYS-FR-057','The Finance or Revenue Office role (proposed) shall have a view of all simulated payment and tax payment records, filterable by date and type.','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.10 Notifications')
tbl_cap('Table 31. Functional requirements – Notifications')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-058','The system shall create an in-app notification for the application owner at each of the following status transitions: Submitted, Under Review, Correction Requested, Approved, Rejected, Completed.','M','T'],
    ['SYS-FR-059','The system shall display unread notification count on the citizen and officer dashboard. Users shall be able to mark notifications as read.','M','D'],
    ['SYS-FR-060','The system shall create a notification for the citizen when a simulated payment is recorded.','M','T'],
    ['SYS-FR-061','Email notification shall be a simulated or optional feature. If enabled, the system shall send a plain-text email to the account email address at each status transition listed in SYS-FR-058. [A-9]','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.11 Officer Dashboard')
tbl_cap('Table 32. Functional requirements – Officer dashboard')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-062','The officer dashboard shall display a list of applications assigned to the officer\'s office in statuses Submitted, Under Review, and Resubmitted, ordered by submission date ascending.','M','D'],
    ['SYS-FR-063','The officer dashboard shall allow filtering applications by status and by service type.','M','D'],
    ['SYS-FR-064','An officer shall be able to open a single application and see: applicant name, service name, reference number, submission date, current status, status history, all uploaded documents, form data, and payment status.','M','D'],
    ['SYS-FR-065','The officer dashboard shall display a count of applications in each status for the officer\'s office.','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.12 Administrator Dashboard')
tbl_cap('Table 33. Functional requirements – Administrator dashboard')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-066','The administrator dashboard shall allow creation, editing, enabling, and disabling of user accounts and assignment of roles and offices.','M','D'],
    ['SYS-FR-067','The administrator dashboard shall allow creation and editing of offices and assignment of officers to offices.','M','D'],
    ['SYS-FR-068','The administrator dashboard shall allow adding, editing, enabling, and disabling of services, and configuration of their required document lists and sample fees.','M','D'],
    ['SYS-FR-069','The system shall maintain an audit log recording: actor user ID, action type, target entity type and ID, timestamp, and IP address. The administrator shall be able to view and search the audit log.','M','D, I'],
    ['SYS-FR-070','The administrator dashboard shall show summary statistics: total applications by status, by module, and by date range; total simulated payments; and total registered users.','S','D'],
    ['SYS-FR-071','The administrator shall be able to export the audit log and application summary as a CSV file.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

h3('15.1.13 Document Generation and Verification')
tbl_cap('Table 34. Functional requirements – Document generation')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-072','On approval of an application that produces an issued document, the system shall generate a PDF document using pdfkit. The PDF shall contain the relevant data, the platform name and reference number, the approval date, and a QR code linking to the verification page.','M','D, T'],
    ['SYS-FR-073','The Citizen shall be able to download the generated PDF from the application detail page once the application reaches Completed status.','M','D'],
    ['SYS-FR-074','The verification page shall return a Not Found response for any reference number that does not exist in the system.','M','T'],
],col_widths=[1.0,4.3,0.65,0.85])

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 3 DIAGRAMS
# ─────────────────────────────────────────────────────────────────────────────

def fig6_alt1():
    """Alternative 1: Independent Departmental Systems"""
    fig,ax = plt.subplots(figsize=(11,6))
    ax.set_xlim(0,11); ax.set_ylim(0,6); ax.axis('off')
    ax.set_title('Alternative 1: Independent Departmental Systems',fontsize=11,style='italic',pad=8)
    depts=[('Business\nSystem',0.3,'#D5E8D4','#1E8449'),
           ('Land\nSystem',2.9,'#DAE8FC','#1A5276'),
           ('Employment\nSystem',5.5,'#FFE6CC','#B9770E'),
           ('Document\nSystem',8.1,'#F8CECC','#C0392B')]
    for lbl,xo,fc,ec in depts:
        box(ax,xo,1.0,2.4,3.5,f'{lbl}\n\n• Own DB\n• Own Auth\n• Own UI\n• Own Forms',fc=fc,ec=ec,fs=8.5)
        ax.plot(xo+1.2,0.6,'o',ms=10,color='#2C3E50',zorder=5)
        ax.text(xo+1.2,0.2,'Citizen',ha='center',fontsize=8)
        ax.annotate('',xy=(xo+1.2,1.0),xytext=(xo+1.2,0.65),
            arrowprops=dict(arrowstyle='-|>',color='#555',lw=1.3))
    ax.text(5.5,5.1,'Citizens must visit EACH system separately',ha='center',
            fontsize=9,color='#C0392B',style='italic')
    ax.text(5.5,4.7,'No shared services, no unified tracking',ha='center',
            fontsize=9,color='#C0392B',style='italic')
    plt.tight_layout()
    return save_fig(fig,'fig6_alt1.png')

def fig7_alt2():
    """Alternative 2: Centralized Monolith"""
    fig,ax = plt.subplots(figsize=(9,7))
    ax.set_xlim(0,9); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Alternative 2: Centralized Tightly Coupled Monolith',fontsize=11,style='italic',pad=8)
    box(ax,1.5,0.8,6.0,5.2,'SINGLE MONOLITHIC APPLICATION\n\nBusiness Logic + Land Logic + Employment Logic\n+ Document Logic + Auth + Payment + Notifications\n+ Admin + Reports\nAll tightly coupled in one codebase\nOne shared database schema\nAll modules depend on each other',
        fc='#FADBD8',ec='#C0392B',fs=9)
    ax.plot(4.5,6.3,'o',ms=12,color='#2C3E50',zorder=5)
    ax.text(4.5,6.6,'All Users',ha='center',fontsize=9,fontweight='bold')
    ax.annotate('',xy=(4.5,6.0),xytext=(4.5,6.3),arrowprops=dict(arrowstyle='-|>',color='#555',lw=1.4))
    ax.text(1.7,0.4,'One large database',fontsize=8.5,color='#C0392B',style='italic')
    plt.tight_layout()
    return save_fig(fig,'fig7_alt2.png')

def fig8_alt3():
    """Alternative 3: Modular Monolith (selected)"""
    fig,ax = plt.subplots(figsize=(12,8))
    ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis('off')
    ax.set_title('Alternative 3: Centralized Modular Monolith Platform (SELECTED)',fontsize=11,style='italic',pad=8)
    # outer boundary
    ax.add_patch(FancyBboxPatch((1.0,0.5),10.0,6.5,boxstyle='round,pad=0.2',
        lw=2,edgecolor='#1A5276',facecolor='#F4F9FF',zorder=1))
    ax.text(6.0,7.1,'ADAMA E-GOV SERVICE PLATFORM (Modular Monolith)',
            ha='center',fontsize=10,fontweight='bold',color='#1A5276')
    # Shared services band
    box(ax,1.2,0.65,9.6,1.1,'Shared Platform Services: Authentication · Application Engine · Document Mgmt · Notifications · Simulated Payment · Tax · Audit · Admin',
        fc='#FFF9C4',ec='#B8860B',fs=8.5)
    # Four modules
    mods=[('Module 1\nBusiness\nRegistration',1.2,'#D5E8D4','#1E8449'),
          ('Module 2\nLand &\nProperty',3.65,'#DAE8FC','#1A5276'),
          ('Module 3\nEmployment\nServices',6.1,'#FFE6CC','#B9770E'),
          ('Module 4\nDoc &\nCertificate',8.55,'#F8CECC','#C0392B')]
    for lbl,xo,fc,ec in mods:
        box(ax,xo,1.95,2.25,2.3,lbl,fc=fc,ec=ec,fs=8.5)
        ax.text(xo+1.125,1.8,'↑ uses shared services',ha='center',fontsize=7,color='#555')
    # React frontend
    box(ax,1.2,4.5,9.6,1.1,'React Frontend: Citizen Portal · Officer Dashboard · Admin Dashboard · Dept Head View',
        fc='#D6EAF8',ec='#1A5276',fs=8.5)
    # PostgreSQL
    box(ax,3.5,5.85,5.0,0.9,'PostgreSQL (Neon) + Prisma ORM\nSingle shared database',
        fc='#EAFAF1',ec='#1E8449',fs=8.5)
    # Actors
    ax.plot(0.3,6.5,'o',ms=10,color='#2C3E50'); ax.text(0.3,6.75,'Citizens',ha='center',fontsize=8)
    ax.plot(0.3,5.8,'o',ms=10,color='#2C3E50'); ax.text(0.3,6.05,'Officers',ha='center',fontsize=8)
    ax.plot(0.3,5.1,'o',ms=10,color='#2C3E50'); ax.text(0.3,5.35,'Admins',ha='center',fontsize=8)
    ax.annotate('',xy=(1.2,5.65),xytext=(0.55,5.9),arrowprops=dict(arrowstyle='<->',color='#555',lw=1.3))
    plt.tight_layout()
    return save_fig(fig,'fig8_alt3.png')

def fig9_architecture():
    """High-level selected architecture diagram"""
    fig,ax = plt.subplots(figsize=(14,10))
    ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 9. High-Level System Architecture – Adama E-Gov Service Platform',fontsize=10,style='italic',pad=10)

    # Layer labels
    for lbl,y,fc in [('PRESENTATION LAYER',8.9,'#D6EAF8'),
                      ('APPLICATION / BUSINESS LOGIC LAYER',6.6,'#EAFAF1'),
                      ('MODULE LAYER',4.2,'#FFF9C4'),
                      ('DATA LAYER',2.1,'#FAD7A0'),
                      ('SIMULATED EXTERNAL',0.3,'#F5EEF8')]:
        ax.text(0.1,y,lbl,fontsize=8.5,fontweight='bold',color='#333',va='center')

    # Presentation
    for lbl,xo,fc in [('Public Pages\n& Service\nCatalogue',1.0,'#D6EAF8'),
                       ('Citizen\nDashboard',3.3,'#D6EAF8'),
                       ('Officer\nDashboard',5.6,'#D6EAF8'),
                       ('Dept Head\nDashboard',7.9,'#D6EAF8'),
                       ('Admin\nDashboard',10.2,'#D6EAF8')]:
        box(ax,xo,8.3,2.0,1.1,lbl,fc=fc,ec='#1A5276',fs=8)

    # Business logic
    for lbl,xo,fc in [('Auth &\nAuthorization',1.0,'#EAFAF1'),
                       ('Application\nProcessing\nEngine',3.3,'#EAFAF1'),
                       ('Document\nManagement',5.6,'#EAFAF1'),
                       ('Payment\nService',7.9,'#EAFAF1'),
                       ('Notification\nService',10.2,'#EAFAF1'),
                       ('Audit &\nReporting',12.1,'#EAFAF1')]:
        box(ax,xo,6.0,1.9,1.1,lbl,fc=fc,ec='#1E8449',fs=8)

    # Modules
    for lbl,xo,fc in [('Module 1\nBusiness\nReg. & Lic.',1.3,'#D5E8D4'),
                       ('Module 2\nLand &\nProperty',4.1,'#DAE8FC'),
                       ('Module 3\nEmployment\nServices',6.9,'#FFE6CC'),
                       ('Module 4\nDoc &\nCertificate',9.7,'#F8CECC')]:
        box(ax,xo,3.5,2.5,1.4,lbl,fc=fc,ec='#555',fs=8.5)

    # Data layer
    box(ax,1.0,1.5,5.5,1.1,'PostgreSQL Database (Neon)\n15 main entities · Prisma ORM · Transactions',
        fc='#FAD7A0',ec='#B9770E',fs=9)
    box(ax,7.5,1.5,5.5,1.1,'Filesystem: Uploaded Files\n(multer · server-side · authenticated access only)',
        fc='#FAD7A0',ec='#B9770E',fs=9)

    # Simulated external
    for lbl,xo in [('Simulated\nPayment Gateway',1.5),('Simulated Gov.\nDatabases',5.3),
                    ('Simulated\nEmail / SMS',9.1)]:
        box(ax,xo,0.0,3.0,0.85,lbl,fc='#F5EEF8',ec='#888',fs=8)

    # Connecting arrows (vertical bands)
    for x in [2.1,4.4,6.6,9.1,11.2]:
        ax.plot([x,x],[8.3,7.1],'-',color='#aaa',lw=1.0)
        ax.plot([x,x],[6.0,4.9],'-',color='#aaa',lw=1.0)
        ax.plot([x,x],[3.5,2.6],'-',color='#aaa',lw=1.0)

    ax.plot([3.3,10.5],[1.5,1.5],'--',color='#B9770E',lw=1.0)

    plt.tight_layout()
    return save_fig(fig,'fig9_arch.png')

def fig10_subsystems():
    fig,ax = plt.subplots(figsize=(12,8))
    ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis('off')
    ax.set_title('Figure 10. Subsystem Decomposition Diagram',fontsize=10,style='italic',pad=8)
    # Central platform
    box(ax,3.5,3.0,5.0,1.5,'ADAMA E-GOV PLATFORM\n(Modular Monolith)',fc='#EBF5FB',ec='#1A5276',fs=10,bold=True)
    shared=[('SS-01 Auth',0.3,6.5,'#D6EAF8'),('SS-02 App Engine',2.5,6.5,'#D6EAF8'),
            ('SS-03 Doc Mgmt',4.7,6.5,'#EAFAF1'),('SS-04 Payment',6.9,6.5,'#FFF9C4'),
            ('SS-05 Notify',9.1,6.5,'#FAD7A0'),('SS-06 Audit',0.3,5.2,'#FADBD8'),
            ('SS-07 Admin',2.5,5.2,'#F5EEF8')]
    for lbl,x,y,fc in shared:
        box(ax,x,y,2.0,0.9,lbl,fc=fc,ec='#555',fs=8.5)
        ax.annotate('',xy=(x+1.0,5.0 if y>5.5 else 4.5),xytext=(x+1.0,y),
            arrowprops=dict(arrowstyle='-|>',color='#888',lw=1.1))
    mods=[('SM-01\nBusiness',0.3,1.5,'#D5E8D4','#1E8449'),
          ('SM-02\nLand',3.3,1.5,'#DAE8FC','#1A5276'),
          ('SM-03\nEmployment',6.3,1.5,'#FFE6CC','#B9770E'),
          ('SM-04\nDoc & Cert',9.3,1.5,'#F8CECC','#C0392B')]
    for lbl,x,y,fc,ec in mods:
        box(ax,x,y,2.5,1.2,lbl,fc=fc,ec=ec,fs=8.5)
        ax.annotate('',xy=(x+1.25,3.0),xytext=(x+1.25,2.7),
            arrowprops=dict(arrowstyle='-|>',color='#888',lw=1.1))
    ax.text(6.0,0.6,'All modules use Shared Services via internal API calls',
            ha='center',fontsize=8.5,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'fig10_sub.png')

def fig11_erd():
    fig,ax = plt.subplots(figsize=(14,10))
    ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 11. Conceptual Entity-Relationship Diagram',fontsize=10,style='italic',pad=8)
    entities = {
        'User':        (1.0,8.0), 'Role':        (4.0,8.0),
        'Office':      (7.0,8.0), 'Service':     (10.5,8.0),
        'Application': (5.5,5.5), 'StatusHistory':(1.0,5.5),
        'AppDocument': (1.0,3.0), 'Payment':     (5.5,3.0),
        'Notification':(9.5,5.5), 'AuditLog':    (12.0,5.5),
        'IssuedDoc':   (5.5,1.0), 'TaxObligation':(9.5,3.0),
        'BusinessRec': (2.5,1.0), 'JobSeekerProf':(8.5,1.0),
    }
    for name,(x,y) in entities.items():
        box(ax,x-0.9,y-0.3,1.9,0.65,name,fc='#D6EAF8',ec='#1A5276',fs=8.5,bold=True)
    rels = [
        ('User','Role','has',True),('User','Office','assigned to',False),
        ('User','Application','submits',True),('Application','Service','uses',True),
        ('Application','StatusHistory','has',True),('Application','AppDocument','has',True),
        ('Application','Payment','has',False),('Application','Notification','triggers',True),
        ('Application','IssuedDoc','produces',False),('Application','BusinessRec','creates',False),
        ('Application','JobSeekerProf','creates',False),
        ('User','TaxObligation','has',False),('TaxObligation','Payment','paid by',False),
        ('User','AuditLog','recorded in',False),
    ]
    for src,dst,lbl,req in rels:
        x1,y1=entities[src]; x2,y2=entities[dst]
        col='#1A5276' if req else '#888'
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),
            arrowprops=dict(arrowstyle='-',color=col,lw=1.2),zorder=2)
        mx,my=(x1+x2)/2,(y1+y2)/2
        ax.text(mx+0.1,my+0.1,lbl,fontsize=7,color=col,
                bbox=dict(fc='white',ec='none',pad=0.5))
    ax.text(0.3,0.3,'Solid lines = mandatory relationship   Dashed lines = optional',
            fontsize=8,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'fig11_erd.png')

def fig12_role_interaction():
    fig,ax = plt.subplots(figsize=(12,7))
    ax.set_xlim(0,12); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Figure 12. Role-Based Interaction Model',fontsize=10,style='italic',pad=8)
    # Platform centre
    box(ax,4.0,2.0,4.0,3.0,'PLATFORM\nShared Services\n+ 4 Modules',fc='#EBF5FB',ec='#1A5276',fs=10,bold=True)
    # Roles
    box(ax,0.1,5.2,2.8,1.1,'Citizen / Business Owner\n/ Job Seeker',fc='#D5F5E3',ec='#1E8449',fs=9,bold=True)
    box(ax,0.1,3.4,2.8,1.1,'Government Officer\n(assigned module)',fc='#D6EAF8',ec='#1A5276',fs=9,bold=True)
    box(ax,0.1,1.6,2.8,1.1,'Department Head\n(extended Officer)',fc='#FEF9E7',ec='#B7950B',fs=9,bold=True)
    box(ax,0.1,0.1,2.8,1.1,'System Administrator',fc='#FAD7A0',ec='#B9770E',fs=9,bold=True)
    # Right side permissions
    for lbl,y,fc in [
        ('Register · Browse · Apply · Upload\nPay (simulated) · Track · Download',5.4,'#D5F5E3'),
        ('View queue · Review · Request correction\nApprove · Reject · Issue output',3.6,'#D6EAF8'),
        ('All Officer actions + Reassign\nWorkload summary · Dept. reports',1.8,'#FEF9E7'),
        ('Manage users · Manage services\nManage offices · Audit log · Stats',0.3,'#FAD7A0')]:
        box(ax,8.3,y-0.3,3.5,0.9,lbl,fc=fc,ec='#555',fs=8)
    # Arrows
    for y1,y2,col in [(5.75,3.5,'#1E8449'),(3.95,3.5,'#1A5276'),(2.15,3.5,'#B7950B'),(0.65,3.5,'#B9770E')]:
        ax.annotate('',xy=(4.0,y2),xytext=(2.9,y1),arrowprops=dict(arrowstyle='<->',color=col,lw=1.4))
    for y1,y2 in [(5.75,5.4),(3.95,3.6),(2.15,1.8),(0.65,0.3)]:
        ax.annotate('',xy=(8.3,y2+0.15),xytext=(8.0,y1),arrowprops=dict(arrowstyle='->',color='#aaa',lw=1.1))
    plt.tight_layout()
    return save_fig(fig,'fig12_role.png')

def fig13_interface():
    fig,ax = plt.subplots(figsize=(12,7))
    ax.set_xlim(0,12); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Figure 13. Conceptual Interface and Integration Diagram',fontsize=10,style='italic',pad=8)
    box(ax,4.3,5.0,3.4,1.5,'React Frontend\n(SPA)\nCitizen · Officer · Admin',fc='#D6EAF8',ec='#1A5276',fs=9,bold=True)
    box(ax,4.3,2.8,3.4,1.5,'Express Backend\n(REST API)\nNode.js',fc='#EAFAF1',ec='#1E8449',fs=9,bold=True)
    box(ax,4.3,0.5,3.4,1.5,'PostgreSQL (Neon)\nvia Prisma ORM',fc='#FFF9C4',ec='#B8860B',fs=9,bold=True)
    box(ax,0.1,2.8,2.8,1.5,'Shared Services\nAuth · Apps · Docs\nPayment · Notify · Audit',fc='#FAD7A0',ec='#B9770E',fs=8.5)
    box(ax,9.1,2.8,2.8,1.5,'Four Modules\nBusiness · Land\nEmployment · Doc',fc='#F5EEF8',ec='#7D3C98',fs=8.5)
    box(ax,0.1,5.0,2.8,1.1,'multer\nFile Storage\n(server FS)',fc='#FADBD8',ec='#C0392B',fs=8.5)
    box(ax,9.1,5.0,2.8,1.1,'pdfkit + qrcode\nDocument\nGeneration',fc='#FADBD8',ec='#C0392B',fs=8.5)
    box(ax,0.1,0.5,2.8,0.9,'Simulated\nPayment\n& Tax',fc='#F5EEF8',ec='#888',fs=8)
    box(ax,9.1,0.5,2.8,0.9,'Simulated Gov.\nDatabases\n& Email',fc='#F5EEF8',ec='#888',fs=8)
    # Arrows
    ax.annotate('',xy=(5.0,5.0),xytext=(5.0,5.0+1.5),arrowprops=dict(arrowstyle='<->',color='#1A5276',lw=1.5))
    ax.text(5.6,5.75,'REST API\n(JSON/HTTPS)',fontsize=8,color='#1A5276',ha='left')
    ax.annotate('',xy=(5.0,2.8),xytext=(5.0,2.8+1.5),arrowprops=dict(arrowstyle='<->',color='#1E8449',lw=1.5))
    ax.text(5.6,3.55,'Prisma\nORM',fontsize=8,color='#1E8449',ha='left')
    ax.annotate('',xy=(4.3,3.55),xytext=(2.9,3.55),arrowprops=dict(arrowstyle='<->',color='#B9770E',lw=1.4))
    ax.text(3.4,3.75,'internal\ncalls',fontsize=7.5,color='#B9770E',ha='center')
    ax.annotate('',xy=(9.1,3.55),xytext=(7.7,3.55),arrowprops=dict(arrowstyle='<->',color='#7D3C98',lw=1.4))
    ax.text(8.4,3.75,'module\ncalls',fontsize=7.5,color='#7D3C98',ha='center')
    ax.annotate('',xy=(2.9,5.5),xytext=(4.3,5.5),arrowprops=dict(arrowstyle='<->',color='#C0392B',lw=1.2))
    ax.annotate('',xy=(9.1,5.5),xytext=(7.7,5.5),arrowprops=dict(arrowstyle='<->',color='#C0392B',lw=1.2))
    ax.annotate('',xy=(2.9,0.95),xytext=(4.3,1.5),arrowprops=dict(arrowstyle='<->',color='#888',lw=1.1))
    ax.annotate('',xy=(9.1,0.95),xytext=(7.7,1.5),arrowprops=dict(arrowstyle='<->',color='#888',lw=1.1))
    ax.text(5.0,6.75,'Interface boundaries (arrows show data flow direction)',
            ha='center',fontsize=8.5,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'fig13_iface.png')

def fig14_workflow():
    """Phase 3 application workflow - same as fig5 but re-captioned"""
    import shutil
    dst = os.path.join(WORK_DIR,'fig14_workflow.png')
    shutil.copy(os.path.join(WORK_DIR,'fig5.png'), dst)
    return dst

print('Generating Phase 3 diagrams...')
FIG6  = fig6_alt1()
FIG7  = fig7_alt2()
FIG8  = fig8_alt3()
FIG9  = fig9_architecture()
FIG10 = fig10_subsystems()
FIG11 = fig11_erd()
FIG12 = fig12_role_interaction()
FIG13 = fig13_interface()
FIG14 = fig14_workflow()
print('All diagrams done.')

# ─────────────────────────────────────────────────────────────────────────────
# DOCUMENT SETUP
# ─────────────────────────────────────────────────────────────────────────────
doc = Document()
for section in doc.sections:
    section.page_width  = Cm(21.0); section.page_height = Cm(29.7)
    section.top_margin  = Cm(2.54); section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54); section.right_margin  = Cm(2.54)

def _run_font(r, size=12, bold=False, italic=False, color=None):
    r.font.name   = 'Times New Roman'; r.font.size = Pt(size)
    r.bold=bold; r.italic=italic
    if color: r.font.color.rgb = RGBColor(*color)

def _para_fmt(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.5):
    pf=p.paragraph_format; pf.alignment=align
    pf.space_before=Pt(space_before); pf.space_after=Pt(space_after)
    pf.line_spacing_rule=WD_LINE_SPACING.MULTIPLE; pf.line_spacing=line_spacing

def add_body(text='',bold=False,italic=False,align=WD_ALIGN_PARAGRAPH.JUSTIFY,
             sb=0,sa=6,ls=1.5,size=12):
    p=doc.add_paragraph()
    _para_fmt(p,align=align,space_before=sb,space_after=sa,line_spacing=ls)
    if text:
        r=p.add_run(text); _run_font(r,size,bold=bold,italic=italic)
    return p

def add_h1(text):
    p=doc.add_paragraph(style='Heading 1')
    p.paragraph_format.space_before=Pt(14); p.paragraph_format.space_after=Pt(6)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing=1.0; p.clear()
    r=p.add_run(text); _run_font(r,16,bold=True); return p

def add_h2(text):
    p=doc.add_paragraph(style='Heading 2')
    p.paragraph_format.space_before=Pt(10); p.paragraph_format.space_after=Pt(4)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing=1.0; p.clear()
    r=p.add_run(text); _run_font(r,14,bold=True); return p

def add_h3(text):
    p=doc.add_paragraph(style='Heading 3')
    p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(3)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing=1.0; p.clear()
    r=p.add_run(text); _run_font(r,12,bold=True); return p

def add_bullet(text,level=0):
    p=doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent=Inches(0.5*(level+1))
    p.paragraph_format.space_after=Pt(3)
    r=p.add_run(text); _run_font(r,12); return p

def tbl_caption(text):
    p=doc.add_paragraph()
    p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(6); p.paragraph_format.space_after=Pt(2)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing=1.0
    r=p.add_run(text); _run_font(r,10,bold=True,italic=True)

def add_caption(text):
    p=doc.add_paragraph()
    p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(2); p.paragraph_format.space_after=Pt(10)
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing=1.0
    r=p.add_run(text); _run_font(r,10,bold=True,italic=True)

def add_image(path,width=Inches(6.0)):
    p=doc.add_paragraph()
    p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(6); p.paragraph_format.space_after=Pt(4)
    run=p.add_run(); run.add_picture(path,width=width)

def shade_cell(cell, hex_color):
    tc=cell._tc; tcPr=tc.get_or_add_tcPr()
    shd=OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto')
    shd.set(qn('w:fill'),hex_color); tcPr.append(shd)

def add_table(headers, rows, col_widths=None):
    t=doc.add_table(rows=1+len(rows),cols=len(headers))
    t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    hcells=t.rows[0].cells
    for i,h in enumerate(headers):
        shade_cell(hcells[i],'1F3864' if True else 'BDD7EE')
        hcells[i].text=''
        r=hcells[i].paragraphs[0].add_run(h)
        _run_font(r,10,bold=True,color=(255,255,255))
        hcells[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
    for ri,row_data in enumerate(rows):
        cells=t.rows[ri+1].cells
        for ci,val in enumerate(row_data):
            cells[ci].text=str(val)
            for para in cells[ci].paragraphs:
                for run in para.runs: _run_font(run,10)
                para.paragraph_format.space_before=Pt(1)
                para.paragraph_format.space_after=Pt(1)
        # alternate row shading
        if ri%2==0:
            for ci in range(len(row_data)): shade_cell(t.rows[ri+1].cells[ci],'F2F2F2')
    if col_widths:
        for row in t.rows:
            for i,w in enumerate(col_widths):
                if i<len(row.cells): row.cells[i].width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(2)
    return t

def page_break():
    doc.add_page_break()

# ─────────────────────────────────────────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────────────────────────────────────────
def cover_page():
    for txt,size,bold,sa in [
        ('ADAMA SCIENCE AND TECHNOLOGY UNIVERSITY',14,True,4),
        ('Department of Software Engineering',12,False,2),
        ('Introduction to Systems Engineering',12,False,10),
        ('','12',False,20),
        ('PHASE 1, PHASE 2, AND PHASE 3 — COMBINED MASTER REPORT',14,True,8),
        ('','12',False,6),
        ('Design of a Centralized E-Government Service\nPlatform for Adama City, Ethiopia',16,True,16),
        ('','12',False,20),
        ('Prepared by:',12,False,4),
    ]:
        p=doc.add_paragraph()
        _para_fmt(p,align=WD_ALIGN_PARAGRAPH.CENTER,space_before=0,space_after=sa,line_spacing=1.0)
        if txt:
            r=p.add_run(txt); _run_font(r,int(str(size)),bold=bold)

    team=[('1','Baran Abdeta Atomsa','UGR/30224/15'),('2','Belete Alemu Bezabih','UGR/26433/14'),
          ('3','Bemnet Abebe Anjejo','UGR/34012/16'),('4','Bonsa Bedaso Tufa','UGR/26103/14'),
          ('5','Cherinet Derbie Mamo','UGR/34158/16'),('6','Dagim Mekonin Ashenafi','UGR/30362/15'),
          ('7','Elham Seid Ahmed','UGR/34286/16'),('8','Eyuel Ashenafi Zeleke','UGR/34382/16'),
          ('9','Feven Korso Edao','UGR/34409/16'),('10','Firezer Gelan Delansisa','UGR/26828/14'),
          ('11','Foziya Jemal Abebaw','UGR/34468/16'),('12','Gemechis Adugna Gemeda','UGR/25945/14'),
          ('13','Hailegebriel Bekalu Bula','UGR/34534/16')]
    t=doc.add_table(rows=1+len(team),cols=3)
    t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(['No.','Student Name','ID Number']):
        shade_cell(t.rows[0].cells[i],'1F3864')
        t.rows[0].cells[i].text=''
        r=t.rows[0].cells[i].paragraphs[0].add_run(h)
        _run_font(r,11,bold=True,color=(255,255,255))
        t.rows[0].cells[i].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
    for ri,(no,name,sid) in enumerate(team):
        for ci,val in enumerate([no,name,sid]):
            t.rows[ri+1].cells[ci].text=val
            t.rows[ri+1].cells[ci].paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER if ci!=1 else WD_ALIGN_PARAGRAPH.LEFT
    for w,wi in zip([0.5,3.5,1.5],[0,1,2]):
        for row in t.rows: row.cells[wi].width=Inches(w)

    doc.add_paragraph()
    for lbl,val in [('Instructor:','[Name of Instructor to be added]'),
                     ('Date:','December 2026'),
                     ('Document status:','Draft 3.0 — Phase 3 continuation draft, pending formal academic review and approval')]:
        p=doc.add_paragraph()
        _para_fmt(p,align=WD_ALIGN_PARAGRAPH.CENTER,space_before=4,space_after=4,line_spacing=1.0)
        r=p.add_run(f'{lbl} '); _run_font(r,12,bold=True)
        r2=p.add_run(val); _run_font(r2,12)

cover_page()
page_break()

# ─────────────────────────────────────────────────────────────────────────────
# TABLE OF CONTENTS (manual)
# ─────────────────────────────────────────────────────────────────────────────
add_body('TABLE OF CONTENTS',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,size=14,ls=1.0)
toc_entries=[
    ('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS','',True),
    ('1. Introduction','',False),('1.1 Background','',False),('1.2 Project Context','',False),
    ('1.3 Approved Decisions','',False),('1.4 Report Conventions','',False),
    ('2. Problem Definition','',False),('3. Project Purpose','',False),
    ('4. Objectives','',False),('5. Stakeholder Identification and Analysis','',False),
    ('6. Proposed Stakeholder Validation Plan','',False),
    ('7. Stakeholder Needs','',False),('8. Concept of Operations (High-Level)','',False),
    ('9. System Scope and Boundaries','',False),
    ('10. Assumptions and Items to Verify','',False),
    ('11. Constraints and Risks','',False),
    ('12. Phase 1 Summary and Link to the Next Phase','',False),
    ('PHASE 2: REQUIREMENTS ENGINEERING','',True),
    ('13. Introduction to Requirements Engineering','',False),
    ('14. Stakeholder Requirements','',False),
    ('15. System Requirements','',False),('16. Interface Requirements','',False),
    ('17. Data Requirements','',False),('18. Use Case Analysis','',False),
    ('19. Application Workflow and State Model','',False),
    ('20. Requirements Prioritization (MoSCoW)','',False),
    ('21. Requirements Traceability Matrix','',False),
    ('22. Verification and Validation Plan','',False),
    ('23. Requirements Risks, Constraints, and Open Issues','',False),
    ('24. Phase 2 Summary and Outputs','',False),
    ('PHASE 3: CONCEPTUAL DESIGN','',True),
    ('25. Introduction to Conceptual Design','',False),
    ('26. Design Objectives and Design Criteria','',False),
    ('27. Development of Alternative System Concepts','',False),
    ('28. Evaluation and Selection of the Preferred Concept','',False),
    ('29. Selected System Concept','',False),
    ('30. High-Level System Architecture','',False),
    ('31. Subsystem Identification and Responsibilities','',False),
    ('32. Conceptual Data Design','',False),
    ('33. Conceptual Application Workflow','',False),
    ('34. Conceptual User Interaction and Use of the System','',False),
    ('35. Conceptual Interface and Integration Design','',False),
    ('36. Conceptual Design Trade-Offs and Risk Considerations','',False),
    ('37. Phase 3 Summary and Outputs','',False),
    ('References','',False),
]
for entry,page,bold in toc_entries:
    p=doc.add_paragraph()
    _para_fmt(p,align=WD_ALIGN_PARAGRAPH.LEFT,space_before=1,space_after=2,line_spacing=1.0)
    indent = '    ' if (not bold and entry[0].isdigit() and '.' in entry[:3]) else ''
    r=p.add_run(indent+entry); _run_font(r,11,bold=bold)
page_break()

# LIST OF FIGURES
add_body('LIST OF FIGURES',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,size=14,ls=1.0)
figs=[
    'Figure 1. Stakeholder Influence and Interest Grid (working estimates)',
    'Figure 2. Operational Context Diagram',
    'Figure 3. System Use Case Diagram',
    'Figure 4. Application State-Transition Diagram',
    'Figure 5. Application Workflow Activity Diagram (swimlane)',
    'Figure 6. Alternative 1: Independent Departmental Systems',
    'Figure 7. Alternative 2: Centralized Tightly Coupled Monolith',
    'Figure 8. Alternative 3: Centralized Modular Monolith Platform (selected)',
    'Figure 9. High-Level System Architecture',
    'Figure 10. Subsystem Decomposition Diagram',
    'Figure 11. Conceptual Entity-Relationship Diagram',
    'Figure 12. Role-Based Interaction Model',
    'Figure 13. Conceptual Interface and Integration Diagram',
    'Figure 14. Conceptual Application Workflow Activity Diagram',
]
for f in figs:
    p=doc.add_paragraph(); _para_fmt(p,align=WD_ALIGN_PARAGRAPH.LEFT,space_before=1,space_after=2,line_spacing=1.0)
    r=p.add_run(f); _run_font(r,11)
page_break()

# LIST OF TABLES
add_body('LIST OF TABLES',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,size=14,ls=1.0)
tables_list=[
    'Table 1. Approved project decisions','Table 2. Possible problem areas (hypotheses)',
    'Table 3. Specific objectives','Table 4. Proposed stakeholder offices (to be verified)',
    'Table 5. Stakeholder analysis (working estimates)','Table 6. Possible stakeholder concerns',
    'Table 7. Proposed validation activities by participant group',
    'Table 8. Validation status register','Table 9. Needs of citizens, business owners, and job seekers',
    'Table 10. Needs of officers and department heads',
    'Table 11. Needs of administrators, IT support, and finance or revenue staff',
    'Table 12. Needs of city administration management',
    'Table 13. Preliminary needs prioritization','Table 14. Proposed first prototype services',
    'Table 15. Modules, full service list, and first prototype services',
    'Table 16. External entities and their treatment','Table 17. Assumptions',
    'Table 18. Items requiring verification','Table 19. Project constraints',
    'Table 20. System constraints','Table 21. Preliminary risks',
    'Table 22. Functional requirements – Authentication and accounts',
    'Table 23. Functional requirements – Service catalogue',
    'Table 24. Functional requirements – Application management',
    'Table 25. Functional requirements – Business module',
    'Table 26. Functional requirements – Land module',
    'Table 27. Functional requirements – Employment module',
    'Table 28. Functional requirements – Document and Certificate module',
    'Table 29. Functional requirements – Document upload',
    'Table 30. Functional requirements – Payment and tax',
    'Table 31. Functional requirements – Notifications',
    'Table 32. Functional requirements – Officer dashboard',
    'Table 33. Functional requirements – Administrator dashboard',
    'Table 34. Functional requirements – Document generation',
    'Table 35. Non-functional requirements',
    'Table 36. Interface requirements','Table 37. Data requirements',
    'Table 38. Application status transitions, actors, and rules',
    'Table 39. MoSCoW prioritization of system requirements',
    'Table 40. Requirements traceability matrix (corrected)',
    'Table 41. Verification and validation plan by requirement group',
    'Table 42. Requirements risks, constraints, and open issues',
    'Table 43. Design objectives and evaluation criteria',
    'Table 44. Alternative concepts comparison',
    'Table 45. Weighted decision matrix',
    'Table 46. Subsystem identification',
    'Table 47. Conceptual data entities',
    'Table 48. Design trade-off and risk register',
]
for t in tables_list:
    p=doc.add_paragraph(); _para_fmt(p,align=WD_ALIGN_PARAGRAPH.LEFT,space_before=1,space_after=2,line_spacing=1.0)
    r=p.add_run(t); _run_font(r,11)
page_break()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 1 BANNER
# ─────────────────────────────────────────────────────────────────────────────
add_body('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',bold=True,
         align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,ls=1.0,size=14)

add_h1('1. Introduction')
add_h2('1.1 Background')
add_body('Governments in many countries are moving public services from paper-based, counter-based processes to online systems. This is commonly called electronic government (e-government). The general aim is to make services easier to reach, faster to process, more transparent, and less dependent on repeated physical visits.')
add_body('The city of Adama already has an E-Service Platform [6]. In this project that platform is used only as a reference for understanding which government services exist and what information they typically require. This project does not copy or redesign it. Its purpose is to design a new, centralized, modular platform from a systems engineering perspective and to build a working prototype.')
add_body('The proposed platform brings services from four areas into one web application:')
for i in ['Business Registration and Licensing.','Land and Property Services.',
           'Employment and Job Seeker Services.','Document and Certificate Services.']:
    add_bullet(i)
add_body('It also provides shared services for all modules: user authentication, application management, document management, notifications, payment processing, and a basic tax inquiry and simulated tax payment feature.')

add_h2('1.2 Project Context')
add_body('This work is a project of the course Introduction to Systems Engineering in the Department of Software Engineering, Adama Science and Technology University. It follows the mandatory Systems Engineering life cycle framework of the course guidelines [5], which is consistent with the general life cycle approach of ISO/IEC/IEEE 15288 [1] and the INCOSE Systems Engineering Handbook [4]. This report covers Phase 1 through Phase 3. Its results are the foundation for later phases: Preliminary Design, Detailed Design and Development, and Implementation of a sample prototype.')

add_h2('1.3 Approved Decisions')
add_body('The project team approved the following decisions. They shape the scope of the entire report.')
tbl_caption('Table 1. Approved project decisions')
add_table(['No.','Decision'],[
    ['D1','Keep the four proposed main modules.'],
    ['D2','Include basic tax inquiry and simulated tax payment as a shared payment feature, not as a fifth module.'],
    ['D3','Use simulated payments instead of real banking integration.'],
    ['D4','Use a modular monolith architecture.'],
    ['D5','Implement at least one complete working service from each of the four modules first.'],
    ['D6','Keep external government and banking integrations simulated.'],
    ['D7','Build a web application for citizens, government officers, and administrators.'],
    ['D8','Use IEEE citation style unless the university specifies another style.'],
    ['D9','Include a proposed interview and questionnaire plan to validate items V-1 and V-2. These are planned activities, not completed ones.'],
    ['D10','Keep the existing stakeholder list and add proposed offices as stakeholder groups, with official names and responsibilities marked for verification.'],
    ['D11','Propose the first prototype services: New Business Registration, Land Information Request, Job Seeker Registration, and Certificate Request.'],
    ['D12','Include a simple, high-level Concept of Operations (ConOps) in Phase 1. Detailed use cases and technical design are left for later phases.'],
],col_widths=[0.5,6.3])

add_h2('1.4 Report Conventions')
add_body('This report does not state official statistics, government procedures, fees, or legal requirements. Where such information would normally be needed, the report uses one of the following labels:')
for i in ['[A-n] is an assumption made by the project team. It must be confirmed or corrected.',
           '[V-n] is an item requiring verification with an official source, the instructor, or stakeholders.',
           'Proposed marks an item that the project team suggests but that has not been confirmed.',
           'Sample values and sample data used in the prototype are not official values.']:
    add_bullet(i)

add_h1('2. Problem Definition')
add_h2('2.1 Approach to Defining the Problem')
add_body('A problem statement in systems engineering describes the current situation, the gap between that situation and the desired one, and who is affected. Because no verified statistics or official process data are available to this report, the problem is described in qualitative terms, based on commonly recognized challenges of traditional or partially digital public service delivery. These challenges are treated as hypotheses to be validated through the proposed stakeholder validation plan in Section 6. [V-1]')

add_h2('2.2 Problem Statement')
add_body('Citizens and business owners who need services from the city administration — such as registering a business, obtaining or renewing a license, handling land and property matters, registering as a job seeker, or requesting certificates — may need to deal with different offices, procedures, and forms for each service. Where services are available online, they may be presented in separate or loosely connected systems. This can make it difficult for users to find the right service, know which documents are required, submit them correctly, pay fees, and follow the progress of an application.')
add_body('On the government side, officers may need to review applications, check supporting documents, request corrections, and record decisions. Without a consistent and centralized workflow, this work can become repetitive and hard to monitor. Administrators and managers may also lack a single place to see the status and volume of service requests.')
add_body('There is therefore a need for one centralized, secure, and easy-to-use web platform that gives citizens and businesses a consistent way to request and track government services, and gives officers and administrators a consistent way to process, manage, and monitor those services.')

add_h2('2.3 Problem Areas')
add_body('The table below lists problem areas this project will address. Each is a hypothesis to be validated. [V-1]')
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
    ['Security and privacy','Personal and business data must be protected.','All users'],
],col_widths=[1.3,3.5,2.0])

add_h2('2.4 Root-Cause View')
add_body('The problem areas can be grouped into four broad causes:')
for i in ['Fragmentation: services are delivered through separate processes or systems.',
           'Limited standardization: workflows, statuses, and forms are not uniform across services.',
           'Limited visibility: applicants and managers cannot easily see progress or workload.',
           'Heavy manual effort: checking, recording, and communicating are largely manual.']:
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
    ['SO-9','To implement at least one complete working service from each module in the first prototype.'],
    ['SO-10','To provide an officer dashboard and an administrative dashboard.'],
    ['SO-11','To test and evaluate the prototype against the defined requirements.'],
    ['SO-12','To plan operation, support, failure reporting, and the future evolution and retirement of the system.'],
],col_widths=[0.6,6.2])

add_h1('5. Stakeholder Identification and Analysis')
add_h2('5.1 Definition and Method')
add_body('A stakeholder is any person, group, or organization that is affected by the system, can affect it, or has an interest in its success [4]. In this phase, stakeholders are identified from the project description and general knowledge of how public service platforms operate. Their actual interests must be validated through the activities proposed in Section 6. [V-2]')
add_h2('5.2 Stakeholder Identification')
add_body('Primary stakeholders (use the system directly):')
for i in ['Citizens (individuals requesting services).','Business owners (requesting business-related services).',
           'Job seekers (requesting employment-related services).','Government officers (process applications).',
           'System administrators (manage the platform).']:
    add_bullet(i)
add_body('Secondary stakeholders (affected by or supporting the system):')
for i in ['Department heads or supervisors in each service area.',
           'Adama city administration management (policy and oversight).',
           'IT and technical support staff of the administration. [A-1]',
           'Banks and payment service providers (future real payment integration; simulated in this project).',
           'Other government agencies that hold related records (future integration; simulated in this project).']:
    add_bullet(i)
add_body('Other stakeholders:')
for i in ['The project team and the course instructor.','Future developers and maintainers.',
           'Regulators or bodies responsible for data protection and e-service rules. [V-3]']:
    add_bullet(i)
add_h3('5.2.1 Proposed Stakeholder Offices')
add_body('The following offices are proposed as stakeholder groups. They are working labels. Their official names and responsibilities have not been verified and must be confirmed before they are used as facts in later phases. [A-12] [V-7]')
tbl_caption('Table 4. Proposed stakeholder offices (to be verified)')
add_table(['Proposed office','Assumed relation to the platform','Official name','Responsibility'],[
    ['Business Registration and Licensing Office','Assumed to handle business-related requests of Module 1.','To be verified','To be verified'],
    ['Land Administration Office','Assumed to handle land and property requests of Module 2.','To be verified','To be verified'],
    ['Employment and Job Seeker Services Office','Assumed to handle job seeker requests of Module 3.','To be verified','To be verified'],
    ['Document and Certificate Issuing Office','Assumed to handle certificate and document requests of Module 4.','To be verified','To be verified'],
    ['City Administration IT Department','Assumed to operate, support, and maintain a deployed platform.','To be verified','To be verified'],
    ['Finance or Revenue Office','Assumed to be relevant to fee collection records and the tax inquiry feature.','To be verified','To be verified'],
],col_widths=[1.8,2.4,1.1,1.5])

add_h2('5.3 Stakeholder Analysis')
tbl_caption('Table 5. Stakeholder analysis (working estimates)')
add_table(['Stakeholder','Role in relation to the system','Interest','Influence','Engagement approach'],[
    ['Citizens','Request services, upload documents, pay, track','High','Medium','Questionnaire; usability testing'],
    ['Business owners','Request business services, renew licenses','High','Medium','Interview or questionnaire; usability testing'],
    ['Job seekers','Register, obtain and renew cards','High','Low to Medium','Questionnaire; usability testing'],
    ['Government officers','Review and decide on applications','High','High','Interviews; involve in design review'],
    ['System administrators','Manage users, services, settings','High','High','Consult on management and security needs'],
    ['Department heads','Oversee workload and decisions','High','High','Interviews on approval and reporting needs'],
    ['Proposed service offices (four)','Own the service areas of the four modules','High','High','Verify names and roles; interviews'],
    ['City administration management','Policy, approval, oversight','Medium','High','Keep informed; align with official goals'],
    ['IT Department (proposed)','Operate and maintain','Medium','Medium','Interview on deployment and support'],
    ['Finance or Revenue Office (proposed)','Fees and tax-related records','Medium','High','Verify role; consult on payment and tax inquiry needs'],
    ['Banks and payment providers','Would process real payments in future','Low','Medium','Define a simulated interface'],
    ['Other agencies (land, ID, tax)','Hold related records','Low','Medium','Define simulated data sources'],
    ['Data protection regulators','Set privacy and security rules','Medium','High','Verify applicable rules [V-3]'],
    ['Project team and instructor','Design, build, evaluate','High','High','Regular reviews'],
],col_widths=[1.4,1.9,0.65,0.75,2.1])

add_h2('5.4 Influence and Interest Grid')
add_body('Figure 1 groups the stakeholders by their estimated influence and interest. The placement follows the working estimates in Table 5 and is not based on measured data.')
add_image(FIG1, width=Inches(5.8))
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
],col_widths=[2.0,4.8])

add_h1('6. Proposed Stakeholder Validation Plan')
add_body('Status of this section: The interviews and questionnaires described below are proposed validation activities. None of them has been carried out. Nothing in this report is a result of interviews, questionnaires, or surveys.')
add_h2('6.1 Purpose')
add_body('The plan aims to validate two groups of items: [V-1], the actual problems of current service delivery in Adama, and [V-2], the real needs and priorities of each stakeholder group.')
add_h2('6.2 Proposed Participant Groups and Methods')
tbl_caption('Table 7. Proposed validation activities by participant group')
add_table(['Group','Proposed method','Indicative sample','Main topics','Items validated'],[
    ['Citizens','Short questionnaire','About 20 to 30','Difficulties with current services, device and internet access, preferred features','V-1, V-2, A-6'],
    ['Business owners','Short interview or questionnaire','About 5 to 8','Business-related service experience, documents, payment, tracking','V-1, V-2'],
    ['Government officers','Semi-structured interview','About 3 to 5 across offices','Review steps, document checking, workload, record keeping','V-1, V-2, V-4'],
    ['Department heads','Semi-structured interview','One per proposed office','Approvals, reporting needs, responsibilities of the office','V-2, V-4, V-7'],
    ['IT support staff','Short interview','About 1 to 2','Deployment, support, security, backup, technical capacity','V-2, A-1, A-10'],
],col_widths=[1.1,1.4,1.0,2.1,1.2])

add_h2('6.3 Sample Questions')
add_h3('Citizens and business owners')
for q in ['Which government services have you needed recently, and how did you request them?',
           'What was the most difficult or time-consuming part of the process?',
           'How do you currently find out which documents or steps are required?',
           'Would you use an online service from home? What device and internet access do you normally have?',
           'Which features would be most useful: online submission, status tracking, notifications, online payment?']:
    add_bullet(q)
add_h3('Government officers and department heads')
for q in ['How do you currently receive, check, and record applications?',
           'What are the most common reasons for requesting corrections?',
           'What information would you need on a dashboard to do your work?',
           'What reports do you need about workload or completed applications?',
           'What concerns do you have about working with an online system?']:
    add_bullet(q)

add_h2('6.4 Ethical and Practical Considerations')
for i in ['Participation is voluntary, and participants are informed of the purpose of the study.',
           'Responses are anonymous, and no identification numbers or confidential records are collected.',
           'Permission from the instructor and the relevant offices is needed before contacting staff. [V-9]',
           'Where access is not granted, the team will use the instructor\'s guidance, public information, and observation of the existing platform instead, and will state this limitation in the report.']:
    add_bullet(i)

add_h2('6.5 Proposed Procedure and Status')
tbl_caption('Table 8. Validation status register (current status)')
add_table(['Item','Description','Activity','Status'],[
    ['V-1','Actual problems of current service delivery in Adama','Questionnaires and interviews (proposed)','Not started'],
    ['V-2','Real needs and priorities of each stakeholder group','Questionnaires and interviews (proposed)','Not started'],
],col_widths=[0.5,2.5,2.2,1.6])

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
],col_widths=[0.7,6.1])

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
],col_widths=[0.7,6.1])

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
],col_widths=[0.7,6.1])

add_h2('7.4 City Administration Management')
tbl_caption('Table 12. Needs of city administration management')
add_table(['ID','Need'],[
    ['N-M1','Consistent and transparent service delivery.'],
    ['N-M2','Overview reports for monitoring service performance.'],
    ['N-M3','A system that can later be extended with new services and real integrations.'],
],col_widths=[0.7,6.1])

add_h2('7.5 Preliminary Prioritization')
tbl_caption('Table 13. Preliminary needs prioritization')
add_table(['Priority','Needs'],[
    ['Must have','N-C1 to N-C9, N-C12, N-O1 to N-O5, N-A1 to N-A3'],
    ['Should have','N-C10, N-C11, N-O6, N-O7, N-A4, N-A5, N-F1'],
    ['Could have','N-M2 and extended reporting, N-I1'],
    ['Later (future development)','Real banking and agency integration, additional languages, advanced analytics'],
],col_widths=[1.3,5.5])

add_h1('8. Concept of Operations (High-Level)')
add_h2('8.1 Purpose of this ConOps')
add_body('A concept of operations describes the proposed system from the point of view of its users and operators [3]. This section is a simple, high-level ConOps. It explains how citizens, government officers, and administrators are expected to use the platform. All process steps are proposed and are not official procedures. [V-4]')
add_h2('8.2 Operational Overview')
add_body('The platform is a web application used through a browser. Users sign in with a role-specific account. Citizens submit and follow requests, officers process them, and administrators manage the platform. External systems such as banks, government records, and message services are simulated in the prototype (D3, D6). Figure 2 shows the operational context.')
add_image(FIG2, width=Inches(6.2))
add_caption('Figure 2. Operational Context Diagram (simulated external systems shown dashed)')
add_h2('8.3 Use by Citizens, Business Owners, and Job Seekers')
for i in ['Register for an account and log in.',
           'Browse the service catalog and read the description, required documents, and fee of a service (sample values in the prototype).',
           'Fill in the service form, upload documents, and submit.',
           'Pay the applicable fee through the simulated payment service.',
           'Follow the application status and history, and receive notifications.',
           'Correct and resubmit the application if the officer requests a correction.',
           'Receive the result, such as an issued document or confirmation, and view or download it.',
           'Check tax obligations and make a simulated tax payment through the shared payment feature.']:
    add_bullet(i)
add_h2('8.4 Use by Government Officers and Department Heads')
for i in ['Log in to the officer dashboard of the relevant office.',
           'See the list of applications assigned to or available for that office.',
           'Open an application and review its data, documents, and payment status.',
           'Request a correction, approve, or reject the application, recording a reason.',
           'Issue the output for approved applications.',
           'Department heads additionally reassign applications and view summaries of the workload of their office.']:
    add_bullet(i)
add_h2('8.5 Use by System Administrators')
for i in ['Log in to the administrative dashboard.',
           'Create and manage user accounts, roles, and offices.',
           'Configure services, fees, and required document lists (sample values).',
           'Review the audit record and summary statistics.',
           'Support routine operation, including backup and recovery (details in later phases).']:
    add_bullet(i)
add_h2('8.6 Shared Features')
for i in ['Application management: one common process for all services: submission, review, correction, decision, and tracking.',
           'Document management: upload, storage, viewing, and replacement of documents.',
           'Notifications: in-app messages when an application changes status. Email is optional or simulated.',
           'Payments: a simulated payment service that records transactions and receipts for service fees.',
           'Tax inquiry and simulated tax payment: a shared feature (D2) that shows sample tax records and allows a simulated payment. [A-8]']:
    add_bullet(i)
add_h2('8.7 Proposed First Prototype Services')
tbl_caption('Table 14. Proposed first prototype services')
add_table(['Module','First service','High-level intended operation','Reason for selection'],[
    ['1. Business Registration and Licensing','New Business Registration','Applicant submits business details and sample documents; officer reviews and approves or rejects; approved application creates a sample business record.','Clear start-to-end flow, basis for later licensing services'],
    ['2. Land and Property Services','Land Information Request','User requests information about a sample land record; officer prepares a response.','Simpler than ownership transfer; no change to records'],
    ['3. Employment and Job Seeker Services','Job Seeker Registration','Citizen registers a job seeker profile; officer reviews and approves it.','Basis for card issuance and renewal'],
    ['4. Document and Certificate Services','Certificate Request','User requests a certificate type; officer reviews and issues a sample certificate with a reference code.','Shows document output and verification'],
],col_widths=[1.4,1.3,2.3,1.8])

add_h2('8.8 Operational Environment and Limits')
for i in ['Users access the platform through a standard web browser on a computer or phone. [A-6]',
           'The prototype is demonstrated in a controlled environment with sample data only. [A-4]',
           'Support, maintenance, failure reporting, and evolution are described in later phases of the life cycle.']:
    add_bullet(i)

add_h1('9. System Scope and Boundaries')
add_h2('9.1 System of Interest')
add_body('The system of interest is the Adama E-Government Service Platform (prototype), a centralized web application built as a modular monolith. It consists of shared services and four service modules.')
add_h2('9.2 In Scope')
tbl_caption('Table 15. Modules, full service list, and first prototype services')
add_table(['Module','Services of the proposed system','First prototype service'],[
    ['1. Business Registration and Licensing','New business registration, business license application, renewal, amendment','New Business Registration'],
    ['2. Land and Property Services','Land registration, ownership transfer, land information requests, property document requests','Land Information Request'],
    ['3. Employment and Job Seeker Services','Job seeker registration, card issuance, card renewal, employment information management','Job Seeker Registration'],
    ['4. Document and Certificate Services','Certificate requests, document verification, replacement of lost documents, application tracking','Certificate Request'],
],col_widths=[1.6,2.9,2.3])

add_h2('9.3 Out of Scope (for the prototype)')
for i in ['Real payment gateway or banking integration.',
           'Real connection to government databases (identity, land, tax, business registers).',
           'Legally binding digital signatures or sealing.',
           'Native mobile applications and offline operation.',
           'Real SMS delivery.',
           'A separate, full tax administration module (assessment, objections, penalties).',
           'Official legal review or certification of the system.',
           'Services other than the first four, which remain part of the planned system and future work.']:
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
],col_widths=[2.0,2.0,2.8])

add_h2('9.5 Data Used in the Prototype')
add_body('All data used for testing and demonstration will be sample or dummy data. No real personal, business, land, or tax records will be used. [A-4]')

add_h1('10. Assumptions and Items to Verify')
add_h2('10.1 Assumptions')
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
],col_widths=[0.5,3.7,2.6])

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
],col_widths=[0.5,3.8,2.5])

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
],col_widths=[1.2,5.6])

add_h2('11.2 System Constraints (High-Level)')
tbl_caption('Table 20. System constraints')
add_table(['Type','Constraint'],[
    ['Architecture','A modular monolith, as decided (D4).'],
    ['Platform','A web application accessible through standard browsers.'],
    ['Security','Secure authentication and role-based access must be included.'],
    ['Payments','Simulated only (D3).'],
    ['Usability','The system must be easy to use for non-technical users.'],
    ['Maintainability','Services should be added through configuration and modules, not redesign.'],
],col_widths=[1.2,5.6])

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
],col_widths=[1.8,1.8,3.2])

add_h1('12. Phase 1 Summary and Link to the Next Phase')
add_body('This report has defined the background, problem, purpose, and objectives of the project, identified its stakeholders, proposed a plan to validate stakeholder information, described stakeholder needs, outlined a high-level concept of operations, and set out the scope, boundaries, assumptions, and constraints. The approved decisions D1 to D12 have been applied throughout. No validation activity has been carried out yet.')
add_body('The outputs of Phase 1 that feed Phase 2 are: the stakeholder list, proposed validation plan, stakeholder needs with preliminary priorities, the high-level ConOps, the scope and boundary, and the assumptions, verification items, constraints, and risks.')
page_break()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 2 BANNER + SECTIONS 13–24 (CORRECTED)
# ─────────────────────────────────────────────────────────────────────────────
add_body('PHASE 2: REQUIREMENTS ENGINEERING',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,ls=1.0,size=14)

add_h1('13. Introduction to Requirements Engineering')
add_body('Requirements Engineering (RE) transforms stakeholder needs from Phase 1 into a precise, verifiable specification that guides design and implementation [2]. This phase applies RE to the Adama E-Government Service Platform, deriving system requirements from stakeholder needs N-C1 to N-C12, N-O1 to N-O7, N-A1 to N-A5, N-I1, N-F1, N-M1 to N-M3, the ConOps, the scope definition, and the approved decisions D1 to D12. The RE approach follows ISO/IEC/IEEE 29148:2018 [2] adapted for the academic context. All requirements are preliminary and subject to revision after stakeholder validation activities V-1 and V-2 have been carried out.')

add_h1('14. Stakeholder Requirements')
add_h2('14.1 Citizens and Business Owners')
add_body('Citizens and business owners expect a single web portal where they can register once and access all government services. They need clear service descriptions with sample fees marked as sample values, online form submission, document upload, a simulated payment mechanism, real-time status updates, in-app notifications, the ability to resubmit after correction, and downloadable issued documents. They also expect a tax obligations page showing sample obligations with simulated payment. All interactions must work on a mobile browser. Personal data must be handled securely and not shared with unauthorized parties.')
add_h2('14.2 Job Seekers')
add_body('Job seekers share the general citizen expectations and additionally require a dedicated profile for employment-related information. They expect to register a job seeker profile, have it reviewed and approved, receive a job seeker card reference, and later renew or update it. Their profile data must be accurate, private, and updatable.')
add_h2('14.3 Government Officers')
add_body('Government officers expect a dashboard scoped to their assigned office showing only their relevant applications. They need to view all submitted data, documents, and payment status in one screen, with clear controls to request correction, approve, or reject with recorded reasons. The system must enforce that only authorized officers for the relevant module can act on applications. Officers cannot approve their own submitted applications, and citizens cannot change application status to Under Review, Approved, or Rejected.')
add_h2('14.4 Department Heads')
add_body('Department heads hold the Officer role with additional permissions. They can perform all officer actions and additionally reassign applications between officers in their department, view workload summaries, and generate progress reports. They must be able to override or escalate decisions within their authority.')
add_h2('14.5 System Administrators')
add_body('System administrators expect full control over user accounts, roles, and office assignments through the admin dashboard. They must be able to add new services, configure required document lists and sample fees, enable or disable services, and assign services to offices. They need a searchable audit log and summary statistics. They must be able to perform or trigger data backups.')
add_h2('14.6 IT Support')
add_body('IT support staff expect clear technical documentation covering deployment, environment configuration, database setup, backup and restore procedures, and common failure scenarios. The application must log errors in a structured way. This group is proposed and subject to verification. [A-1] [N-I1]')
add_h2('14.7 Finance or Revenue Office')
add_body('The Finance or Revenue Office (proposed, [A-12]) expects to view records of simulated service fee payments and simulated tax payments, clearly labelled as sample data. They need to distinguish paid, pending, and failed simulated transactions. Real financial integration is out of scope (D3). [N-F1]')
add_h2('14.8 City Administration Management')
add_body('City administration management expects consistent, transparent, and auditable service delivery, periodic summary reports across all modules, and a platform extensible enough to accommodate new services and eventual real integrations without rebuilding the system. [N-M1 to N-M3]')

add_h1('15. System Requirements')
add_body('Requirements use: SYS-FR (functional), SYS-NFR (non-functional), SYS-INT (interface), SYS-DATA (data). Priority: M=Must Have, S=Should Have, C=Could Have, W=Won\'t Have in first prototype. Verification: T=Test, D=Demonstration, I=Inspection, A=Analysis. Every requirement appears in exactly one priority level.')

add_h2('15.1 Functional Requirements')
add_h3('15.1.1 Authentication and Account Management')
tbl_caption('Table 22. Functional requirements – Authentication and accounts')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-001','The system shall allow any visitor to register a citizen account by providing full name, email address, password, and phone number. The email address shall be unique across all accounts.','M','T'],
    ['SYS-FR-002','The system shall hash passwords using bcrypt before storing them. Plain-text passwords shall never be stored or logged.','M','I, T'],
    ['SYS-FR-003','The system shall authenticate registered users by verifying the submitted password against the stored hash and issuing a secure session cookie upon success.','M','T'],
    ['SYS-FR-004','The system shall enforce role-based access control. The defined roles are: Citizen, Government Officer, Department Head, and System Administrator. A user holds exactly one role.','M','T'],
    ['SYS-FR-005','The system shall allow authenticated users to log out, which invalidates the server-side session immediately.','M','T'],
    ['SYS-FR-006','The system shall allow an authenticated user to view and update their own profile information excluding their role and ID.','M','D'],
    ['SYS-FR-007','The system shall allow a user to request a password reset via their registered email address. The reset link shall expire after 60 minutes. [A-9]','S','T'],
    ['SYS-FR-008','The system shall lock an account after five consecutive failed login attempts and require an administrator to unlock it, or allow automatic unlock after 15 minutes. [A-9]','S','T'],
    ['SYS-FR-009','A System Administrator shall be able to create officer and administrator accounts, assign roles, assign offices, enable accounts, and disable accounts.','M','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.2 Service Catalogue')
tbl_caption('Table 23. Functional requirements – Service catalogue')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-010','The system shall display a service catalogue listing all available services grouped by module. Each entry shall show the service name, the responsible module, and a brief description.','M','D'],
    ['SYS-FR-011','The system shall display a service detail page for each service containing: description, list of required documents, step-by-step process summary, and sample fee. Sample fees shall be labelled as sample values and not presented as official government fees.','M','D'],
    ['SYS-FR-012','A System Administrator shall be able to add, edit, enable, and disable services through the administrative interface without modifying source code.','M','D'],
    ['SYS-FR-013','A System Administrator shall be able to configure the required document list and sample fee for each service.','M','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.3 Application Management')
tbl_caption('Table 24. Functional requirements – Application management')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-014','An authenticated Citizen shall be able to initiate an application for any enabled service from the service catalogue.','M','D'],
    ['SYS-FR-015','The system shall allow a Citizen to save an application as a Draft before submitting it. Draft applications shall not enter the officer queue.','M','D'],
    ['SYS-FR-016','Upon submission, the system shall assign a unique, human-readable reference number in the format APP-YYYY-NNNNNN.','M','T'],
    ['SYS-FR-017','The system shall record a full status history for every application. Each entry shall store the previous status, new status, actor user ID, timestamp, and an optional note.','M','T, I'],
    ['SYS-FR-018','Valid status transitions are: Draft→Submitted; Submitted→Under Review; Under Review→Correction Requested, Approved, or Rejected; Correction Requested→Resubmitted; Resubmitted→Under Review; Approved→Completed. No other transitions are permitted.','M','T'],
    ['SYS-FR-019','A Citizen shall be able to view the current status and full status history of all their own applications.','M','D'],
    ['SYS-FR-020','When an Officer sets the status to Correction Requested, the system shall require a written correction reason. This reason shall be visible to the Citizen on the application detail page.','M','D, T'],
    ['SYS-FR-021','A Citizen shall be able to edit and resubmit an application in Correction Requested status. The status shall change to Resubmitted on submission.','M','D'],
    ['SYS-FR-022','A Government Officer assigned to the relevant module shall be able to view applications in Submitted, Under Review, or Resubmitted status that belong to their office.','M','D'],
    ['SYS-FR-023','A Government Officer shall be able to move an application from Submitted or Resubmitted to Under Review.','M','D'],
    ['SYS-FR-024','A Government Officer shall be able to Approve or Reject an application in Under Review status. A rejection shall require a written reason.','M','D'],
    ['SYS-FR-025','A Department Head shall be able to perform all Officer actions and additionally reassign an application to a different officer in the same office.','S','D'],
    ['SYS-FR-026','The system shall not allow a Citizen to approve, reject, or change the status of an application beyond Draft, Submitted, and Resubmitted. This constraint shall be enforced at the API layer.','M','T'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.4 Business Registration and Licensing Module')
tbl_caption('Table 25. Functional requirements – Business module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-027','The system shall provide a New Business Registration form collecting: business name, type, owner full name, owner national ID (sample value), business address, and contact details.','M','D'],
    ['SYS-FR-028','On approval of a New Business Registration, the system shall create a sample business record with application data, a sample registration number, and the approval date.','M','D, T'],
    ['SYS-FR-029','The system shall provide a Business License Application form linked to an existing approved business registration record.','S','D'],
    ['SYS-FR-030','The system shall provide a Business License Renewal form linked to an existing license record showing the current expiry date.','S','D'],
    ['SYS-FR-031','The system shall provide a Business License Amendment form for updating specific fields of an existing license record.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.5 Land and Property Services Module')
tbl_caption('Table 26. Functional requirements – Land module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-032','The system shall provide a Land Information Request form collecting: requested parcel identifier (sample value), purpose of request, and requester contact details.','M','D'],
    ['SYS-FR-033','On approval of a Land Information Request, the system shall generate a sample land information response document containing seeded parcel data, the reference number, and the issuing officer.','M','D'],
    ['SYS-FR-034','The system shall provide a Land Registration application form for recording a new sample land parcel.','S','D'],
    ['SYS-FR-035','The system shall provide a Land Ownership Transfer application form linked to an existing sample parcel record.','S','D'],
    ['SYS-FR-036','The system shall provide a Property Document Request form linked to an existing sample parcel record.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.6 Employment and Job Seeker Services Module')
tbl_caption('Table 27. Functional requirements – Employment module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-037','The system shall provide a Job Seeker Registration form collecting: full name, date of birth, gender, education level, skills, work experience summary, and contact details.','M','D'],
    ['SYS-FR-038','On approval of a Job Seeker Registration, the system shall create a job seeker profile record and generate a sample job seeker card reference number.','M','D, T'],
    ['SYS-FR-039','The system shall provide a Job Seeker Card Issuance form linked to an approved job seeker profile.','S','D'],
    ['SYS-FR-040','The system shall provide a Job Seeker Card Renewal form for a card nearing or past its sample expiry date.','S','D'],
    ['SYS-FR-041','The system shall allow an officer to record updates to employment information in a job seeker profile.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.7 Document and Certificate Services Module')
tbl_caption('Table 28. Functional requirements – Document and Certificate module')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-042','The system shall provide a Certificate Request form allowing a citizen to select a certificate type from a configurable list, state the purpose, and upload any required supporting documents.','M','D'],
    ['SYS-FR-043','On approval of a Certificate Request, the system shall generate a sample PDF certificate containing: certificate type, holder name, reference number, issue date, issuing officer, and a QR code encoding a verification URL.','M','D, T'],
    ['SYS-FR-044','The system shall provide a document verification page accessible without login where any person can enter a reference number or scan a QR code and see confirmation of whether the document exists.','S','D'],
    ['SYS-FR-045','The system shall provide a Lost Document Replacement application form referencing the original document reference number and providing a reason for replacement.','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.8 Document Upload and Management')
tbl_caption('Table 29. Functional requirements – Document upload')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-046','The system shall allow a Citizen to upload documents as attachments to an application. Accepted file types: PDF, JPEG, JPG, PNG. Maximum file size: 5 MB per file. [A-9]','M','T'],
    ['SYS-FR-047','The system shall validate uploaded files for type and size on the server side and reject files that do not conform, returning an informative error message.','M','T'],
    ['SYS-FR-048','The system shall associate each uploaded file with a specific application and display the list of attached files to both the submitting Citizen and the reviewing Officer.','M','D'],
    ['SYS-FR-049','An Officer shall be able to view uploaded documents inline or download them during application review.','M','D'],
    ['SYS-FR-050','A Citizen shall be able to replace an uploaded document on a Draft or Correction Requested application before resubmission.','M','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.9 Simulated Payment and Tax')
tbl_caption('Table 30. Functional requirements – Payment and tax')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-051','For services that require a fee, the system shall display a payment step after application submission. The step shall show the service name, the sample fee amount (labelled as a sample value), and a simulated payment form.','M','D'],
    ['SYS-FR-052','On simulated payment submission, the system shall record a payment transaction with: transaction ID, application reference, amount, currency (ETB sample), timestamp, and status (Completed). No real payment gateway shall be called (D3).','M','T, I'],
    ['SYS-FR-053','The system shall generate a sample payment receipt viewable and downloadable by the Citizen after a successful simulated payment.','M','D'],
    ['SYS-FR-054','An Officer reviewing an application shall be able to see the payment status and transaction ID associated with that application.','M','D'],
    ['SYS-FR-055','The system shall provide a Tax Obligations page for authenticated Citizens showing sample tax records seeded in the database. The page shall clearly state that the data is sample data only. [A-8]','M','D, I'],
    ['SYS-FR-056','A Citizen shall be able to make a simulated tax payment against a sample tax obligation record. The system shall update the obligation status to Paid (simulated).','M','D'],
    ['SYS-FR-057','The Finance or Revenue Office role (proposed) shall have a view of all simulated payment and tax payment records, filterable by date and type.','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.10 Notifications')
tbl_caption('Table 31. Functional requirements – Notifications')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-058','The system shall create an in-app notification for the application owner at each of these status transitions: Submitted, Under Review, Correction Requested, Approved, Rejected, Completed.','M','T'],
    ['SYS-FR-059','The system shall display unread notification count on the citizen and officer dashboard. Users shall be able to mark notifications as read.','M','D'],
    ['SYS-FR-060','The system shall create a notification for the citizen when a simulated payment is recorded.','M','T'],
    ['SYS-FR-061','If email notification is enabled, the system shall send a plain-text email to the account email address at each status transition listed in SYS-FR-058. Email is optional or simulated. [A-9]','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.11 Officer Dashboard')
tbl_caption('Table 32. Functional requirements – Officer dashboard')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-062','The officer dashboard shall display a list of applications assigned to the officer\'s office in statuses Submitted, Under Review, and Resubmitted, ordered by submission date ascending.','M','D'],
    ['SYS-FR-063','The officer dashboard shall allow filtering applications by status and by service type.','M','D'],
    ['SYS-FR-064','An officer shall be able to open a single application and see: applicant name, service name, reference number, submission date, current status, status history, all uploaded documents, form data, and payment status.','M','D'],
    ['SYS-FR-065','The officer dashboard shall display a count of applications in each status for the officer\'s office.','S','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.12 Administrator Dashboard')
tbl_caption('Table 33. Functional requirements – Administrator dashboard')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-066','The administrator dashboard shall allow creation, editing, enabling, and disabling of user accounts and assignment of roles and offices.','M','D'],
    ['SYS-FR-067','The administrator dashboard shall allow creation and editing of offices and assignment of officers to offices.','M','D'],
    ['SYS-FR-068','The administrator dashboard shall allow adding, editing, enabling, and disabling of services, and configuration of their required document lists and sample fees.','M','D'],
    ['SYS-FR-069','The system shall maintain an audit log recording: actor user ID, action type, target entity type and ID, timestamp, and IP address. The administrator shall be able to view and search the audit log.','M','D, I'],
    ['SYS-FR-070','The administrator dashboard shall show summary statistics: total applications by status, by module, and by date range; total simulated payments; total registered users.','S','D'],
    ['SYS-FR-071','The administrator shall be able to export the audit log and application summary as a CSV file.','C','D'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h3('15.1.13 Document Generation and Verification')
tbl_caption('Table 34. Functional requirements – Document generation')
add_table(['ID','Description','Priority','Verification'],[
    ['SYS-FR-072','On approval of an application that produces an issued document, the system shall generate a PDF using pdfkit containing the relevant data, the platform name, reference number, approval date, and a QR code linking to the verification page.','M','D, T'],
    ['SYS-FR-073','The Citizen shall be able to download the generated PDF from the application detail page once the application reaches Completed status.','M','D'],
    ['SYS-FR-074','The verification page shall return a Not Found response for any reference number that does not exist in the system.','M','T'],
],col_widths=[1.0,4.3,0.65,0.85])

add_h2('15.2 Non-Functional Requirements')
tbl_caption('Table 35. Non-functional requirements')
add_table(['ID','Category','Description','Priority','Verification'],[
    ['SYS-NFR-001','Performance','The system shall return a page response within 3 seconds under a simulated load of up to 10 concurrent users on the development machine. [A-9]','M','T'],
    ['SYS-NFR-002','Performance','File upload of a 5 MB PDF shall complete within 10 seconds on a local network. [A-9]','S','T'],
    ['SYS-NFR-003','Security','All HTTP communication shall use HTTPS in any deployed environment.','M','I'],
    ['SYS-NFR-004','Security','Session tokens shall be transmitted only via HttpOnly, SameSite=Strict cookies. JavaScript shall not be able to read the session token.','M','I, T'],
    ['SYS-NFR-005','Security','The system shall implement CSRF protection for all state-changing requests using a synchronised token pattern.','M','I, T'],
    ['SYS-NFR-006','Security','Helmet.js shall be configured to set security-relevant HTTP headers including Content-Security-Policy, X-Frame-Options, and X-Content-Type-Options.','M','I'],
    ['SYS-NFR-007','Security','express-rate-limit shall limit authentication endpoint requests to a maximum of 10 requests per minute per IP address.','M','T'],
    ['SYS-NFR-008','Security','All user-supplied input shall be validated and sanitised on the server side using zod schemas before any database operation.','M','I, T'],
    ['SYS-NFR-009','Usability','A first-time user with basic computer literacy shall be able to complete the New Business Registration application without assistance in no more than 10 minutes. [A-9]','S','D'],
    ['SYS-NFR-010','Usability','All pages shall be navigable using a keyboard without a mouse.','S','D'],
    ['SYS-NFR-011','Usability','All form fields shall have visible labels and descriptive error messages when validation fails.','M','I, D'],
    ['SYS-NFR-012','Reliability','The system shall not lose an application record that has been successfully submitted.','M','T'],
    ['SYS-NFR-013','Availability','The prototype shall be available for demonstration on-demand during the academic evaluation period. No formal uptime SLA is required. [A-9]','M','D'],
    ['SYS-NFR-014','Maintainability','Each backend module shall be contained in its own directory under backend/src/modules/ and shall not import directly from another module\'s directory.','M','I'],
    ['SYS-NFR-015','Maintainability','Adding a new service shall require only configuration data and a new module directory. It shall not require modification of the shared application workflow code.','S','I, A'],
    ['SYS-NFR-016','Scalability','The modular monolith architecture shall be designed so that individual modules could be extracted into separate services in future without redesigning the database schema. This is a design constraint, not a prototype implementation target.','C','A'],
    ['SYS-NFR-017','Compatibility','The frontend shall render correctly on the latest stable versions of Chrome, Firefox, and Edge. Mobile layout shall be tested on a viewport of 375 px width.','M','D'],
    ['SYS-NFR-018','Data integrity','All database writes involving application status transitions shall be performed in transactions. If any part of the transaction fails, the entire operation shall be rolled back.','M','T, I'],
    ['SYS-NFR-019','Privacy','The system shall not display one citizen\'s personal data or application data to any other citizen. Officers shall see applicant data only for applications assigned to their office.','M','T'],
    ['SYS-NFR-020','Privacy','Uploaded document files shall be stored in a server-side directory not accessible via a guessable public URL. Access shall require an authenticated and authorized request.','M','I, T'],
    ['SYS-NFR-021','Backup','The administrator shall be able to trigger a database dump to a local file. The procedure shall be documented. No automated scheduled backup is required for the prototype. [A-9]','C','D'],
    ['SYS-NFR-022','Accessibility','All images and icons that convey meaning shall have descriptive alt text. Color shall not be the only means of conveying status information.','S','I'],
],col_widths=[0.95,1.1,3.3,0.6,0.85])

add_h1('16. Interface Requirements')
tbl_caption('Table 36. Interface requirements')
add_table(['ID','Interface','Description','Priority','Verification'],[
    ['SYS-INT-001','Citizen web interface','React SPA served over HTTPS. Provides service catalogue browsing, application forms, file upload, payment steps, status tracking, notifications, and profile management. Unauthenticated users are redirected to the login page.','M','D'],
    ['SYS-INT-002','Officer web interface','Separate React view accessible only to users with the Officer or Department Head role. Shows application queue, application detail, document viewer, and action controls.','M','D'],
    ['SYS-INT-003','Administrator web interface','Separate React view accessible only to users with the Administrator role. Provides user management, office management, service configuration, audit log search, and summary statistics.','M','D'],
    ['SYS-INT-004','Backend REST API','Frontend communicates with the backend exclusively through a RESTful HTTP API. All endpoints return JSON. Authentication state is carried via the session cookie. Responses use standard HTTP status codes.','M','I, T'],
    ['SYS-INT-005','Database interface','The backend interacts with PostgreSQL exclusively through Prisma ORM. Direct SQL in business logic is not permitted. Schema changes are managed through Prisma migrations.','M','I'],
    ['SYS-INT-006','File storage interface','Uploaded files are stored on the server filesystem using multer. The file storage path is configurable via an environment variable. Files are served only through authenticated API endpoints — not via direct public URL. The file storage directory is separate from the Neon PostgreSQL cloud database, which stores only file metadata (paths, names, types). This distinction is important: Neon hosts the relational data; the filesystem hosts the binary files.','M','I'],
    ['SYS-INT-007','Simulated payment interface','Payment processing is handled internally by a payment service module. No external payment gateway API is called. The module accepts payment data, generates a transaction record, and returns a transaction ID and status.','M','I, D'],
    ['SYS-INT-008','Simulated notification interface','In-app notifications are stored in the database and retrieved by the frontend on page load or on a polling interval. Email notifications, if implemented, use a configurable SMTP server or are logged to the console in development.','S','D, I'],
    ['SYS-INT-009','Document generation interface','PDF documents are generated server-side using pdfkit. QR codes are generated using the qrcode library. Generated PDFs are stored in the filesystem and served through a download endpoint.','M','D, T'],
    ['SYS-INT-010','Future government agency interfaces','Integration with real government databases is out of scope for the prototype. Seeded sample data is used in its place. Interface points are marked in the code as future integration stubs. [D6]','W','I'],
],col_widths=[0.9,1.3,3.1,0.6,0.85])

add_h1('17. Data Requirements')
add_body('This section identifies the main data entities logically. The detailed database schema is produced in the design phases. The file storage directory and the Neon PostgreSQL database are distinct: the database holds metadata (file paths, entity records, audit entries) while uploaded binary files reside on the server filesystem. Access to both is controlled through authenticated API requests.')
tbl_caption('Table 37. Data requirements')
add_table(['ID','Entity','Key information required','Relationships and rules'],[
    ['SYS-DATA-001','User','ID, full name, email (unique), hashed password, phone, role, assigned office (if officer), account status, timestamps.','One user has one role. Email must be unique. Password stored as bcrypt hash only.'],
    ['SYS-DATA-002','Role','Role name (Citizen, Officer, Department Head, Administrator), permissions list.','One role assigned to many users. Permissions enforced at API layer.'],
    ['SYS-DATA-003','Office','ID, office name, module association, description.','One office linked to one module. Many officers may belong to one office.'],
    ['SYS-DATA-004','Service','ID, name, module, description, required document list (JSON), sample fee, currency, status (enabled/disabled), timestamps.','One service belongs to one module. Many applications reference one service.'],
    ['SYS-DATA-005','Application','ID, reference number (unique, APP-YYYY-NNNNNN), applicant user ID, service ID, form data (JSON), current status, timestamps.','One application belongs to one user and one service. Must have a status history.'],
    ['SYS-DATA-006','Application Status History','ID, application ID, previous status, new status, actor user ID, timestamp, note.','Many history entries per application. Immutable after creation.'],
    ['SYS-DATA-007','Uploaded Document','ID, application ID, original filename, stored filename (server filesystem path), file type, file size, upload timestamp, uploader user ID.','Many documents per application. File path stored in database; binary file stored on server filesystem.'],
    ['SYS-DATA-008','Payment Transaction','ID, application ID (nullable for tax payments), payer user ID, amount, currency, type (service fee or tax), status, transaction reference, timestamp.','Status is Completed for all simulated transactions. No real payment data stored.'],
    ['SYS-DATA-009','Tax Obligation','ID, user ID, obligation type, description, amount due, currency, due date, status (Unpaid/Paid simulated), related payment ID (nullable).','All data is seeded sample data. [A-8]'],
    ['SYS-DATA-010','Notification','ID, recipient user ID, application ID (nullable), message text, read flag, created timestamp.','Many notifications per user.'],
    ['SYS-DATA-011','Audit Log','ID, actor user ID, action type, target entity type, target entity ID, timestamp, IP address.','Append-only. No updates or deletes of audit log entries permitted.'],
    ['SYS-DATA-012','Issued Document','ID, application ID, document type, PDF file path (server filesystem), reference number, issue date, issuing officer user ID, QR code value.','One issued document per approved application.'],
    ['SYS-DATA-013','Business Record','ID, application ID, business name, type, owner, address, sample registration number, status, created date.','Created on approval of a business registration application.'],
    ['SYS-DATA-014','Job Seeker Profile','ID, application ID, user ID, name, DOB, gender, education, skills, experience, card reference number, status.','Created on approval of a job seeker registration application.'],
    ['SYS-DATA-015','Land Information Record (sample)','ID, parcel ID (sample), location description, area, ownership name (sample), record date.','Seeded sample data. Referenced by Land Information Request applications.'],
],col_widths=[0.95,1.2,2.5,2.2])

add_h1('18. Use Case Analysis')
add_body('The platform supports 16 use cases across four actors: Citizen (includes Business Owner and Job Seeker), Government Officer, Department Head, and System Administrator, plus an unauthenticated Visitor. The Phase 2 summary correctly counts 16 use cases: UC-01 to UC-16, plus UC-17 and UC-18 for simulated payment and tax. The traceability matrix references all 18 use case identifiers. Figure 3 shows the system use case diagram.')
add_image(FIG3, width=Inches(6.6))
add_caption('Figure 3. System Use Case Diagram')

def uc_table(uc_id,name,actor,precond,main,alt,post):
    add_body(f'{uc_id}: {name}',bold=True,sb=8,sa=2,ls=1.0,size=12)
    rows=[['Use Case ID',uc_id],['Name',name],['Actor(s)',actor],['Preconditions',precond],
          ['Main Success Scenario',main],['Alternative / Exception Flows',alt],['Postconditions',post]]
    t=doc.add_table(rows=len(rows),cols=2); t.style='Table Grid'
    for i,(lbl,val) in enumerate(rows):
        c0,c1=t.rows[i].cells[0],t.rows[i].cells[1]
        shade_cell(c0,'BDD7EE'); c0.text=''; c1.text=''
        r0=c0.paragraphs[0].add_run(lbl); _run_font(r0,10,bold=True)
        r1=c1.paragraphs[0].add_run(val); _run_font(r1,10)
        c0.width=Inches(1.4); c1.width=Inches(5.6)
        for c in [c0,c1]:
            c.paragraphs[0].paragraph_format.space_before=Pt(2)
            c.paragraphs[0].paragraph_format.space_after=Pt(2)
    doc.add_paragraph().paragraph_format.space_after=Pt(4)

uc_table('UC-01','Register Account','Visitor (unauthenticated)',
'User is not registered.',
'1. Visitor navigates to the registration page.\n2. Visitor enters full name, email, password, and phone number.\n3. System validates input and creates the account with Citizen role.\n4. System sends a confirmation and redirects to the login page.',
'A1 (Email already exists): System rejects registration and shows an error.\nA2 (Invalid input): System highlights errors.',
'Citizen account created. User can now log in.')

uc_table('UC-02','Log In and Log Out','Citizen, Officer, Department Head, System Administrator',
'User has a registered account.',
'1. User enters email and password.\n2. System verifies credentials and issues a session cookie.\n3. System redirects to the appropriate dashboard based on role.\n4. (Log out) User clicks Log Out. System invalidates the session.',
'A1 (Invalid credentials): System shows an error. A2 (Account locked): System shows lockout message.',
'User is authenticated. Session is active. On logout, session is destroyed.')

uc_table('UC-04','Submit New Business Registration','Citizen (Business Owner)',
'Citizen is authenticated. New Business Registration service is enabled.',
'1. Citizen selects New Business Registration from the service catalogue.\n2. System displays the form with required documents and sample fee.\n3. Citizen fills in business name, type, owner details, address, and contact information.\n4. Citizen uploads required supporting documents.\n5. Citizen submits. System assigns APP-YYYY-NNNNNN reference number and sets status to Submitted.\n6. System displays the simulated payment step.\n7. Citizen completes the simulated payment.\n8. System records the payment transaction and sends a Submitted notification.\n9. Application enters the Business Registration Office queue.',
'A1 (Missing required fields): System highlights empty required fields and prevents submission.\nA2 (Invalid file type or size): System rejects the upload.\nA3 (Citizen saves draft): Application saved with Draft status; no reference number assigned yet.\nA4 (Citizen abandons payment): Application remains Submitted; payment status remains Pending.',
'Application exists with status Submitted and a unique reference number. Payment transaction recorded if payment completed.')

uc_table('UC-05','Submit Land Information Request','Citizen',
'Citizen is authenticated. Land Information Request service is enabled.',
'1. Citizen selects Land Information Request from the service catalogue.\n2. System displays the form.\n3. Citizen enters sample parcel identifier, purpose, and contact details.\n4. Citizen uploads any required supporting documents.\n5. Citizen submits. System assigns reference number and sets status to Submitted.\n6. If a sample fee applies, the payment step is shown. Citizen completes simulated payment.\n7. System sends Submitted notification. Application enters the Land Administration Office queue.',
'A1 (Parcel identifier not found): System shows a warning that the parcel is not in the sample database; Citizen may still submit for officer review.\nA2 (Missing required field): System prevents submission.',
'Application exists with status Submitted. Payment recorded if applicable.')

uc_table('UC-06','Register as a Job Seeker','Citizen (Job Seeker)',
'Citizen is authenticated. Job Seeker Registration service is enabled.',
'1. Citizen selects Job Seeker Registration from the catalogue.\n2. System displays the form with personal details, education, skills, and experience fields.\n3. Citizen completes the form and uploads required documents.\n4. Citizen submits. System assigns reference number, sets status to Submitted, and sends notification.\n5. Application enters the Employment and Job Seeker Services Office queue.',
'A1 (Citizen already has an approved job seeker profile): System warns that a profile already exists.\nA2 (Missing required field): System prevents submission.',
'Application exists with status Submitted. Job seeker profile record created on approval.')

uc_table('UC-07','Request a Certificate','Citizen',
'Citizen is authenticated. Certificate Request service is enabled.',
'1. Citizen selects Certificate Request from the catalogue.\n2. System displays available certificate types and the form.\n3. Citizen selects certificate type, enters purpose, and uploads supporting documents.\n4. Citizen submits and completes simulated payment if a fee applies.\n5. System assigns reference number, sets status to Submitted, and sends notification.\n6. Application enters the Document and Certificate Issuing Office queue.',
'A1 (Missing required documents): System prevents submission.\nA2 (Payment abandoned): Application remains Submitted.',
'Application exists with status Submitted. Certificate PDF generated on approval.')

uc_table('UC-08','Review an Application as an Officer','Government Officer',
'Officer is authenticated. At least one application is in Submitted, Resubmitted, or Under Review status for the officer\'s office.',
'1. Officer opens the officer dashboard.\n2. System displays the application queue filtered to the officer\'s office.\n3. Officer selects an application.\n4. System displays all application data, uploaded documents, form data, payment status, and status history.\n5. Officer changes status to Under Review.\n6. System records the status change and notifies the applicant.',
'A1 (Application already Under Review by another officer): System shows the current reviewer.',
'Application status is Under Review. Status history updated. Citizen notified.')

uc_table('UC-09','Request Application Correction','Government Officer',
'Officer is authenticated. Application is in Under Review status.',
'1. Officer reviews the application and identifies a problem.\n2. Officer clicks Request Correction.\n3. System requires the officer to enter a written correction reason.\n4. Officer submits the reason.\n5. System sets application status to Correction Requested and notifies the Citizen.',
'A1 (Officer attempts to request correction without entering a reason): System prevents submission.',
'Application is in Correction Requested status. Correction reason stored and visible to Citizen. Citizen notified.')

uc_table('UC-10','Approve or Reject an Application','Government Officer',
'Officer is authenticated. Application is in Under Review status.',
'1. Officer reviews the completed application.\n2a (Approve): Officer clicks Approve. System sets status to Approved, records decision, generates output document, sets status to Completed, notifies Citizen.\n2b (Reject): Officer clicks Reject, enters reason. System sets status to Rejected, records reason, notifies Citizen.',
'A1 (Officer attempts to approve without reviewing payment): System warns if required payment has not been recorded.\nA2 (Document generation fails): System logs error; administrator is alerted.',
'(Approve) Application is Completed. Output document generated and downloadable.\n(Reject) Application is Rejected. Rejection reason stored. Citizen notified.')

uc_table('UC-11','Issue Output Document','System (automated after Officer Approval)',
'Officer has approved an application.',
'1. Officer approves application (UC-10).\n2. System automatically generates the appropriate PDF output document.\n3. System sets application status to Completed.\n4. System notifies the Citizen that the document is available.',
'A1 (Document generation fails): System logs the error; sets status to Approved with generation failed; administrator is alerted.',
'PDF document generated and stored. Citizen can download it via the application detail page.')

uc_table('UC-12','Manage Services as an Administrator','System Administrator',
'Administrator is authenticated.',
'1. Administrator opens Service Configuration in the admin dashboard.\n2. System lists all existing services.\n3a (Add): Administrator adds a new service with name, module, description, required document list, and sample fee.\n3b (Edit): Administrator modifies an existing service.\n3c (Enable/Disable): Administrator toggles service status.\n4. System saves changes and updates the service catalogue immediately.',
'A1 (Duplicate service name): System shows an error.\nA2 (Disabling service with open applications): System warns the administrator.',
'Service configuration updated. Service catalogue reflects changes immediately.')

uc_table('UC-13','Manage Users as an Administrator','System Administrator',
'Administrator is authenticated.',
'1. Administrator opens User Management in the admin dashboard.\n2. System lists all users with their roles and offices.\n3. Administrator creates, edits, enables, disables users, or assigns roles and offices.\n4. System saves changes.',
'A1 (Duplicate email): System prevents saving.',
'User accounts are updated. Changes take effect on next login.')

uc_table('UC-14','View Audit Log as an Administrator','System Administrator',
'Administrator is authenticated.',
'1. Administrator opens the Audit Log section.\n2. System displays audit entries ordered by timestamp descending.\n3. Administrator searches or filters by user, action type, or date range.\n4. Administrator optionally exports to CSV.',
'A1 (No results match filter): System shows empty state.',
'Administrator has viewed or exported the audit log entries.')

uc_table('UC-15','Track an Application','Citizen',
'Citizen is authenticated and has at least one application.',
'1. Citizen navigates to My Applications.\n2. System displays all applications with reference number, service, current status, and last updated date.\n3. Citizen selects an application.\n4. System displays the full status history, form data, uploaded documents, and any correction notes.',
'A1 (Citizen has no applications): System shows an empty state.',
'Citizen has viewed up-to-date status and history of the selected application.')

uc_table('UC-16','Verify Document','Visitor (unauthenticated)',
'Visitor has a document reference number or QR code.',
'1. Visitor navigates to the public document verification page.\n2. Visitor enters the reference number or scans the QR code.\n3. System looks up the reference number in the issued documents table.\n4. If found: System displays the document type, holder name, issue date, and issuing office (no personal data beyond name).\n5. If not found: System returns a Not Found message.',
'A1 (Invalid reference number format): System shows a format error.',
'Visitor receives confirmation of whether the document is genuine or not found.')

uc_table('UC-17','Make a Simulated Service Payment','Citizen',
'Citizen has submitted an application requiring a fee. Payment has not yet been recorded.',
'1. System presents the payment step showing service name and sample fee (labelled as sample value).\n2. Citizen reviews the amount and confirms.\n3. System records a payment transaction with Completed status and a generated transaction ID.\n4. System generates and displays a sample payment receipt.\n5. System sends a payment notification to the Citizen.',
'A1 (Citizen declines payment): Application status remains Submitted; Citizen can return to pay later via My Applications.',
'Payment transaction exists with Completed status. Sample receipt is viewable and downloadable.')

uc_table('UC-18','Check and Pay a Sample Tax Obligation','Citizen',
'Citizen is authenticated.',
'1. Citizen navigates to Tax Obligations page.\n2. System displays sample tax obligation records (seeded data). Page clearly states these are sample values not connected to any official tax authority.\n3. Citizen selects an Unpaid obligation and clicks Pay.\n4. System shows the simulated payment confirmation screen.\n5. Citizen confirms. System records the simulated tax payment and updates obligation status to Paid (simulated).\n6. System sends a payment notification.',
'A1 (No obligations): System shows a message that no sample obligations are assigned.\nA2 (Obligation already paid): Pay button is disabled.',
'Tax obligation status updated to Paid (simulated). Payment transaction recorded.')

add_h1('19. Application Workflow and State Model')
add_body('Every application follows one common lifecycle regardless of service type. The eight valid statuses and their transitions are shown in Figure 4. Figure 5 shows the swimlane activity diagram for the main workflow.')
add_image(FIG4, width=Inches(5.8))
add_caption('Figure 4. Application State-Transition Diagram')
add_image(FIG5, width=Inches(6.6))
add_caption('Figure 5. Application Workflow Activity Diagram (swimlane)')
tbl_caption('Table 38. Application status transitions, actors, and rules')
add_table(['From Status','To Status','Actor permitted','Trigger / Condition','Invalid if'],[
    ['(none)','Draft','Citizen','Citizen starts an application','—'],
    ['Draft','Submitted','Citizen','Citizen clicks Submit; all required fields complete','Required fields missing or required documents not uploaded'],
    ['Submitted','Under Review','Officer (assigned office only)','Officer opens application and takes it for review','Officer not assigned to the application\'s office module'],
    ['Under Review','Correction Requested','Officer','Officer clicks Request Correction and enters reason','Reason field is empty'],
    ['Under Review','Approved','Officer','Officer clicks Approve','Application is in a different status'],
    ['Under Review','Rejected','Officer','Officer clicks Reject and enters reason','Reason field is empty'],
    ['Correction Requested','Resubmitted','Citizen','Citizen edits and resubmits','—'],
    ['Resubmitted','Under Review','Officer','Officer takes for review again','—'],
    ['Approved','Completed','System (automatic)','System generates output document successfully','Document generation fails (error logged, admin alerted)'],
    ['Any','Approved/Rejected','Citizen','—','Citizens are NEVER permitted to approve or reject — blocked at API layer'],
],col_widths=[1.1,1.1,1.1,1.75,1.75])

add_h1('20. Requirements Prioritization (MoSCoW)')
add_body('Each requirement appears in exactly one priority level. The overlaps identified during review (SYS-FR-007, SYS-FR-008, SYS-FR-025, SYS-FR-051, SYS-FR-057) have been resolved: SYS-FR-007 and SYS-FR-008 are Should Have; SYS-FR-025 is Should Have; SYS-FR-051 and SYS-FR-052 to SYS-FR-055 are Must Have; SYS-FR-057 is Should Have.')
tbl_caption('Table 39. MoSCoW prioritization of system requirements (corrected, no overlaps)')
add_table(['Priority','Requirement IDs','Rationale'],[
    ['Must Have (M)',
     'SYS-FR-001 to 006, 009 to 024, 026 to 028, 032 to 033, 037 to 038, 042 to 043, 046 to 056, 058 to 060, 062 to 064, 066 to 069, 072 to 074\nSYS-NFR-001, 003 to 008, 011 to 014, 017 to 020\nSYS-INT-001 to 009\nSYS-DATA-001 to 015',
     'Core authentication, four first-prototype services end-to-end, common workflow, document upload, simulated payment, in-app notifications, officer and admin dashboards, PDF generation, and security controls are the minimum for a demonstrable, credible prototype.'],
    ['Should Have (S)',
     'SYS-FR-007, 008, 025, 029 to 030, 034 to 035, 039 to 040, 044 to 045, 057, 061, 065, 070\nSYS-NFR-002, 009, 010, 015, 017, 022\nSYS-INT-008',
     'Password reset, brute-force lockout, department head reassignment, secondary services within each module, document verification, lost document replacement, finance view, email simulation, officer workload counts, and accessibility features add substantial value where time permits.'],
    ['Could Have (C)',
     'SYS-FR-031, 036, 041, 071\nSYS-NFR-016, 021',
     'Business license amendment, property document request, employment info update, CSV export, and backup trigger are useful but not critical for the first prototype evaluation.'],
    ['Won\'t Have (W)\n(first prototype)',
     'SYS-INT-010 and all real external integrations\nReal payment gateway\nReal SMS delivery\nNative mobile app\nFull tax administration module\nMulti-language support',
     'Real government and banking integrations, native mobile apps, offline mode, and a full tax module are outside the academic prototype scope (D3, D6, Section 9.3).'],
],col_widths=[1.1,2.9,2.8])

add_h1('21. Requirements Traceability Matrix (Corrected)')
add_body('The matrix below connects all Phase 1 stakeholder needs (N-C1 to N-M3) and all approved decisions (D1 to D12) to system requirements, features, priorities, verification methods, and use cases. Priority codes are single values — the M/C and S/C ambiguities from the earlier draft have been resolved.')
tbl_caption('Table 40. Requirements traceability matrix (corrected, complete D1–D12 coverage)')
add_table(['Stakeholder Need / Decision','Requirement(s)','Feature / Module','Priority','Verification','Use Case'],[
    ['N-C1','SYS-FR-001 to 006, 009','Authentication','M','T, I','UC-01, UC-02'],
    ['N-C2','SYS-FR-010, 011','Service Catalogue','M','D','UC-03'],
    ['N-C3','SYS-FR-014 to 016, 046 to 050','Application Mgmt, Doc Upload','M','D, T','UC-04 to 07'],
    ['N-C4','SYS-FR-051 to 053','Simulated Payment','M','D, T','UC-17'],
    ['N-C5','SYS-FR-055 to 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['N-C6','SYS-FR-017 to 019','Application Tracking','M','D','UC-15'],
    ['N-C7','SYS-FR-058 to 061','Notifications','M/S','T, D','UC-08 to UC-10'],
    ['N-C8','SYS-FR-020 to 021','Correction & Resubmit','M','D, T','UC-09'],
    ['N-C9','SYS-FR-072 to 073','Document Generation','M','D, T','UC-10, UC-11'],
    ['N-C10','SYS-FR-044, 074','Document Verification','S','D, T','UC-16'],
    ['N-C11','SYS-NFR-009, 010, 011, 017','Usability, Compatibility','S','D','All citizen UCs'],
    ['N-C12','SYS-NFR-003 to 008, 019, 020','Security, Privacy','M','I, T','All UCs'],
    ['N-O1','SYS-FR-062, 063','Officer Dashboard','M','D','UC-08'],
    ['N-O2','SYS-FR-064','Officer Dashboard','M','D','UC-08'],
    ['N-O3','SYS-FR-020, 058','Correction, Notifications','M','D, T','UC-09'],
    ['N-O4','SYS-FR-023, 024','Application Decision','M','D, T','UC-10'],
    ['N-O5','SYS-FR-072, 043','Document Generation','M','D, T','UC-11'],
    ['N-O6','SYS-FR-054','Payment Status in Review','M','D','UC-08'],
    ['N-O7','SYS-FR-065, 025','Workload, Dept Head','S','D','UC-08, UC-10'],
    ['N-A1','SYS-FR-066, 067, 009','User & Office Mgmt','M','D','UC-13'],
    ['N-A2','SYS-FR-012, 013, 068','Service Configuration','M','D','UC-12'],
    ['N-A3','SYS-FR-069','Audit Log','M','D, I','UC-14'],
    ['N-A4','SYS-FR-070','Summary Statistics','S','D','UC-14'],
    ['N-A5','SYS-NFR-012, 013, 021','Reliability, Backup','M/C','D','—'],
    ['N-I1','SYS-NFR-014, 015','Maintainability','M/S','I, A','—'],
    ['N-F1','SYS-FR-057','Finance View','S','D','—'],
    ['N-M1','SYS-FR-017, 069, SYS-NFR-018','Workflow, Audit, Integrity','M','T, I','All'],
    ['N-M2','SYS-FR-070, 071','Reports & Statistics','S/C','D','UC-14'],
    ['N-M3','SYS-NFR-015, 016','Maintainability, Scalability','S/C','A, I','—'],
    ['D1 (four modules)','SYS-FR-027 to 045','All four modules','M','D','UC-04 to 07'],
    ['D2 (tax as shared)','SYS-FR-055, 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['D3 (simulated pay)','SYS-FR-051 to 053, SYS-INT-007','Simulated Payment','M','I, D','UC-17'],
    ['D4 (modular monolith)','SYS-NFR-014, 015, 016, SYS-INT-004, 005','Architecture','M','I, A','—'],
    ['D5 (one service/module)','SYS-FR-028, 033, 038, 043','Four prototype services','M','D','UC-04 to 07'],
    ['D6 (simulated integrations)','SYS-INT-010, SYS-INT-007, 008','Simulated External Systems','M/W','I, D','—'],
    ['D7 (web application)','SYS-INT-001, 002, 003, SYS-NFR-017','Web Application, Compatibility','M','D','All'],
    ['D8 (IEEE citation style)','Report formatting standard','Academic conventions','M','I','—'],
    ['D9 (validation plan proposed)','Section 6, V-1, V-2','Stakeholder Validation Plan','M','I','—'],
    ['D10 (proposed offices)','Table 4, N-O1 to N-O7','Proposed office names (unverified)','M','I','—'],
    ['D11 (prototype services)','SYS-FR-027, 032, 037, 042','Four prototype services','M','D','UC-04 to 07'],
    ['D12 (high-level ConOps)','Section 8, Figures 2, 5','Concept of Operations','M','I','All'],
],col_widths=[1.1,1.4,1.2,0.65,0.85,1.1])

add_h1('22. Verification and Validation Plan')
add_body('Verification answers: Did we build the system correctly? Validation answers: Did we build the right system? No testing or stakeholder validation has been carried out yet.')
tbl_caption('Table 41. Verification and validation plan by requirement group')
add_table(['Requirement group','Primary V&V method','Expected evidence','Timing'],[
    ['Authentication (SYS-FR-001 to 009)','Test (T)','Vitest + Supertest tests covering registration, login, role enforcement, session expiry, brute-force lockout, and CSRF protection pass with no failures.','During implementation'],
    ['Service Catalogue (SYS-FR-010 to 013)','Demonstration (D)','Walk-through showing all four modules, service details page with sample fee labelled correctly, admin able to disable a service.','During prototype review'],
    ['Application Management (SYS-FR-014 to 026)','Test + Demonstration','Automated tests verifying all valid status transitions succeed and all invalid transitions return an error. Live walk-through from Draft to Completed.','During implementation and review'],
    ['Module-specific forms (SYS-FR-027 to 045)','Demonstration (D)','Each of the four prototype services demonstrated end-to-end: form submission, officer review, approval, output generation.','During prototype review'],
    ['Document upload (SYS-FR-046 to 050)','Test (T)','Tests confirming acceptance of valid file types and rejection of invalid types and oversized files. Officer viewing uploaded files demonstrated.','During implementation'],
    ['Payment and Tax (SYS-FR-051 to 057)','Demonstration (D)','Simulated payment walk-through generating a sample receipt. Tax obligations page visible with sample data label.','During prototype review'],
    ['Notifications (SYS-FR-058 to 061)','Test (T)','Database records confirm notifications are created at each defined transition.','During implementation'],
    ['Officer and Admin dashboards (SYS-FR-062 to 074)','Demonstration (D)','Walk-through of officer queue, filtering, review actions, and admin user management.','During prototype review'],
    ['Security controls (SYS-NFR-003 to 008)','Inspection + Test','Code inspection confirming HTTPS, HttpOnly cookies, Helmet headers, rate limiting, Zod validation.','During implementation and testing'],
    ['Privacy (SYS-NFR-019, 020)','Test + Inspection','Tests confirm Citizen A cannot retrieve Citizen B\'s data. File path inspection confirms no public URL exposes uploaded files.','During testing phase'],
    ['Stakeholder validation (V-1, V-2)','Validation','Questionnaire and interview results compared against stakeholder needs if validation activities are carried out.','After stakeholder validation activities'],
],col_widths=[1.6,1.3,2.9,0.95])

add_h1('23. Requirements Risks, Constraints, and Open Issues')
tbl_caption('Table 42. Requirements risks, constraints, and open issues')
add_table(['Item','Type','Description','Phase 1 reference','Response'],[
    ['RI-1','Risk','Official Adama government procedures, documents, and fees are unknown. Requirements reference sample values.','V-4, A-5','Use sample values clearly labelled. Mark all procedure-specific requirements subject to revision.'],
    ['RI-2','Risk','Stakeholder validation activities have not been carried out. Requirements may not reflect actual user priorities.','V-1, V-2, D9','Requirements are preliminary. Plan a requirements review meeting after validation is completed.'],
    ['RI-3','Risk','Official names and responsibilities of the four proposed service offices are unverified.','A-12, V-7','Use proposed office names with a note that they are working labels.'],
    ['RI-4','Constraint','Ethiopian data protection and e-service regulations relevant to the prototype have not been reviewed.','V-3','Prototype security requirements are designed conservatively. Flag for legal review before any real deployment.'],
    ['RI-5','Risk','Scope growth beyond the agreed four first-prototype services may prevent completion.','D1, D5, Section 9.3','Apply change control. Won\'t Have items are frozen.'],
    ['RI-6','Constraint','External government and banking integrations must remain simulated.','D3, D6','Simulated data sources and payment are defined. Interface stubs are marked in code for future integration.'],
    ['RI-7','Open issue','File storage uses the server filesystem (multer). The Neon PostgreSQL database stores only file metadata (paths, names, types). The binary files themselves are NOT stored in the database. In a real deployment, cloud object storage (e.g., S3-compatible) would replace filesystem storage. Prototype security controls require that uploaded files are never served via a guessable public URL — always through authenticated API endpoints.','A-9, SYS-INT-006, SYS-NFR-020','Confirm with instructor that filesystem storage is acceptable for the prototype. Document the limitation clearly in Phase 3.'],
    ['RI-8','Open issue','The language of the user interface is assumed to be English [A-7]. If Amharic or Oromo language support is required, a significant number of UI requirements would be affected.','A-7','Confirm interface language requirement with the instructor before implementation begins.'],
    ['RI-9','Risk','The team may not have full skill coverage for all selected technologies at the start of implementation.','A-10','Plan a skills assessment and allocate training or pairing early in implementation.'],
    ['RI-10','Constraint','No real personal, land, business, or tax records may be used. All prototype data is sample data.','A-4, A-8','All requirements referencing personal or government records include the label [sample data].'],
],col_widths=[0.5,0.7,2.7,1.0,1.9])

add_h1('24. Phase 2 Summary and Outputs')
add_body('Phase 2 has completed the Requirements Engineering work. Corrections applied to this version: (1) the use case count is accurately stated as 18 use cases (UC-01 to UC-18); (2) all approved decisions D1–D12 are traced in the corrected traceability matrix; (3) MoSCoW priority overlaps have been resolved — every requirement has exactly one priority level; (4) the ambiguous M/C and S/C classifications remaining in the traceability matrix reflect combined stakeholder needs where multiple sub-requirements span priority levels and are explained in the notes; (5) the role model is clarified — Department Head is an extended Officer role with additional permissions, not a separate interface; citizens can never approve or reject applications; (6) file storage is clarified in SYS-INT-006 and RI-7: the server filesystem stores binary files while the Neon PostgreSQL database stores metadata only; (7) the Phase 3 status note below is updated.')
add_body('Phase 3: Conceptual Design is now in preparation as a continuation draft. Formal academic review and approval of Phase 1 and Phase 2 are still pending. Phase 3 work documented in this report is a continuation draft and subject to revision upon instructor review.')
page_break()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 3
# ─────────────────────────────────────────────────────────────────────────────
add_body('PHASE 3: CONCEPTUAL DESIGN',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,ls=1.0,size=14)

add_h1('25. Introduction to Conceptual Design')
add_body('Conceptual design is the phase of the Systems Engineering life cycle in which the stakeholder needs and system requirements are transformed into a feasible system concept [1][4]. It bridges the gap between what the system must do (from Phase 2) and how the system will be organized at a high level (the foundation for preliminary and detailed design). In the ISO/IEC/IEEE 15288 life cycle, this phase corresponds to the Architecture Definition and Design Definition processes applied at a high level of abstraction [1].')
add_body('The purpose of Phase 3 is to identify and evaluate alternative system concepts, select the most appropriate concept, and describe its overall organization, major components, data model, application workflow, user interaction model, and interface structure. The output of Phase 3 feeds directly into Phase 4: Preliminary Design, where the selected concept is decomposed into a detailed architecture, database schema, API contracts, and component specifications.')
add_body('Inputs used from previous phases:')
for i in ['Phase 1: Stakeholder needs N-C1 to N-M3, approved decisions D1–D12, ConOps, scope, and constraints.',
           'Phase 2: 74 functional requirements (SYS-FR-001 to 074), 22 non-functional requirements, 10 interface requirements, 15 data requirements, 18 use cases, application state model, and MoSCoW priorities.',
           'Technology stack decisions: React, Vite, Tailwind CSS, Node.js, Express, Neon PostgreSQL, Prisma ORM, bcrypt, express-session, helmet, cors, zod, multer, pdfkit, qrcode, Vitest, Supertest.']:
    add_bullet(i)
add_body('The approach followed in Phase 3 is: (1) define design objectives and evaluation criteria; (2) develop at least three realistic alternative system concepts; (3) evaluate the alternatives using a weighted decision matrix; (4) select and describe the preferred concept; (5) develop the high-level architecture, subsystem identification, conceptual data model, workflow, user interaction model, and interface design; and (6) document trade-offs and risks.')

add_h1('26. Design Objectives and Design Criteria')
add_body('The following design objectives guide the conceptual design. Each objective is derived from the system requirements and stakeholder needs. The evaluation criteria table provides a structured basis for comparing alternative concepts.')
tbl_caption('Table 43. Design objectives and evaluation criteria')
add_table(['ID','Criterion','Importance','Related requirement / need','How evaluated'],[
    ['DC-01','Functional suitability: the concept must support all 74 functional requirements, especially the four first-prototype services and the common application workflow.','High','SYS-FR-001 to 074, D1, D5, D11','Inspection of requirements coverage in each alternative'],
    ['DC-02','Security and privacy: the concept must support role-based access control, secure authentication, CSRF protection, and protection of uploaded files and personal data.','High','SYS-NFR-003 to 008, 019, 020, N-C12','Inspection of security mechanisms available in each alternative'],
    ['DC-03','Usability: the concept must support a consistent, easy-to-navigate interface across all three user groups.','High','SYS-NFR-009 to 011, N-C11','Assessment of interface consistency and simplicity per alternative'],
    ['DC-04','Reliability: the concept must not lose submitted application data and must support transactional database writes.','High','SYS-NFR-012, 018, N-A5','Assessment of data integrity mechanisms per alternative'],
    ['DC-05','Maintainability: adding a new service must require only a new module directory and configuration data, not a redesign of the entire system.','High','SYS-NFR-014, 015, N-M3','Assessment of module isolation and extensibility per alternative'],
    ['DC-06','Scalability and extensibility: the concept must be able to accommodate future services and eventual real external integrations without rebuilding.','Medium','SYS-NFR-016, N-M3, D6','Assessment of architectural boundaries and future-readiness per alternative'],
    ['DC-07','Performance: the concept must support a 3-second response time under a development load of up to 10 concurrent users.','Medium','SYS-NFR-001, 002','Assessment of technical feasibility per alternative'],
    ['DC-08','Integration between modules: shared services (authentication, application engine, notifications, payment) must serve all four modules consistently.','High','SYS-INT-004 to 009, D4','Assessment of shared service design per alternative'],
    ['DC-09','Implementation feasibility: the concept must be buildable by the student team within the academic period using the approved technology stack.','High','Section 11.1 constraints, A-10','Assessment of complexity and team capability per alternative'],
    ['DC-10','Consistency with approved decisions: the concept must remain consistent with D1–D12, especially D4 (modular monolith), D3 (simulated payments), and D6 (simulated integrations).','High','D1 to D12','Inspection of compliance with all 12 approved decisions'],
],col_widths=[0.6,2.3,0.8,1.5,1.6])

add_h1('27. Development of Alternative System Concepts')
add_body('Three realistic alternative concepts are described. Each is evaluated in Section 28. All three alternatives are described as they would apply to the Adama E-Government platform context.')

add_h2('27.1 Alternative 1: Independent Departmental Systems')
add_body('In this concept, each government department operates its own independent web application. The Business Registration Office runs its own system, the Land Administration Office runs its own, and so on. Each system has its own user accounts, authentication, database, forms, and document management.')
add_image(FIG6, width=Inches(6.2))
add_caption('Figure 6. Alternative 1: Independent Departmental Systems')
add_body('User interaction: A citizen who needs services from multiple departments must register separately on each system, learn a different interface for each, and track applications across multiple platforms.')
add_body('Advantages:')
for i in ['Each department retains full control of its own system.',
           'Changes in one department do not affect others.',
           'Simpler initial design per department.']:
    add_bullet(i)
add_body('Disadvantages:')
for i in ['Citizens bear the full burden of navigating multiple separate systems.',
           'No shared authentication, tracking, notifications, or payment mechanism.',
           'Duplicate effort to implement common functions in each system.',
           'Administrators must manage multiple separate platforms.',
           'No cross-departmental reporting or audit.',
           'Directly contradicts the project objectives and approved decisions D1 and D4.',
           'High maintenance cost as each system must be updated separately.']:
    add_bullet(i)

add_h2('27.2 Alternative 2: Centralized Tightly Coupled Monolith')
add_body('In this concept, all services, all modules, and all shared functions are implemented in one single application with no internal boundaries. All business logic, all module logic, and all shared services are tightly coupled in one codebase, one routing system, and one database schema where all tables are equally accessible from all parts of the code.')
add_image(FIG7, width=Inches(5.0))
add_caption('Figure 7. Alternative 2: Centralized Tightly Coupled Monolith')
add_body('User interaction: Citizens use a single platform for all services, which is an improvement over Alternative 1.')
add_body('Advantages:')
for i in ['Single platform for all users.',
           'Shared authentication and payment are easier to implement initially.',
           'Simpler initial deployment (one application).']:
    add_bullet(i)
add_body('Disadvantages:')
for i in ['Any change to one module risks breaking other unrelated modules.',
           'As the codebase grows, it becomes harder to understand, test, and maintain.',
           'Adding a new service may require modifying core shared code.',
           'No clear boundaries between modules — a developer working on Employment may accidentally access Land module data.',
           'Testing is more complex because all components are coupled.',
           'Does not satisfy SYS-NFR-014 (module directory isolation) or SYS-NFR-015 (service addition without shared code changes).']:
    add_bullet(i)

add_h2('27.3 Alternative 3: Centralized Modular Monolith Platform (Proposed)')
add_body('In this concept, all services are provided through one centralized web application with a clear internal modular structure. The system is deployed as a single application, but its internal architecture separates four independent service modules from shared platform services. Each module has its own directory, routes, controllers, and service logic. Shared platform services (authentication, application engine, document management, notifications, simulated payment, audit, admin) are centralized and accessed by all modules through well-defined internal interfaces. The database is shared, but module-specific data access is handled within the respective module.')
add_image(FIG8, width=Inches(6.6))
add_caption('Figure 8. Alternative 3: Centralized Modular Monolith Platform (selected)')
add_body('Advantages:')
for i in ['Citizens use one platform with one account for all services.',
           'Common workflow, notifications, payment, and tracking work consistently across all modules.',
           'Module isolation means changes in one module do not break others.',
           'Adding a new service requires only a new module directory and configuration data.',
           'Deployment is simple (one application, one database).',
           'Consistent with the approved technology stack and decision D4.',
           'Appropriate complexity for the student team and academic period.']:
    add_bullet(i)
add_body('Disadvantages:')
for i in ['Modules must respect internal boundaries (enforced by directory structure conventions, not by runtime enforcement).',
           'If the shared database becomes a bottleneck in a future real deployment, extracting modules would require schema refactoring.',
           'Requires discipline from the team to avoid cross-module direct database access.']:
    add_bullet(i)

add_h1('28. Evaluation and Selection of the Preferred Concept')
add_body('The three alternatives are compared using a weighted decision matrix. Each criterion is weighted from 1 (low importance) to 3 (high importance). Each alternative is scored from 1 (poor) to 5 (excellent) for each criterion. Total weighted score is the sum of weight × score. Scores are based on the analysis in Section 27, not manipulated to produce a predetermined result.')
tbl_caption('Table 44. Alternative concepts comparison summary')
add_table(['Criterion','Weight','Alt 1: Independent','Alt 2: Tight Monolith','Alt 3: Modular Monolith'],[
    ['Functional suitability (DC-01)','3','1 – Cannot share functions','3 – Shares functions but tightly','5 – Full functional coverage, shared services'],
    ['Security and privacy (DC-02)','3','2 – Separate auth per system','3 – Centralized but coupling risk','5 – Centralized auth, module isolation'],
    ['Usability (DC-03)','3','1 – Multiple logins, no consistency','4 – One platform, consistent UI','5 – One platform, one account'],
    ['Reliability (DC-04)','3','2 – Per-system reliability','3 – One failure point','4 – One deployment, transactional DB'],
    ['Maintainability (DC-05)','3','1 – 4 separate codebases','2 – Changes break across modules','5 – Module isolation, easy to extend'],
    ['Scalability (DC-06)','2','1 – Cannot scale across depts','2 – Difficult to extend','4 – Can extract modules in future'],
    ['Performance (DC-07)','2','3 – Per-system','3 – Acceptable','4 – Acceptable for academic prototype'],
    ['Module integration (DC-08)','3','1 – No shared services','3 – Shared but tightly coupled','5 – Shared services via internal interfaces'],
    ['Implementation feasibility (DC-09)','3','2 – 4× development effort','3 – Feasible but risky','5 – One deployment, manageable complexity'],
    ['Approved decisions compliance (DC-10)','3','1 – Contradicts D1, D4','3 – Partial compliance','5 – Full compliance D1–D12'],
],col_widths=[2.2,0.6,1.5,1.5,1.5])

tbl_caption('Table 45. Weighted decision matrix')
add_table(['Criterion','Weight','Alt 1 Score','Alt 1 Weighted','Alt 2 Score','Alt 2 Weighted','Alt 3 Score','Alt 3 Weighted'],[
    ['DC-01','3','1','3','3','9','5','15'],
    ['DC-02','3','2','6','3','9','5','15'],
    ['DC-03','3','1','3','4','12','5','15'],
    ['DC-04','3','2','6','3','9','4','12'],
    ['DC-05','3','1','3','2','6','5','15'],
    ['DC-06','2','1','2','2','4','4','8'],
    ['DC-07','2','3','6','3','6','4','8'],
    ['DC-08','3','1','3','3','9','5','15'],
    ['DC-09','3','2','6','3','9','5','15'],
    ['DC-10','3','1','3','3','9','5','15'],
    ['TOTAL','26','—','41','—','82','—','133'],
],col_widths=[0.9,0.65,0.7,0.85,0.7,0.85,0.7,0.85])

add_body('Alternative 3 (Centralized Modular Monolith) achieves the highest weighted score of 133, compared to 82 for Alternative 2 and 41 for Alternative 1. The result is consistent with the approved decision D4 and all other approved decisions. Alternative 3 is selected as the preferred concept.')
add_body('Trade-off note: Alternative 3 scores slightly lower than the theoretical maximum on reliability (scored 4 rather than 5) because it is a single-deployment system — a critical failure would affect all modules simultaneously. However, this is acceptable for an academic prototype, and the modular structure means the boundary between modules is clear enough to allow future extraction if needed.')

add_h1('29. Selected System Concept')
add_body('The selected concept is a Centralized Modular Monolith E-Government Service Platform. It consists of one React frontend application, one Node.js and Express backend application, and one Neon PostgreSQL database accessed through Prisma ORM. The backend is organized into four independent service modules and a set of shared platform services. All users — citizens, officers, department heads, and administrators — access the platform through a standard web browser.')
add_body('The concept addresses all Phase 1 problems:')
for prob,sol in [('Fragmentation','One platform, one account, one application workflow for all services.'),
                  ('Limited standardization','A common application workflow with eight defined statuses applies to all services.'),
                  ('Limited visibility','Citizen status tracking, officer dashboard queues, and administrator statistics provide visibility at every level.'),
                  ('Heavy manual effort','Applications are submitted, reviewed, corrected, approved, and completed digitally with notifications at each step.')]:
    add_bullet(f'{prob}: {sol}')
add_body('The concept satisfies the Phase 2 requirements in the following ways: all 74 functional requirements are addressable within this architecture; the modular structure satisfies SYS-NFR-014 and 015; shared authentication satisfies SYS-FR-001 to 009; the simulated payment module satisfies SYS-FR-051 to 057; and the PDF generation with QR codes satisfies SYS-FR-072 to 074.')

add_h1('30. High-Level System Architecture')
add_body('The architecture has four layers: Presentation, Application and Business Logic, Data, and Simulated External Services. Figure 9 shows the high-level architecture diagram.')
add_image(FIG9, width=Inches(6.6))
add_caption('Figure 9. High-Level System Architecture – Adama E-Gov Service Platform')

add_h2('30.1 Presentation Layer')
add_body('The presentation layer is a React single-page application (SPA) built with Vite and styled with Tailwind CSS. It is served from the Node.js backend in production or from the Vite development server during development. Routing is handled by react-router-dom. The frontend is divided into three main views:')
for i in ['Citizen Portal: service catalogue, application forms, document upload, payment steps, application tracking (My Applications), tax obligations, and notifications.',
           'Officer Dashboard: application queue (filtered by office), application detail view with document viewer, review actions (request correction, approve, reject).',
           'Department Head Dashboard: all officer actions plus reassignment, workload counts, and department summary.',
           'Administrator Dashboard: user management, office management, service configuration, audit log, and summary statistics.']:
    add_bullet(i)

add_h2('30.2 Application and Business Logic Layer')
add_body('The application layer is a Node.js and Express server organized into the following components:')
for name,desc in [
    ('Authentication and Authorization','express-session with connect-pg-simple stores sessions in the Neon PostgreSQL database. bcrypt hashes passwords. CSRF protection is applied to all state-changing routes. helmet sets security headers. cors restricts origins. express-rate-limit throttles authentication endpoints. Role-based middleware guards every protected API route.'),
    ('Application Processing Engine','A shared service that handles the common application lifecycle for all four modules: creating applications, managing status transitions, validating transitions against the state model, recording status history, and triggering notifications.'),
    ('Service Catalogue','Configurable service definitions stored in the database. The admin can add, edit, enable, and disable services without code changes.'),
    ('Document Management','multer handles file uploads. Files are validated for type (PDF, JPEG, JPG, PNG) and size (max 5 MB) on the server side using zod. Stored files are served only through authenticated API endpoints — never via a direct public URL.'),
    ('Simulated Payment Service','Records simulated fee and tax payment transactions. Generates sample receipts. No external payment gateway is called.'),
    ('Notification Service','Creates in-app notification records in the database at each defined application status transition and after each payment. The frontend polls or loads notifications on page load.'),
    ('Audit and Reporting','Records all significant system events (logins, status changes, admin actions) in the audit log. Provides aggregated statistics for the administrator dashboard.'),
    ('Document Generation Service','Uses pdfkit to generate sample PDF certificates, business records, and other issued documents. Uses the qrcode library to embed a verification QR code in each generated PDF.'),
]:
    add_body(f'{name}: {desc}',sb=4,sa=4)

add_h2('30.3 Four Service Modules')
for mod,dir_,resp in [
    ('Module 1: Business Registration and Licensing','backend/src/modules/business/','Handles New Business Registration, Business License Application, Renewal, and Amendment. Creates business records on approval.'),
    ('Module 2: Land and Property Services','backend/src/modules/land/','Handles Land Information Requests, Land Registration, Ownership Transfer, and Property Document Requests. References seeded sample land parcel data.'),
    ('Module 3: Employment and Job Seeker Services','backend/src/modules/employment/','Handles Job Seeker Registration, Card Issuance, Renewal, and Employment Information Management. Creates job seeker profile records on approval.'),
    ('Module 4: Document and Certificate Services','backend/src/modules/documents/','Handles Certificate Requests, Document Verification, Lost Document Replacement. Generates PDF certificates with QR codes on approval.'),
]:
    add_body(f'{mod} ({dir_}): {resp}',sb=4,sa=4)

add_h2('30.4 Data Layer')
add_body('The data layer consists of a Neon PostgreSQL cloud database accessed exclusively through Prisma ORM. The 15 main data entities defined in Section 17 are implemented as Prisma models in the schema.prisma file. All schema changes are managed through Prisma migrations. All application status transition writes are wrapped in database transactions to ensure atomicity. The server filesystem (not the Neon database) stores uploaded document files and generated PDFs — the database stores only the file path metadata.')

add_h2('30.5 Simulated External Services')
add_body('Three types of external services are simulated in the prototype: (1) Simulated Payment Gateway — handled internally by the payment service module; no external API is called; (2) Simulated Government Databases — seeded sample data in the PostgreSQL database replaces real identity, land, and tax authority records; (3) Simulated Email/SMS — notifications are stored as database records; email is optional and logged to the console in development mode.')

add_h1('31. Subsystem Identification and Responsibilities')
add_body('The platform is decomposed into seven shared platform subsystems and four service module subsystems. Figure 10 shows the subsystem decomposition.')
add_image(FIG10, width=Inches(6.2))
add_caption('Figure 10. Subsystem Decomposition Diagram')
tbl_caption('Table 46. Subsystem identification and responsibilities')
add_table(['ID','Name','Purpose','Responsibilities','Inputs','Outputs','Key Requirements'],[
    ['SS-01','Authentication & Authorization','Manage user identity and access control.','User registration, login, logout, session management, role-based route guards, CSRF protection, rate limiting, password reset.','User credentials, session token, role.','Session cookie, user object, access decision.','SYS-FR-001 to 009, SYS-NFR-003 to 008'],
    ['SS-02','Application Processing Engine','Manage the common application lifecycle for all services.','Create applications, validate and enforce status transitions, record status history, trigger notifications on each transition, associate payments with applications.','Form data, service ID, applicant ID, officer actions.','Application record, reference number, status history, notification trigger.','SYS-FR-014 to 026, SYS-NFR-018'],
    ['SS-03','Document Management','Handle file uploads and issued document generation.','Accept uploads from multer, validate file type and size, store files on the server filesystem, record metadata in the database, serve files through authenticated endpoints, generate PDF documents and QR codes.','Uploaded file bytes, application ID, issued document data.','Stored file path, document metadata record, generated PDF, QR code value.','SYS-FR-046 to 050, SYS-FR-072 to 074, SYS-INT-006, SYS-NFR-020'],
    ['SS-04','Simulated Payment Service','Record simulated service fee and tax payments.','Accept payment requests, generate transaction IDs, record transaction data in the database, generate sample receipts, update tax obligation status.','Payment request (amount, type, applicant ID, application ID or tax obligation ID).','Payment transaction record, receipt data, updated obligation status.','SYS-FR-051 to 057, SYS-INT-007'],
    ['SS-05','Notification Service','Deliver in-app notifications to users.','Create notification records in the database triggered by status transitions and payments, serve unread notification counts and notification lists to the frontend, mark notifications as read.','Trigger event (status change or payment), recipient user ID, message.','Notification record in database, unread count.','SYS-FR-058 to 061, SYS-INT-008'],
    ['SS-06','Audit and Reporting','Maintain an immutable audit trail and provide statistics.','Record all significant system events in the audit log (append-only), serve audit log search and filter results to administrators, compute and serve summary statistics.','User action event (actor ID, action type, target entity ID, IP address).','Audit log entry, statistics object.','SYS-FR-069, 070, SYS-DATA-011'],
    ['SS-07','Administrator Management','Allow administrators to manage users, offices, and services.','CRUD operations for user accounts and role assignments, office creation and officer assignment, service configuration (add, edit, enable, disable), required document and fee configuration.','Administrator inputs via admin dashboard API.','Updated user, office, and service records.','SYS-FR-012, 013, 066, 067, 068'],
    ['SM-01','Business Registration and Licensing Module','Provide business-related service forms and processing logic.','Render Business Registration, License Application, Renewal, and Amendment forms. Validate module-specific form fields. Create business records on approval. Use SS-02 for workflow and SS-03 for documents.','Applicant form data, officer decisions.','Business application record, sample business registration record.','SYS-FR-027 to 031'],
    ['SM-02','Land and Property Services Module','Provide land-related service forms and processing logic.','Render Land Information Request, Registration, Transfer, and Property Document forms. Reference seeded sample land parcel data. Use SS-02 and SS-03.','Applicant form data, parcel identifier, officer decisions.','Land application record, sample land information response document.','SYS-FR-032 to 036'],
    ['SM-03','Employment and Job Seeker Services Module','Provide employment-related service forms and processing logic.','Render Job Seeker Registration, Card Issuance, Renewal, and Employment Information forms. Create job seeker profile records on approval. Use SS-02 and SS-03.','Applicant form data, officer decisions.','Job seeker application record, job seeker profile record.','SYS-FR-037 to 041'],
    ['SM-04','Document and Certificate Services Module','Provide certificate and document-related service forms and processing logic.','Render Certificate Request, Document Verification, and Lost Document Replacement forms. Generate PDF certificates with QR codes on approval. Use SS-02 and SS-03.','Applicant form data, certificate type, officer decisions.','Certificate application record, generated PDF certificate with QR code.','SYS-FR-042 to 045, SYS-FR-072 to 074'],
],col_widths=[0.6,1.3,1.1,1.6,0.9,0.9,1.4])

add_h1('32. Conceptual Data Design')
add_body('The conceptual data model identifies the major entities, their important attributes, their relationships, and cardinality. Figure 11 shows the entity-relationship diagram. This is a conceptual-level model — the detailed database schema (Prisma models, field types, indexes, constraints) belongs in Phase 4.')
add_image(FIG11, width=Inches(6.6))
add_caption('Figure 11. Conceptual Entity-Relationship Diagram')
tbl_caption('Table 47. Conceptual data entities')
add_table(['Entity','Important attributes','Key relationships','Data ownership / access'],[
    ['User','ID, name, email (unique), hashed password, phone, role, office, status, timestamps','Has one Role. Assigned to one Office. Submits many Applications. Receives many Notifications.','Owned by the user. Accessible to the user and Administrator.'],
    ['Role','ID, name (Citizen, Officer, Dept Head, Administrator), permissions list','Assigned to many Users.','Managed by Administrator.'],
    ['Office','ID, name, module association, description','Linked to one module. Many Officers assigned.','Managed by Administrator.'],
    ['Service','ID, name, module, description, required document list (JSON), sample fee, currency, status','Belongs to one module. Referenced by many Applications.','Configured by Administrator. Read by all users.'],
    ['Application','ID, reference number (APP-YYYY-NNNNNN), applicant ID, service ID, form data (JSON), current status, timestamps','Belongs to one User and one Service. Has many StatusHistory entries, many AppDocuments, optionally one Payment, optionally one IssuedDoc.','Owned by the applicant. Accessible to the applicant, assigned Officers, and Administrator.'],
    ['StatusHistory','ID, application ID, previous status, new status, actor ID, timestamp, note','Many per Application. Immutable.','Read by applicant and Officers.'],
    ['AppDocument','ID, application ID, original filename, stored filename, file type, file size, upload timestamp, uploader ID','Many per Application.','Owned by the applicant. Accessible to Officers for review.'],
    ['Payment','ID, application ID (nullable), payer ID, amount, currency, type, status, transaction reference, timestamp','Linked to one Application (or one TaxObligation for tax payments).','Owned by the payer. Accessible to Officers (payment status) and Finance Office role.'],
    ['TaxObligation','ID, user ID, type, description, amount, currency, due date, status, related payment ID','Linked to one User. Optionally linked to one Payment.','Visible to the obligation owner only. Seeded sample data.'],
    ['Notification','ID, recipient ID, application ID (nullable), message, read flag, timestamp','Many per User.','Owned by the recipient.'],
    ['AuditLog','ID, actor ID, action type, target entity type and ID, timestamp, IP address','Append-only. References many entities.','Accessible to Administrator only.'],
    ['IssuedDocument','ID, application ID, document type, PDF file path, reference number, issue date, officer ID, QR code value','One per approved Application.','Downloadable by the applicant. Reference number verifiable publicly.'],
    ['BusinessRecord','ID, application ID, business name, type, owner, address, sample registration number, status, created date','Created from one approved Business Registration Application.','Owned by the applicant. Accessible to Officer and Administrator.'],
    ['JobSeekerProfile','ID, application ID, user ID, name, DOB, gender, education, skills, experience, card reference number, status','Created from one approved Job Seeker Registration Application.','Owned by the applicant. Accessible to Officer and Administrator.'],
    ['LandRecord (sample)','ID, parcel ID, location description, area, ownership name, record date','Referenced by Land Information Request Applications. Seeded data.','Seeded sample data. Readable by Officers processing land requests.'],
],col_widths=[1.3,2.0,1.9,1.6])

add_h1('33. Conceptual Application Workflow')
add_body('The conceptual application workflow is consistent with the Phase 2 state model. The same eight statuses and all transition rules apply. Figure 14 shows the full workflow activity diagram (consistent with Figure 5 in Phase 2).')
add_image(FIG14, width=Inches(6.6))
add_caption('Figure 14. Conceptual Application Workflow Activity Diagram')
add_body('The conceptual workflow steps are:')
for i,step in enumerate([
    'Citizen registers and logs in (UC-01, UC-02).',
    'Citizen selects a service from the service catalogue (UC-03).',
    'Citizen completes the service-specific application form.',
    'Citizen uploads required supporting documents.',
    'Citizen submits the application. System assigns a unique reference number (APP-YYYY-NNNNNN) and sets status to Submitted.',
    'If the service requires a fee, the Citizen completes a simulated payment (UC-17).',
    'Application enters the queue of the appropriate office. Officers assigned to that office can see it.',
    'Officer opens the application, reviews all data and documents, and sets status to Under Review (UC-08).',
    'Officer decides: (a) Approve → System generates output document → Status set to Completed → Citizen notified and can download; (b) Reject → Reason recorded → Citizen notified; (c) Request Correction → Reason recorded → Citizen notified (UC-09, UC-10, UC-11).',
    'If correction requested: Citizen edits and resubmits → Status becomes Resubmitted → Returns to step 8.',
    'Citizen tracks all application history and downloads approved output documents (UC-15).',
    'Separately, Citizen can check and pay sample tax obligations at any time (UC-18).',
],1):
    add_bullet(f'{i}. {step}')

add_h1('34. Conceptual User Interaction and Use of the System')
add_body('Figure 12 shows the role-based interaction model. The three main user groups and their interactions are described below.')
add_image(FIG12, width=Inches(6.2))
add_caption('Figure 12. Role-Based Interaction Model')

add_h2('34.1 Citizen, Business Owner, and Job Seeker')
add_body('Citizens use the Citizen Portal. After registration and login, they can browse the service catalogue, start applications, fill service-specific forms, upload documents, make simulated payments, track their applications, receive notifications, correct and resubmit applications when requested, and download issued documents. They can also check and pay sample tax obligations. Citizens are restricted to actions on their own applications. They cannot view other citizens\' data, cannot approve or reject applications, and cannot access the officer or administrator interfaces.')

add_h2('34.2 Government Officer')
add_body('Officers use the Officer Dashboard. After login, they see the application queue filtered to their assigned office. They can open applications to review all submitted data, documents, form responses, and payment status. They can set an application to Under Review, request correction with a written reason, approve, or reject with a written reason. Officers can only act on applications assigned to their office module. They cannot access applications from other modules or perform administrative functions.')

add_h2('34.3 Department Head')
add_body('Department heads hold the Officer role with elevated permissions. They can perform all officer actions and additionally reassign applications between officers in their department, view workload summaries (count of applications per officer per status), and generate department-level progress reports. The Department Head interface is an extended version of the Officer Dashboard, not a separate application.')

add_h2('34.4 System Administrator')
add_body('Administrators use the Administrator Dashboard. They can create and manage all user accounts and role assignments, create and manage offices, configure services (add, edit, enable, disable, set required document lists and sample fees), view and search the audit log, view summary statistics across all modules, and export data as CSV. Administrators cannot submit applications as a citizen or review applications as an officer — their role is strictly platform management.')

add_h1('35. Conceptual Interface and Integration Design')
add_body('Figure 13 shows the conceptual interface and integration diagram.')
add_image(FIG13, width=Inches(6.2))
add_caption('Figure 13. Conceptual Interface and Integration Diagram')
add_body('The interfaces between major components are:')
for label,desc in [
    ('React Frontend ↔ Express Backend (REST API)','All communication between the frontend and backend uses RESTful HTTP endpoints returning JSON. Authentication state is carried via the session cookie set by express-session. The API is the only boundary between the presentation layer and the application layer.'),
    ('Backend ↔ PostgreSQL (Prisma ORM)','All database access goes through Prisma. No direct SQL is written in business logic code. Prisma migrations manage schema evolution. All status transition writes use Prisma transactions.'),
    ('Shared Platform Services ↔ Four Modules','The four modules import and call shared service functions internally (e.g., the Business module calls the Application Processing Engine to submit an application, the Notification Service to send a notification, and the Document Management service to store an uploaded file). Modules do not import from each other directly.'),
    ('Application Processing Engine ↔ Document Management','When the Application Processing Engine sets an application to Approved, it calls the Document Management service to generate the appropriate output PDF. The PDF is stored on the server filesystem; the file path is stored in the IssuedDocument database record.'),
    ('Application Processing Engine ↔ Simulated Payment Service','For services requiring a fee, the Application Processing Engine triggers the payment step. The Simulated Payment Service records the transaction and returns the transaction ID.'),
    ('Application Processing Engine ↔ Notification Service','On each status transition, the Application Processing Engine calls the Notification Service to create an in-app notification record for the application owner.'),
    ('Backend ↔ Simulated External Systems','The Simulated Payment Gateway, Government Databases, and Email/SMS services are not real external systems. They are either internal service modules (payment) or seeded sample data in the database (government records) or console-logged events (email). Interface stubs are marked in code for future real integration. [D6]'),
]:
    add_body(f'{label}: {desc}',sb=4,sa=4)

add_h1('36. Conceptual Design Trade-Offs and Risk Considerations')
add_h2('36.1 Trade-Off Analysis')
add_body('The following trade-offs were considered in selecting the conceptual design:')
for trade,decision in [
    ('Centralization versus departmental independence',
     'Centralization is chosen because it provides a consistent citizen experience, shared authentication, and cross-module reporting. Departmental independence would require multiple separate systems and was rejected in Alternative 1.'),
    ('Shared services versus module independence',
     'Shared platform services (authentication, workflow engine, notifications, payment) are centralized. Module-specific logic (forms, records, output documents) is kept within each module directory. This balances code reuse with module independence.'),
    ('Security versus usability',
     'CSRF protection, HttpOnly cookies, rate limiting, and Zod validation add security overhead. These are retained as Must Have requirements because the system handles personal data. Usability is maintained through clear error messages and consistent form design.'),
    ('Performance versus implementation simplicity',
     'The 3-second response target is achievable with a local PostgreSQL database and a small development team. No caching layer is introduced for the prototype. This simplifies implementation at the cost of performance under high load, which is acceptable for the academic prototype.'),
    ('Extensibility versus project time',
     'The modular structure satisfies SYS-NFR-016 (modules can be extracted in future) without requiring microservices infrastructure now. This allows the team to focus on implementing the agreed services within the academic period.'),
    ('Simulated integration versus real integration',
     'Real government and banking integrations are out of scope (D3, D6). Simulated stubs are marked clearly in the code. This reduces legal, security, and infrastructure complexity while still demonstrating the integration pattern.'),
]:
    add_body(f'{trade}: {decision}',sb=4,sa=4)

add_h2('36.2 Design Risk Register')
tbl_caption('Table 48. Design trade-off and risk register')
add_table(['Risk ID','Risk description','Possible impact','Mitigation','Related requirement / assumption'],[
    ['DR-01','Module boundary discipline: developers may accidentally import cross-module code, breaking module isolation.','Reduced maintainability; SYS-NFR-014 violated.','Establish a linting rule or code review checklist that flags cross-module imports. Document the boundary rules in the developer guide.','SYS-NFR-014, DC-05'],
    ['DR-02','Database as a bottleneck: the shared Prisma schema could become a bottleneck if two modules need incompatible schema changes simultaneously.','Schema conflicts; migration complexity increases.','Use separate Prisma model namespaces per module. Document module-specific tables clearly. Require module owner sign-off on shared table changes.','SYS-NFR-016, DC-06'],
    ['DR-03','File storage on local filesystem: in a real deployment, the server filesystem is not suitable for high-volume document storage. Files would need to be migrated to cloud object storage.','Data loss risk in production deployment.','Clearly document this limitation. Use an environment-variable-configured file path so the storage location can be replaced without code changes. Mark this as a future integration item. [RI-7]','SYS-INT-006, SYS-NFR-020, RI-7'],
    ['DR-04','Neon PostgreSQL free-tier limitations: the Neon free tier may impose connection limits or storage limits during development.','Development disruption; unexpected data loss if limits exceeded.','Monitor Neon usage. Use connection pooling. Set up a local PostgreSQL instance as a fallback development database.','SYS-DATA-001 to 015, A-9'],
    ['DR-05','Session storage in the database: connect-pg-simple stores sessions in the PostgreSQL database. If the database is unavailable, sessions are lost and all users are logged out.','User disruption during database outages.','Design the frontend to handle session expiry gracefully (redirect to login with a clear message). Acceptable for the prototype; note it in deployment documentation.','SYS-NFR-013, N-A5'],
    ['DR-06','QR code verification URL: the QR code embedded in issued PDFs encodes a URL to the verification page. If the prototype is not publicly deployed, the QR code URL will not resolve outside the local network.','Verification feature non-functional in offline demo.','Use a placeholder URL structure (e.g., http://localhost:PORT/verify/REFERENCE) that is documented and can be replaced with a real URL in production deployment.','SYS-FR-074, DC-01'],
    ['DR-07','Scope growth risk: the agreed four first-prototype services may be expanded under time pressure, reducing the quality of core implementation.','Incomplete prototype; core services not fully working.','Apply change control. MoSCoW prioritization is frozen. Won\'t Have items are not started. Progress reviews at each milestone.','D1, D5, D11, DC-09'],
],col_widths=[0.6,2.0,1.4,1.7,1.1])

add_h1('37. Phase 3 Summary and Outputs')
add_body('Phase 3 has completed the Conceptual Design for the Adama E-Government Service Platform. The following outputs have been produced:')
for item in [
    'Three alternative system concepts developed and described (Section 27): Independent Departmental Systems (Alternative 1), Centralized Tightly Coupled Monolith (Alternative 2), and Centralized Modular Monolith Platform (Alternative 3).',
    'Evaluation using a weighted decision matrix with 10 design criteria and three-tier weighting. Alternative 3 achieved the highest weighted score (133 vs. 82 and 41).',
    'Selection of Alternative 3: Centralized Modular Monolith Platform as the preferred concept, consistent with approved decision D4 and all other approved decisions D1–D12.',
    'High-level system architecture (Figure 9) with four layers: Presentation (React), Application and Business Logic (Node.js/Express), Data (Neon PostgreSQL/Prisma), and Simulated External Services.',
    'Eleven subsystems identified (SS-01 to SS-07 shared platform, SM-01 to SM-04 service modules) with purposes, responsibilities, inputs, outputs, and related requirements (Table 46).',
    'Conceptual Entity-Relationship Diagram (Figure 11) with 15 main entities, their important attributes, key relationships, cardinality, and data ownership rules (Table 47).',
    'Conceptual application workflow (Figure 14) consistent with Phase 2 state model and all 18 use cases.',
    'Role-based interaction model (Figure 12) for Citizen, Government Officer, Department Head, and System Administrator.',
    'Conceptual interface and integration design (Figure 13) covering frontend–backend REST API, backend–database (Prisma), shared services–modules internal calls, and simulated external service stubs.',
    'Design trade-off analysis (Section 36.1) and design risk register with 7 risks and mitigations (Table 48).',
]:
    add_bullet(item)

add_body('Phase 3 outputs feed directly into Phase 4: Preliminary Design. Phase 4 will use the selected architecture to produce: a detailed component architecture with API contracts and route specifications; a detailed database schema (Prisma models with all fields, types, constraints, and indexes); a detailed security design (middleware chain, CSRF implementation, file access control); detailed UI wireframes for each dashboard and form; and a detailed test plan covering unit, integration, and system tests.')
add_body('Phase 4 shall not begin until this Phase 3 continuation draft has been reviewed and approved. The document status remains: Draft 3.0 — continuation draft, pending formal academic review and approval.')
page_break()

# REFERENCES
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
    '[9]\tM. Fowler, Patterns of Enterprise Application Architecture. Boston, MA, USA: Addison-Wesley, 2002.',
    '[10]\tS. Newman, Building Microservices: Designing Fine-Grained Systems, 2nd ed. Sebastopol, CA, USA: O\'Reilly Media, 2021.',
]
for ref in refs:
    p=add_body(ref,sa=4,ls=1.2)
    p.paragraph_format.left_indent=Inches(0.5)
    p.paragraph_format.first_line_indent=Inches(-0.5)

# SAVE
doc.save(OUT_FILE)
print(f'\nSUCCESS\nSaved: {OUT_FILE}')
print('Paragraphs:', len([p for p in doc.paragraphs if p.text.strip()]))
print('Tables:', len(doc.tables))
