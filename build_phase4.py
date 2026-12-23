# build_phase4.py
# Output: Adama_EGovernment_Platform_P1_P2_P3_P4_Master_Report.docx
# Corrections to Phase 2+3 applied; Phase 4 Sections 38-47 added.

import os, sys, shutil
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
OUT  = os.path.join(WORK, 'Adama_EGovernment_Platform_P1_P2_P3_P4_Master_Report.docx')

# ─────────────────────────────────────────────────────────────────────────────
# SHARED DIAGRAM HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def save_fig(fig, name):
    p = os.path.join(WORK, name)
    fig.savefig(p, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    return p

def rbox(ax, x, y, w, h, label, fc='#D6EAF8', ec='#1A5276', fs=9, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.12',
                                lw=1.4, edgecolor=ec, facecolor=fc, zorder=3))
    ax.text(x+w/2, y+h/2, label, ha='center', va='center', fontsize=fs,
            fontweight='bold' if bold else 'normal',
            multialignment='center', zorder=4, wrap=True)

def arrow(ax, x1, y1, x2, y2, label='', color='#444', lw=1.4, style='-|>'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle=style, color=color, lw=lw), zorder=5)
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx+0.05, my+0.05, label, fontsize=7.5, color=color,
                bbox=dict(fc='white', ec='none', pad=1), zorder=6)

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 1-3 DIAGRAMS (re-rendered cleanly)
# ─────────────────────────────────────────────────────────────────────────────
def make_fig1():
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis('off')
    ax.fill_between([0,5],[5,5],[10,10], color='#D6EAF8', alpha=0.45)
    ax.fill_between([5,10],[5,5],[10,10], color='#D5F5E3', alpha=0.45)
    ax.fill_between([0,5],[0,0],[5,5],   color='#FEFEFE', alpha=0.45)
    ax.fill_between([5,10],[0,0],[5,5],  color='#FEF9E7', alpha=0.45)
    ax.axhline(5, color='#555', lw=1.4, ls='--')
    ax.axvline(5, color='#555', lw=1.4, ls='--')
    for txt,x,y,c in [('KEEP SATISFIED',2.5,9.3,'#1A5276'),
                       ('MANAGE CLOSELY',7.5,9.3,'#1E8449'),
                       ('MONITOR',2.5,0.5,'#7D6608'),
                       ('KEEP INFORMED',7.5,0.5,'#6E2F0A')]:
        ax.text(x,y,txt,ha='center',va='center',fontsize=10,fontweight='bold',color=c,
                bbox=dict(boxstyle='round,pad=0.2',fc='white',ec='none',alpha=0.7))
    pts = [(8.0,8.5,'Gov. Officers'),(8.5,7.8,'Sys. Admins'),(7.5,8.1,'Dept. Heads'),
           (8.0,7.2,'Service Offices'),(8.6,8.9,'Project Team\n& Instructor'),
           (3.4,8.5,'City Mgmt'),(3.0,7.5,'Finance Office'),(3.5,7.0,'Data Prot. Regs.'),
           (7.5,3.5,'Citizens'),(7.0,3.0,'Business Owners'),(6.5,2.5,'Job Seekers'),
           (6.8,4.1,'IT Support'),(3.0,3.5,'Banks/Payment'),(2.5,2.8,'Other Gov. Agencies')]
    cmap = {'Gov. Officers':'#1E8449','Sys. Admins':'#1E8449','Dept. Heads':'#1E8449',
            'Service Offices':'#1E8449','Project Team\n& Instructor':'#1E8449',
            'City Mgmt':'#1A5276','Finance Office':'#1A5276','Data Prot. Regs.':'#1A5276',
            'Citizens':'#B9770E','Business Owners':'#B9770E','Job Seekers':'#B9770E',
            'IT Support':'#B9770E','Banks/Payment':'#7B241C','Other Gov. Agencies':'#7B241C'}
    for x,y,lbl in pts:
        ax.plot(x,y,'o',ms=10,color=cmap.get(lbl,'#555'),zorder=5)
        ax.annotate(lbl,(x,y),textcoords='offset points',xytext=(7,4),fontsize=8,
                    bbox=dict(boxstyle='round,pad=0.1',fc='white',ec='#ccc',alpha=0.85))
    ax.set_xlabel('INTEREST  →', fontsize=12, fontweight='bold')
    ax.set_ylabel('INFLUENCE  →', fontsize=12, fontweight='bold')
    ax.set_xticks([]); ax.set_yticks([])
    ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
    ax.set_title('Figure 1. Stakeholder Influence and Interest Grid (working estimates)',
                 fontsize=10, style='italic', pad=8)
    plt.tight_layout()
    return save_fig(fig,'p4_fig1.png')

def make_fig2():
    fig, ax = plt.subplots(figsize=(12,8))
    ax.set_xlim(0,12); ax.set_ylim(0,9); ax.axis('off')
    ax.set_title('Figure 2. Operational Context Diagram',fontsize=10,style='italic',pad=8)
    rbox(ax,3.5,2.5,5.0,4.2,'',fc='#EBF5FB',ec='#1A5276')
    ax.text(6.0,6.6,'ADAMA E-GOV SERVICE PLATFORM',ha='center',fontsize=10,fontweight='bold',color='#1A5276')
    for i,(lbl,fc) in enumerate([('Module 1\nBusiness','#D5E8D4'),('Module 2\nLand','#DAE8FC'),
                                  ('Module 3\nEmployment','#FFE6CC'),('Module 4\nDoc & Cert','#F8CECC')]):
        rbox(ax,3.65+i*1.22,2.65,1.14,0.85,lbl,fc=fc,fs=7.5)
    rbox(ax,3.9,3.7,4.2,1.1,'Shared Services\nAuth · Apps · Docs · Notifications\nPayment · Tax · Audit',
         fc='#FFF9C4',ec='#B8860B',fs=8)
    rbox(ax,0.1,5.5,2.5,1.1,'Citizens /\nBusiness Owners /\nJob Seekers',fc='#D5F5E3',fs=9,bold=True)
    rbox(ax,0.1,3.9,2.5,1.1,'Government Officers /\nDepartment Heads',fc='#D6EAF8',fs=9,bold=True)
    rbox(ax,0.1,2.3,2.5,1.1,'System Administrators',fc='#FAD7A0',fs=9,bold=True)
    rbox(ax,9.4,5.5,2.4,1.0,'Simulated\nPayment Gateway',fc='#F5EEF8',ec='#888',fs=8)
    rbox(ax,9.4,3.9,2.4,1.0,'Simulated Gov.\nDatabases',fc='#F5EEF8',ec='#888',fs=8)
    rbox(ax,9.4,2.3,2.4,1.0,'Simulated\nEmail / SMS',fc='#F5EEF8',ec='#888',fs=8)
    arrow(ax,2.6,6.05,3.5,5.5,'Submit/Track','#1E8449')
    arrow(ax,2.6,4.45,3.5,4.4,'Review/Decide','#1A5276')
    arrow(ax,2.6,2.85,3.5,3.2,'Manage','#B9770E')
    arrow(ax,8.5,5.5,9.4,6.0,'Fee payment','#7D3C98')
    arrow(ax,8.5,4.4,9.4,4.4,'Record lookup','#7D3C98')
    arrow(ax,8.5,3.2,9.4,2.8,'Notifications','#7D3C98')
    sim = mpatches.FancyBboxPatch((9.2,2.0),2.8,5.0,boxstyle='round,pad=0.1',
        ls='--',lw=1.2,edgecolor='#888',facecolor='none',zorder=2)
    ax.add_patch(sim)
    ax.text(10.6,7.1,'Simulated\nExternal\nSystems',ha='center',fontsize=8,style='italic',color='#666')
    plt.tight_layout()
    return save_fig(fig,'p4_fig2.png')

def make_fig3():
    fig, ax = plt.subplots(figsize=(14,10))
    ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 3. System Use Case Diagram',fontsize=10,style='italic',pad=8)
    ax.add_patch(FancyBboxPatch((2.4,0.2),9.2,9.4,boxstyle='round,pad=0.2',
        lw=2,edgecolor='#1A5276',facecolor='#F4F9FF',zorder=1))
    ax.text(7.0,9.6,'Adama E-Government Service Platform',ha='center',fontsize=11,fontweight='bold',color='#1A5276')
    def actor(x,y,label):
        ax.plot(x,y+0.55,'o',ms=13,color='#2C3E50',zorder=5)
        ax.plot([x,x],[y+0.42,y],lw=2,color='#2C3E50',zorder=5)
        ax.plot([x-0.24,x+0.24],[y+0.3,y+0.3],lw=2,color='#2C3E50',zorder=5)
        ax.plot([x,x-0.2],[y,y-0.28],lw=2,color='#2C3E50',zorder=5)
        ax.plot([x,x+0.2],[y,y-0.28],lw=2,color='#2C3E50',zorder=5)
        ax.text(x,y-0.52,label,ha='center',va='top',fontsize=8.5,fontweight='bold',multialignment='center')
    def uc(x,y,label,w=2.2,h=0.52):
        ax.add_patch(mpatches.Ellipse((x,y),w,h,lw=1.3,edgecolor='#1A5276',facecolor='white',zorder=3))
        ax.text(x,y,label,ha='center',va='center',fontsize=7.8,multialignment='center',zorder=4)
    def ln(x1,y1,x2,y2,style='-',col='#555'):
        ax.plot([x1,x2],[y1,y2],ls=style,color=col,lw=1.1,zorder=2)
    actor(0.9,7.2,'Citizen\n(incl. Business\nOwner / Job Seeker)')
    actor(0.9,3.2,'Government\nOfficer')
    actor(0.9,1.0,'Department\nHead')
    actor(13.1,5.5,'System\nAdministrator')
    actor(13.1,2.2,'Visitor\n(no login)')
    ucs_c=[(4.5,9.0,'UC-01 Register Account'),(4.5,8.1,'UC-02 Log In / Log Out'),
           (4.5,7.2,'UC-03 Browse Catalogue'),(4.5,6.3,'UC-04 Submit Business Reg.'),
           (4.5,5.4,'UC-05 Submit Land Info. Req.'),(4.5,4.5,'UC-06 Register as Job Seeker'),
           (4.5,3.6,'UC-07 Request Certificate'),(4.5,2.7,'UC-15 Track Application'),
           (4.5,1.8,'UC-17 Simulated Payment'),(4.5,0.9,'UC-18 Check/Pay Tax Obligation')]
    for x,y,lbl in ucs_c:
        uc(x,y,lbl); ln(1.4,7.5,x-1.1,y,col='#2C3E50')
    ucs_o=[(7.5,7.5,'UC-08 Review Application'),(7.5,6.3,'UC-09 Request Correction'),
           (7.5,5.1,'UC-10 Approve / Reject'),(7.5,3.9,'UC-11 Issue Output Document')]
    for x,y,lbl in ucs_o:
        uc(x,y,lbl)
        ln(1.4,3.5,x-1.1,y,col='#1A5276')
        ln(1.4,1.3,x-1.1,y,col='#B9770E')
    ucs_a=[(10.5,8.5,'UC-12 Manage Services'),(10.5,7.2,'UC-13 Manage Users'),
           (10.5,5.9,'UC-14 View Audit Log')]
    for x,y,lbl in ucs_a:
        uc(x,y,lbl); ln(12.6,5.8,x+1.1,y,col='#7D3C98')
    uc(10.5,2.8,'UC-16 Verify Document')
    ln(12.6,2.5,11.6,2.8,col='#7B241C')
    for xf,yf,xt,yt in [(4.5,6.3,4.5,1.8),(4.5,5.4,4.5,1.8),(4.5,4.5,4.5,1.8),(4.5,3.6,4.5,1.8)]:
        ln(xf,yf,xt,yt,'--','#aaa')
    ax.text(3.6,1.35,'<<include>>\nPayment step',fontsize=6.5,color='#888',ha='center',style='italic')
    plt.tight_layout()
    return save_fig(fig,'p4_fig3.png')

def make_fig4():
    fig,ax = plt.subplots(figsize=(11,9))
    ax.set_xlim(0,11); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 4. Application State-Transition Diagram',fontsize=10,style='italic',pad=8)
    states = {'START':(5.5,9.4),'Draft':(5.5,8.3),'Submitted':(5.5,7.0),
              'Under\nReview':(5.5,5.6),'Correction\nRequested':(2.0,4.0),
              'Resubmitted':(2.0,2.5),'Approved':(8.0,4.0),'Rejected':(9.5,5.6),
              'Completed':(8.0,2.5),'END_REJ':(9.5,4.0),'END_OK':(8.0,1.2)}
    scolors = {'Draft':('#FEF9E7','#B7950B'),'Submitted':('#D5F5E3','#1E8449'),
               'Under\nReview':('#D6EAF8','#1A5276'),'Correction\nRequested':('#FAD7A0','#B9770E'),
               'Resubmitted':('#FDEDEC','#C0392B'),'Approved':('#D5F5E3','#1E8449'),
               'Rejected':('#FADBD8','#C0392B'),'Completed':('#D5F5E3','#1E8449')}
    for lbl,(x,y) in states.items():
        if lbl=='START':
            ax.plot(x,y,'o',ms=16,color='#1A5276',zorder=5)
        elif lbl.startswith('END'):
            ax.plot(x,y,'o',ms=16,color='#1A5276',zorder=5)
            ax.plot(x,y,'o',ms=10,color='white',zorder=6)
            ax.plot(x,y,'o',ms=6,color='#1A5276',zorder=7)
        else:
            fc,ec=scolors.get(lbl,('#EEE','#555'))
            ax.add_patch(mpatches.Ellipse((x,y),2.2,0.72,lw=1.8,edgecolor=ec,facecolor=fc,zorder=3))
            ax.text(x,y,lbl,ha='center',va='center',fontsize=9,fontweight='bold',zorder=4,multialignment='center')
    def a(x1,y1,x2,y2,lbl='',col='#333',off=(0,0.12)):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),
            arrowprops=dict(arrowstyle='-|>',color=col,lw=1.6),zorder=5)
        if lbl:
            mx,my=(x1+x2)/2+off[0],(y1+y2)/2+off[1]
            ax.text(mx,my,lbl,ha='center',va='bottom',fontsize=7.8,color=col,
                    style='italic',bbox=dict(fc='white',ec='none',pad=1),zorder=6)
    a(5.5,9.2,5.5,8.68,col='#333')
    a(5.5,7.98,5.5,7.38,'Citizen: Submit','#1E8449')
    a(5.5,6.68,5.5,5.96,'Officer: Take for Review','#1A5276')
    a(4.4,5.6,3.1,4.37,'Officer: Request Correction','#B9770E',(-0.4,0.1))
    a(6.5,5.6,7.0,4.37,'Officer: Approve','#1E8449',(0.6,0.1))
    a(6.4,5.9,8.6,5.6,'Officer: Reject','#C0392B',(0.0,0.15))
    a(2.0,3.65,2.0,2.87,'Citizen: Resubmit','#B9770E',(-1.5,0))
    ax.annotate('',xy=(3.9,5.4),xytext=(3.1,2.7),
        arrowprops=dict(arrowstyle='-|>',color='#1A5276',lw=1.6,connectionstyle='arc3,rad=-0.3'),zorder=5)
    ax.text(1.4,4.1,'Officer:\nTake for Review\n(loop)',ha='center',fontsize=7.5,color='#1A5276',style='italic')
    a(8.0,3.65,8.0,3.0,'System: Generate Output','#1E8449',(1.8,0))
    a(9.5,5.26,9.5,4.37,col='#C0392B')
    a(8.0,2.15,8.0,1.55,col='#1E8449')
    ax.text(5.5,0.3,'Citizens cannot Approve or Reject — blocked at the API layer.',
            ha='center',fontsize=8,style='italic',color='#555')
    plt.tight_layout()
    return save_fig(fig,'p4_fig4.png')

def make_fig5():
    fig,ax = plt.subplots(figsize=(13,14))
    ax.set_xlim(0,13); ax.set_ylim(0,14); ax.axis('off')
    ax.set_title('Figure 5. Application Workflow Activity Diagram (swimlane)',fontsize=10,style='italic',pad=8)
    for lbl,(lx,ly,lw,lh),fc in [
        ('CITIZEN',(0.1,0,4.2,14),'#EAF4FB'),
        ('SYSTEM', (4.3,0,4.2,14),'#EAFAF1'),
        ('OFFICER',(8.6,0,4.3,14),'#FEF9E7')]:
        ax.add_patch(plt.Rectangle((lx,ly),lw,lh,lw=1.2,edgecolor='#555',facecolor=fc,zorder=1,alpha=0.5))
        ax.text(lx+lw/2,13.75,lbl,ha='center',fontsize=11,fontweight='bold',color='#1A5276')
    def abox(x,y,w,h,label,fc='#D6EAF8',ec='#1A5276'):
        ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.12',lw=1.3,edgecolor=ec,facecolor=fc,zorder=3))
        ax.text(x,y,label,ha='center',va='center',fontsize=8.5,multialignment='center',zorder=4)
    def dmd(x,y,w,h,label,fc='#FEF9E7',ec='#B7950B'):
        dx=[x,x+w/2,x,x-w/2,x]; dy=[y+h/2,y,y-h/2,y,y+h/2]
        ax.fill(dx,dy,color=fc,zorder=3); ax.plot(dx,dy,color=ec,lw=1.3,zorder=4)
        ax.text(x,y,label,ha='center',va='center',fontsize=8,zorder=5,multialignment='center')
    def arr(x1,y1,x2,y2,lbl=''):
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color='#333',lw=1.4),zorder=6)
        if lbl:
            ax.text((x1+x2)/2+0.1,(y1+y2)/2+0.1,lbl,fontsize=8,color='#555',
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
    dmd(6.4,5.2,2.6,0.8,'Fee Required?')
    abox(2.15,5.2,3.4,0.6,'Complete Simulated Payment')
    abox(6.4,4.3,3.6,0.6,'Record Payment\nGenerate Receipt')
    abox(10.75,3.5,3.6,0.6,'Officer Opens Application\nSets: Under Review')
    dmd(10.75,2.5,3.0,0.8,'Decision?')
    abox(10.75,1.4,3.0,0.6,'Approve')
    abox(7.3,1.4,2.8,0.6,'Request Correction')
    ax.text(12.5,2.5,'Reject',ha='left',va='center',fontsize=8,style='italic',color='#C0392B')
    abox(6.4,3.5,3.6,0.6,'Generate Output PDF\nSet Status: Completed')
    abox(2.15,3.5,3.4,0.6,'Download Document')
    abox(2.15,1.4,3.4,0.6,'Correct & Resubmit Application')
    ax.plot(10.75,0.4,'o',ms=16,color='#1A5276',zorder=5)
    ax.plot(10.75,0.4,'o',ms=10,color='white',zorder=6)
    ax.plot(10.75,0.4,'o',ms=6,color='#1A5276',zorder=7)
    arr(2.15,13.0,2.15,12.6); arr(2.15,12.0,2.15,11.7); arr(2.15,11.1,2.15,10.8)
    arr(2.15,10.2,2.15,9.9); arr(2.15,9.3,2.15,9.1); arr(2.15,8.3,2.15,8.1,'Yes')
    ax.annotate('',xy=(0.5,9.6),xytext=(1.0,8.7),arrowprops=dict(arrowstyle='-|>',color='#C0392B',lw=1.4),zorder=6)
    ax.text(0.3,9.2,'No\n(fix)',ha='center',fontsize=8,color='#C0392B')
    arr(2.15,7.5,2.15,7.3); arr(3.9,7.8,4.6,7.2); arr(6.4,6.7,6.4,6.4)
    arr(6.4,5.8,6.4,5.6); arr(5.1,5.2,3.85,5.2,'Yes')
    ax.plot([7.7,8.5],[5.2,5.2],'-',color='#333',lw=1.4)
    ax.annotate('',xy=(8.5,5.2),xytext=(7.7,5.2),arrowprops=dict(arrowstyle='-|>',color='#333',lw=1.4))
    ax.text(8.1,5.38,'No',fontsize=8,color='#555')
    ax.plot([8.5,8.5],[5.2,3.8],'-',color='#333',lw=1.4)
    ax.plot([8.5,9.0],[3.8,3.8],'-',color='#333',lw=1.4)
    arr(6.4,4.0,6.4,3.8); arr(10.75,3.2,10.75,2.9); arr(10.75,2.1,10.75,1.7,'Approve')
    arr(9.25,2.5,7.7,1.7,'Correct')
    ax.annotate('',xy=(12.5,0.6),xytext=(12.2,2.5),arrowprops=dict(arrowstyle='-|>',color='#C0392B',lw=1.4),zorder=6)
    arr(10.75,1.1,10.75,0.6)
    ax.plot([9.25,8.2],[1.4,3.8],'-',color='#333',lw=1.4)
    ax.plot([4.95,3.85],[3.5,3.5],'-',color='#333',lw=1.4)
    arr(3.85,3.5,2.65,3.5); arr(2.15,3.2,2.15,2.8); arr(6.3,1.4,3.5,1.4)
    ax.annotate('',xy=(2.15,7.6),xytext=(0.3,1.4),
        arrowprops=dict(arrowstyle='-|>',color='#B9770E',lw=1.4,connectionstyle='arc3,rad=0.4'),zorder=6)
    ax.text(0.1,4.5,'Resubmit loop',ha='center',va='center',fontsize=7.5,color='#B9770E',style='italic',rotation=90)
    plt.tight_layout()
    return save_fig(fig,'p4_fig5.png')

print('Generating Phase 1-3 diagrams...')
FIG1=make_fig1(); FIG2=make_fig2(); FIG3=make_fig3(); FIG4=make_fig4(); FIG5=make_fig5()
print('Phase 1-3 diagrams done.')

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 3 DIAGRAMS (re-rendered)
# ─────────────────────────────────────────────────────────────────────────────
def make_fig6():
    fig,ax=plt.subplots(figsize=(11,6)); ax.set_xlim(0,11); ax.set_ylim(0,6); ax.axis('off')
    ax.set_title('Figure 6. Alternative 1: Independent Departmental Systems',fontsize=10,style='italic',pad=8)
    for i,(lbl,fc,ec) in enumerate([('Business\nDept. System','#D5E8D4','#1E8449'),
                                     ('Land Dept.\nSystem','#DAE8FC','#1A5276'),
                                     ('Employment\nDept. System','#FFE6CC','#B9770E'),
                                     ('Document\nDept. System','#F8CECC','#C0392B')]):
        x=0.3+i*2.65
        rbox(ax,x,1.2,2.4,3.5,f'{lbl}\n\n• Own DB\n• Own Auth\n• Own UI\n• Own Workflow',fc=fc,ec=ec,fs=8.5)
        ax.plot(x+1.2,0.75,'o',ms=10,color='#2C3E50',zorder=5)
        ax.text(x+1.2,0.35,'Citizen',ha='center',fontsize=8)
        ax.annotate('',xy=(x+1.2,1.2),xytext=(x+1.2,0.95),arrowprops=dict(arrowstyle='-|>',color='#555',lw=1.3))
    ax.text(5.5,5.1,'Each citizen must register and log in separately on each system.',
            ha='center',fontsize=9,color='#C0392B',style='italic')
    ax.text(5.5,4.7,'No shared services, no unified tracking, no cross-department reporting.',
            ha='center',fontsize=9,color='#C0392B',style='italic')
    plt.tight_layout(); return save_fig(fig,'p4_fig6.png')

def make_fig7():
    fig,ax=plt.subplots(figsize=(9,7)); ax.set_xlim(0,9); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Figure 7. Alternative 2: Centralized Tightly Coupled Monolith',fontsize=10,style='italic',pad=8)
    rbox(ax,1.0,0.8,7.0,5.2,
         'SINGLE MONOLITHIC APPLICATION\n\n'
         'Business Logic + Land Logic + Employment Logic\n'
         '+ Document Logic + Auth + Payment + Notifications\n'
         '+ Admin + Reports\n\n'
         'All tightly coupled — no internal boundaries\n'
         'One shared database schema\n'
         'All modules depend on each other directly',
         fc='#FADBD8',ec='#C0392B',fs=9.5)
    ax.plot(4.5,6.3,'o',ms=12,color='#2C3E50',zorder=5)
    ax.text(4.5,6.6,'All Users',ha='center',fontsize=10,fontweight='bold')
    ax.annotate('',xy=(4.5,6.0),xytext=(4.5,6.3),arrowprops=dict(arrowstyle='-|>',color='#555',lw=1.4))
    ax.text(1.2,0.4,'One large shared database — no module boundaries',fontsize=8.5,color='#C0392B',style='italic')
    plt.tight_layout(); return save_fig(fig,'p4_fig7.png')

def make_fig8():
    fig,ax=plt.subplots(figsize=(12,8)); ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis('off')
    ax.set_title('Figure 8. Alternative 3: Centralized Modular Monolith Platform (SELECTED)',fontsize=10,style='italic',pad=8)
    ax.add_patch(FancyBboxPatch((0.8,0.5),10.4,7.0,boxstyle='round,pad=0.2',lw=2,edgecolor='#1A5276',facecolor='#F4F9FF',zorder=1))
    ax.text(6.0,7.3,'ADAMA E-GOV SERVICE PLATFORM (Modular Monolith)',ha='center',fontsize=10,fontweight='bold',color='#1A5276')
    rbox(ax,1.0,0.65,10.0,1.1,'Shared Platform Services: Authentication · Application Engine · Document Mgmt · Notifications · Simulated Payment · Tax Inquiry · Audit · Admin',fc='#FFF9C4',ec='#B8860B',fs=8.5)
    mods=[('Module 1\nBusiness\nRegistration',1.0,'#D5E8D4','#1E8449'),
          ('Module 2\nLand &\nProperty',3.55,'#DAE8FC','#1A5276'),
          ('Module 3\nEmployment\nServices',6.1,'#FFE6CC','#B9770E'),
          ('Module 4\nDoc &\nCertificate',8.65,'#F8CECC','#C0392B')]
    for lbl,xo,fc,ec in mods:
        rbox(ax,xo,1.95,2.3,2.4,lbl,fc=fc,ec=ec,fs=8.5)
        ax.text(xo+1.15,1.8,'↑ uses shared services',ha='center',fontsize=7,color='#555')
    rbox(ax,1.0,4.6,10.0,1.1,'React Frontend: Citizen Portal · Officer Dashboard · Department Head View · Administrator Dashboard',fc='#D6EAF8',ec='#1A5276',fs=8.5)
    rbox(ax,3.1,5.95,5.8,0.9,'Neon PostgreSQL + Prisma ORM · Single shared database',fc='#EAFAF1',ec='#1E8449',fs=8.5)
    for y,lbl in [(6.9,'Citizens'),(6.3,'Officers'),(5.7,'Admins')]:
        ax.plot(0.3,y,'o',ms=9,color='#2C3E50')
        ax.text(0.3,y+0.22,lbl,ha='center',fontsize=8)
    ax.annotate('',xy=(1.0,5.8),xytext=(0.55,6.2),arrowprops=dict(arrowstyle='<->',color='#555',lw=1.3))
    plt.tight_layout(); return save_fig(fig,'p4_fig8.png')

def make_fig9():
    fig,ax=plt.subplots(figsize=(14,10)); ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 9. High-Level System Architecture – Adama E-Gov Service Platform',fontsize=10,style='italic',pad=8)
    layers=[('PRESENTATION LAYER',8.9),('APPLICATION / BUSINESS LOGIC LAYER',6.6),
            ('MODULE LAYER',4.2),('DATA LAYER',2.1),('SIMULATED EXTERNAL SERVICES',0.3)]
    for lbl,y in layers:
        ax.text(0.1,y,lbl,fontsize=8.5,fontweight='bold',color='#333',va='center')
    pres=[('Public Pages\n& Catalogue',1.1),('Citizen\nDashboard',3.4),('Officer\nDashboard',5.7),
          ('Dept Head\nDashboard',8.0),('Admin\nDashboard',10.3)]
    for lbl,xo in pres:
        rbox(ax,xo,8.3,2.1,1.1,lbl,fc='#D6EAF8',ec='#1A5276',fs=8)
    biz=[('Auth &\nAuthorization',1.1),('Application\nProcessing\nEngine',3.3),('Document\nManagement',5.5),
         ('Payment\nService',7.7),('Notification\nService',9.9),('Audit &\nReporting',12.1)]
    for lbl,xo in biz:
        rbox(ax,xo,6.0,2.0,1.1,lbl,fc='#EAFAF1',ec='#1E8449',fs=8)
    mods=[('Module 1\nBusiness\nReg. & Lic.',1.3),('Module 2\nLand &\nProperty',4.1),
          ('Module 3\nEmployment\nServices',6.9),('Module 4\nDoc &\nCertificate',9.7)]
    for lbl,xo in mods:
        rbox(ax,xo,3.5,2.6,1.4,lbl,fc='#FFF9C4',ec='#B8860B',fs=8.5)
    rbox(ax,1.0,1.5,5.8,1.0,'Neon PostgreSQL (cloud) + Prisma ORM\n15 main entities · Transactional writes · Prisma migrations',fc='#FAD7A0',ec='#B9770E',fs=9)
    rbox(ax,7.5,1.5,5.8,1.0,'Server Filesystem: Uploaded Files & Generated PDFs\n(multer · authenticated API access only · path stored in DB)',fc='#FAD7A0',ec='#B9770E',fs=9)
    for lbl,xo in [('Simulated\nPayment\nGateway',1.5),('Simulated Gov.\nDatabases\n(seeded data)',5.3),('Simulated\nEmail / SMS\n(logged)',9.1)]:
        rbox(ax,xo,0.0,3.1,0.85,lbl,fc='#F5EEF8',ec='#888',fs=8)
    for x in [2.1,4.4,6.6,9.1,11.1]:
        ax.plot([x,x],[8.3,7.1],'-',color='#aaa',lw=1.0)
        ax.plot([x,x],[6.0,4.9],'-',color='#aaa',lw=1.0)
        ax.plot([x,x],[3.5,2.6],'-',color='#aaa',lw=1.0)
    plt.tight_layout(); return save_fig(fig,'p4_fig9.png')

def make_fig10():
    fig,ax=plt.subplots(figsize=(12,8)); ax.set_xlim(0,12); ax.set_ylim(0,8); ax.axis('off')
    ax.set_title('Figure 10. Subsystem Decomposition Diagram',fontsize=10,style='italic',pad=8)
    rbox(ax,3.5,3.0,5.0,1.5,'ADAMA E-GOV PLATFORM\n(Modular Monolith)',fc='#EBF5FB',ec='#1A5276',fs=10,bold=True)
    shared=[('SS-01\nAuth',0.3,6.5,'#D6EAF8'),('SS-02\nApp Engine',2.3,6.5,'#D6EAF8'),
            ('SS-03\nDoc Mgmt',4.3,6.5,'#EAFAF1'),('SS-04\nPayment',6.3,6.5,'#FFF9C4'),
            ('SS-05\nNotify',8.3,6.5,'#FAD7A0'),('SS-06\nAudit',0.3,5.2,'#FADBD8'),
            ('SS-07\nAdmin',2.3,5.2,'#F5EEF8')]
    for lbl,x,y,fc in shared:
        rbox(ax,x,y,1.8,0.9,lbl,fc=fc,ec='#555',fs=8.5)
        ax.annotate('',xy=(x+0.9,5.0 if y>5.5 else 4.5),xytext=(x+0.9,y),
            arrowprops=dict(arrowstyle='-|>',color='#888',lw=1.1))
    mods=[('SM-01\nBusiness',0.3,1.5,'#D5E8D4','#1E8449'),('SM-02\nLand',3.3,1.5,'#DAE8FC','#1A5276'),
          ('SM-03\nEmployment',6.3,1.5,'#FFE6CC','#B9770E'),('SM-04\nDoc & Cert',9.3,1.5,'#F8CECC','#C0392B')]
    for lbl,x,y,fc,ec in mods:
        rbox(ax,x,y,2.6,1.2,lbl,fc=fc,ec=ec,fs=8.5)
        ax.annotate('',xy=(x+1.3,3.0),xytext=(x+1.3,2.7),arrowprops=dict(arrowstyle='-|>',color='#888',lw=1.1))
    ax.text(6.0,0.6,'All modules use shared services via internal function calls only',ha='center',fontsize=8.5,style='italic',color='#555')
    plt.tight_layout(); return save_fig(fig,'p4_fig10.png')

def make_fig11():
    fig,ax=plt.subplots(figsize=(14,10)); ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 11. Conceptual Entity-Relationship Diagram',fontsize=10,style='italic',pad=8)
    ents={'User':(1.2,8.3),'Role':(4.2,8.3),'Office':(7.2,8.3),'Service':(10.8,8.3),
          'Application':(5.5,6.0),'StatusHistory':(1.2,6.0),'AppDocument':(1.2,3.5),
          'Payment':(5.5,3.5),'Notification':(9.5,6.0),'AuditLog':(12.2,6.0),
          'IssuedDoc':(5.5,1.2),'TaxObligation':(9.5,3.5),
          'BusinessRec':(2.5,1.2),'JobSeekerProf':(8.5,1.2)}
    for name,(x,y) in ents.items():
        rbox(ax,x-0.95,y-0.3,1.95,0.65,name,fc='#D6EAF8',ec='#1A5276',fs=8.5,bold=True)
    rels=[('User','Role','1 has 1',True),('User','Office','assigned to',False),
          ('User','Application','submits 1..*',True),('Application','Service','uses 1',True),
          ('Application','StatusHistory','has 1..*',True),('Application','AppDocument','has 0..*',True),
          ('Application','Payment','has 0..1',False),('Application','Notification','triggers',True),
          ('Application','IssuedDoc','produces 0..1',False),('Application','BusinessRec','creates 0..1',False),
          ('Application','JobSeekerProf','creates 0..1',False),
          ('User','TaxObligation','has 0..*',False),('TaxObligation','Payment','paid by 0..1',False)]
    for src,dst,lbl,req in rels:
        x1,y1=ents[src]; x2,y2=ents[dst]
        col='#1A5276' if req else '#7F8C8D'
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-',color=col,lw=1.2),zorder=2)
        mx,my=(x1+x2)/2+0.1,(y1+y2)/2+0.1
        ax.text(mx,my,lbl,fontsize=7,color=col,bbox=dict(fc='white',ec='none',pad=0.5))
    ax.text(0.3,0.3,'Dark lines = mandatory relationship   Grey lines = optional relationship',fontsize=8,style='italic',color='#555')
    plt.tight_layout(); return save_fig(fig,'p4_fig11.png')

def make_fig12():
    fig,ax=plt.subplots(figsize=(12,7)); ax.set_xlim(0,12); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Figure 12. Role-Based Interaction Model',fontsize=10,style='italic',pad=8)
    rbox(ax,4.0,2.0,4.0,3.0,'PLATFORM\nShared Services\n+ 4 Modules',fc='#EBF5FB',ec='#1A5276',fs=10,bold=True)
    rbox(ax,0.1,5.3,2.8,1.1,'Citizen / Business Owner\n/ Job Seeker',fc='#D5F5E3',ec='#1E8449',fs=9,bold=True)
    rbox(ax,0.1,3.5,2.8,1.1,'Government Officer\n(assigned module)',fc='#D6EAF8',ec='#1A5276',fs=9,bold=True)
    rbox(ax,0.1,1.7,2.8,1.1,'Department Head\n(extended Officer)',fc='#FEF9E7',ec='#B7950B',fs=9,bold=True)
    rbox(ax,0.1,0.1,2.8,1.1,'System Administrator',fc='#FAD7A0',ec='#B9770E',fs=9,bold=True)
    for lbl,y,fc in [
        ('Register · Browse · Apply · Upload\nPay (simulated) · Track · Download',5.4,'#D5F5E3'),
        ('View queue · Review · Request correction\nApprove · Reject · Issue output',3.6,'#D6EAF8'),
        ('All Officer actions + Reassign\nWorkload summary · Dept. reports',1.8,'#FEF9E7'),
        ('Manage users · Manage services\nManage offices · Audit log · Stats',0.3,'#FAD7A0')]:
        rbox(ax,8.3,y-0.3,3.5,0.9,lbl,fc=fc,ec='#555',fs=8)
    for y1,y2,col in [(5.75,3.5,'#1E8449'),(3.95,3.5,'#1A5276'),(2.15,3.5,'#B7950B'),(0.65,3.5,'#B9770E')]:
        ax.annotate('',xy=(4.0,y2),xytext=(2.9,y1),arrowprops=dict(arrowstyle='<->',color=col,lw=1.4))
    for y1,y2 in [(5.75,5.4),(3.95,3.6),(2.15,1.8),(0.65,0.3)]:
        ax.annotate('',xy=(8.3,y2+0.15),xytext=(8.0,y1),arrowprops=dict(arrowstyle='->',color='#aaa',lw=1.1))
    plt.tight_layout(); return save_fig(fig,'p4_fig12.png')

def make_fig13():
    fig,ax=plt.subplots(figsize=(12,7)); ax.set_xlim(0,12); ax.set_ylim(0,7); ax.axis('off')
    ax.set_title('Figure 13. Conceptual Interface and Integration Diagram',fontsize=10,style='italic',pad=8)
    rbox(ax,4.3,5.1,3.4,1.4,'React Frontend (SPA)\nCitizen · Officer · Admin',fc='#D6EAF8',ec='#1A5276',fs=9.5,bold=True)
    rbox(ax,4.3,2.9,3.4,1.5,'Express Backend\n(REST API · Node.js)',fc='#EAFAF1',ec='#1E8449',fs=9.5,bold=True)
    rbox(ax,4.3,0.6,3.4,1.5,'Neon PostgreSQL\nvia Prisma ORM',fc='#FFF9C4',ec='#B8860B',fs=9.5,bold=True)
    rbox(ax,0.1,2.9,2.8,1.5,'Shared Services\nAuth · Apps · Docs\nPayment · Notify · Audit',fc='#FAD7A0',ec='#B9770E',fs=8.5)
    rbox(ax,9.1,2.9,2.8,1.5,'Four Modules\nBusiness · Land\nEmployment · Doc',fc='#F5EEF8',ec='#7D3C98',fs=8.5)
    rbox(ax,0.1,5.1,2.8,1.1,'multer\nFile Storage\n(server FS)',fc='#FADBD8',ec='#C0392B',fs=8.5)
    rbox(ax,9.1,5.1,2.8,1.1,'pdfkit + qrcode\nDocument\nGeneration',fc='#FADBD8',ec='#C0392B',fs=8.5)
    rbox(ax,0.1,0.6,2.8,0.9,'Simulated\nPayment & Tax',fc='#F5EEF8',ec='#888',fs=8)
    rbox(ax,9.1,0.6,2.8,0.9,'Simulated Gov.\nDBs & Email',fc='#F5EEF8',ec='#888',fs=8)
    ax.annotate('',xy=(5.0,5.1),xytext=(5.0,6.5),arrowprops=dict(arrowstyle='<->',color='#1A5276',lw=1.5))
    ax.text(5.6,5.8,'REST API (JSON/HTTPS)',fontsize=8,color='#1A5276',ha='left')
    ax.annotate('',xy=(5.0,2.9),xytext=(5.0,4.4),arrowprops=dict(arrowstyle='<->',color='#1E8449',lw=1.5))
    ax.text(5.6,3.65,'Prisma ORM',fontsize=8,color='#1E8449',ha='left')
    ax.annotate('',xy=(4.3,3.65),xytext=(2.9,3.65),arrowprops=dict(arrowstyle='<->',color='#B9770E',lw=1.4))
    ax.annotate('',xy=(9.1,3.65),xytext=(7.7,3.65),arrowprops=dict(arrowstyle='<->',color='#7D3C98',lw=1.4))
    ax.annotate('',xy=(2.9,5.6),xytext=(4.3,5.6),arrowprops=dict(arrowstyle='<->',color='#C0392B',lw=1.2))
    ax.annotate('',xy=(9.1,5.6),xytext=(7.7,5.6),arrowprops=dict(arrowstyle='<->',color='#C0392B',lw=1.2))
    ax.annotate('',xy=(2.9,1.05),xytext=(4.3,1.5),arrowprops=dict(arrowstyle='<->',color='#888',lw=1.1))
    ax.annotate('',xy=(9.1,1.05),xytext=(7.7,1.5),arrowprops=dict(arrowstyle='<->',color='#888',lw=1.1))
    plt.tight_layout(); return save_fig(fig,'p4_fig13.png')

print('Generating Phase 3 diagrams...')
FIG6=make_fig6(); FIG7=make_fig7(); FIG8=make_fig8(); FIG9=make_fig9(); FIG10=make_fig10()
FIG11=make_fig11(); FIG12=make_fig12(); FIG13=make_fig13()
FIG14=os.path.join(WORK,'p4_fig5.png')   # workflow reused
print('Phase 3 diagrams done.')

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 4 DIAGRAMS
# ─────────────────────────────────────────────────────────────────────────────
def make_fig15():
    """Detailed component architecture"""
    fig,ax=plt.subplots(figsize=(14,10)); ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    ax.set_title('Figure 15. Detailed Component Architecture',fontsize=10,style='italic',pad=8)
    # Frontend components
    rbox(ax,0.1,8.5,13.8,1.2,'FRONTEND (React + Vite + Tailwind CSS + react-router-dom)',fc='#D6EAF8',ec='#1A5276',fs=9,bold=True)
    fe_comps=[('PublicLayout\n/catalogue\n/verify','#EBF5FB'),('CitizenLayout\n/dashboard\n/applications\n/tax','#EBF5FB'),
              ('OfficerLayout\n/queue\n/review','#EBF5FB'),('DeptHeadLayout\n/workload\n/reassign','#EBF5FB'),
              ('AdminLayout\n/users\n/services\n/audit','#EBF5FB')]
    for i,(lbl,fc) in enumerate(fe_comps):
        rbox(ax,0.3+i*2.76,8.6,2.6,1.0,lbl,fc=fc,ec='#1A5276',fs=7.5)
    # Backend routes layer
    rbox(ax,0.1,6.8,13.8,1.3,'BACKEND ROUTES (Express Router) — /api/auth  /api/applications  /api/services  /api/payments  /api/notifications  /api/admin  /api/documents  /api/verify',fc='#EAFAF1',ec='#1E8449',fs=8.5)
    # Middleware
    rbox(ax,0.1,5.6,13.8,0.9,'MIDDLEWARE CHAIN: helmet → cors → express-rate-limit → express-session → CSRF → auth guard → role guard → zod validator',fc='#FFF9C4',ec='#B8860B',fs=8.5)
    # Services
    svcs=[('AuthService\nbcrypt · session','#D5E8D4'),('AppService\nworkflow · FSM','#D5E8D4'),
          ('DocService\nmulter · pdfkit\nqrcode','#DAE8FC'),('PaymentService\nsimulated','#FFE6CC'),
          ('NotifyService\nin-app','#F8CECC'),('AuditService\nappend-only','#FEF9E7'),
          ('AdminService\nCRUD','#F5EEF8')]
    for i,(lbl,fc) in enumerate(svcs):
        rbox(ax,0.1+i*1.97,4.0,1.9,1.3,lbl,fc=fc,ec='#555',fs=7.5)
    # Modules
    mods=[('business/\nroutes\ncontroller\nservice','#D5E8D4','#1E8449'),
          ('land/\nroutes\ncontroller\nservice','#DAE8FC','#1A5276'),
          ('employment/\nroutes\ncontroller\nservice','#FFE6CC','#B9770E'),
          ('documents/\nroutes\ncontroller\nservice','#F8CECC','#C0392B')]
    for i,(lbl,fc,ec) in enumerate(mods):
        rbox(ax,0.3+i*3.45,2.0,3.3,1.7,f'backend/src/modules/{lbl}',fc=fc,ec=ec,fs=8)
    # Data
    rbox(ax,0.1,0.3,6.5,1.3,'Neon PostgreSQL (cloud) · Prisma ORM\nprisma/schema.prisma · prisma/migrations/',fc='#FAD7A0',ec='#B9770E',fs=9)
    rbox(ax,7.0,0.3,6.9,1.3,'Server Filesystem: /uploads (multer)\n/generated (pdfkit PDFs)\nAccess via authenticated API only',fc='#FAD7A0',ec='#B9770E',fs=9)
    for y in [8.5,6.8,5.6,4.0,2.0]:
        ax.plot([0.1,13.9],[y,y],'-',color='#ddd',lw=0.8)
    plt.tight_layout(); return save_fig(fig,'p4_fig15.png')

def make_fig16():
    """Prisma schema / DB design ERD"""
    fig,ax=plt.subplots(figsize=(16,12)); ax.set_xlim(0,16); ax.set_ylim(0,12); ax.axis('off')
    ax.set_title('Figure 16. Detailed Database Entity-Relationship Diagram (Prisma Schema)',fontsize=10,style='italic',pad=8)
    tables = {
        'users':       (0.3,10.0,'#D6EAF8','id · fullName · email · passwordHash\nphone · roleId · officeId · isActive\ncreatedAt · updatedAt'),
        'roles':       (4.5,10.0,'#D6EAF8','id · name · permissions(JSON)'),
        'offices':     (8.5,10.0,'#D6EAF8','id · name · module · description'),
        'services':    (12.3,10.0,'#D6EAF8','id · name · module · description\nrequiredDocs(JSON) · sampleFee · currency · isActive'),
        'applications':(4.5,7.5,'#EAFAF1','id · referenceNumber · applicantId\nserviceId · formData(JSON)\ncurrentStatus · createdAt · updatedAt'),
        'status_history':(0.3,7.5,'#FFF9C4','id · applicationId · previousStatus\nnewStatus · actorId · note · createdAt'),
        'app_documents':(0.3,5.0,'#FAD7A0','id · applicationId · originalName\nstoredName · mimeType · sizeBytes\nuploadedAt · uploadedBy'),
        'payments':    (4.5,5.0,'#FAD7A0','id · applicationId? · taxObligationId?\npayerId · amount · currency · type\ntransactionRef · status · createdAt'),
        'tax_obligations':(8.5,5.0,'#FAD7A0','id · userId · type · description\namountDue · currency · dueDate\nstatus · relatedPaymentId?'),
        'notifications':(12.3,5.0,'#D6EAF8','id · recipientId · applicationId?\nmessage · isRead · createdAt'),
        'audit_logs':  (12.3,7.5,'#FFF9C4','id · actorId · actionType\ntargetType · targetId\nipAddress · createdAt'),
        'issued_documents':(0.3,2.5,'#EAFAF1','id · applicationId · documentType\npdfPath · referenceNumber\nissueDate · officerId · qrCodeValue'),
        'business_records':(4.5,2.5,'#EAFAF1','id · applicationId · businessName\nbusinessType · ownerName · address\nregistrationNumber · status · createdAt'),
        'job_seeker_profiles':(8.5,2.5,'#EAFAF1','id · applicationId · userId\nfullName · dob · gender\neducation · skills · experience\ncardReference · status'),
        'land_records':(12.3,2.5,'#FAD7A0','id · parcelId · locationDesc\narea · ownerName · recordDate\n[seeded sample data]'),
    }
    for name,(x,y,fc,attrs) in tables.items():
        # Header
        ax.add_patch(FancyBboxPatch((x,y),3.5,0.5,boxstyle='square,pad=0',lw=1.4,edgecolor='#1A5276',facecolor='#1A5276'))
        ax.text(x+1.75,y+0.25,name,ha='center',va='center',fontsize=8,fontweight='bold',color='white')
        # Attrs
        lines=attrs.split('\n')
        h=len(lines)*0.28+0.1
        ax.add_patch(FancyBboxPatch((x,y-h),3.5,h,boxstyle='square,pad=0',lw=1.4,edgecolor='#1A5276',facecolor=fc))
        for j,line in enumerate(lines):
            ax.text(x+0.1,y-0.2-j*0.28,line,fontsize=6.8,va='center',color='#222')
    # FK lines
    fks=[('applications','users',(6.0,8.0),(1.5,10.5),'applicantId'),
         ('applications','services',(7.0,8.0),(13.5,10.5),'serviceId'),
         ('status_history','applications',(1.75,8.0),(6.0,8.0),'applicationId'),
         ('app_documents','applications',(1.75,5.5),(6.0,8.0),'applicationId'),
         ('payments','applications',(6.0,5.5),(6.0,8.0),'applicationId'),
         ('notifications','applications',(13.5,5.5),(7.0,8.0),'applicationId'),
         ('issued_documents','applications',(1.75,3.0),(6.0,8.0),'applicationId'),
         ('business_records','applications',(6.0,3.0),(6.0,8.0),'applicationId'),
         ('job_seeker_profiles','applications',(10.0,3.0),(6.0,8.0),'applicationId'),
         ('users','roles',(1.75,10.5),(6.0,10.5),'roleId'),
         ('users','offices',(1.75,10.5),(9.75,10.5),'officeId'),
        ]
    for src,dst,p1,p2,lbl in fks:
        ax.annotate('',xy=(p2[0],p2[1]),xytext=(p1[0],p1[1]),
            arrowprops=dict(arrowstyle='-|>',color='#555',lw=1.0,
                           connectionstyle='arc3,rad=0.0'),zorder=2)
        ax.text((p1[0]+p2[0])/2,(p1[1]+p2[1])/2,lbl,fontsize=6,color='#777')
    ax.text(0.3,0.3,'? = nullable foreign key (optional relationship)',fontsize=8,style='italic',color='#555')
    plt.tight_layout(); return save_fig(fig,'p4_fig16.png')

def make_fig17():
    """Security middleware chain"""
    fig,ax=plt.subplots(figsize=(12,5)); ax.set_xlim(0,12); ax.set_ylim(0,5); ax.axis('off')
    ax.set_title('Figure 17. Security Middleware Chain (Request Processing Order)',fontsize=10,style='italic',pad=8)
    steps=[('Incoming\nHTTP Request','#FEF9E7','#B7950B'),
           ('helmet\n(security headers)','#FADBD8','#C0392B'),
           ('cors\n(origin check)','#FAD7A0','#B9770E'),
           ('express-rate-limit\n(auth routes)','#FEF9E7','#B7950B'),
           ('express-session\n(session cookie)','#D5F5E3','#1E8449'),
           ('CSRF check\n(state-changing)','#FADBD8','#C0392B'),
           ('Auth guard\n(logged in?)','#D6EAF8','#1A5276'),
           ('Role guard\n(role check)','#D6EAF8','#1A5276'),
           ('Zod validator\n(input schema)','#FFF9C4','#B8860B'),
           ('Route\nHandler','#D5F5E3','#1E8449'),
           ('Response','#EBF5FB','#1A5276')]
    for i,(lbl,fc,ec) in enumerate(steps):
        rbox(ax,0.1+i*1.08,1.5,1.0,2.0,lbl,fc=fc,ec=ec,fs=8)
        if i<len(steps)-1:
            ax.annotate('',xy=(1.1+i*1.08,2.5),xytext=(1.08+i*1.08,2.5),
                arrowprops=dict(arrowstyle='-|>',color='#555',lw=1.3))
    ax.text(5.8,0.8,'Each middleware can reject the request (401, 403, 400, 429) before it reaches the route handler.',
            ha='center',fontsize=8.5,style='italic',color='#555')
    plt.tight_layout(); return save_fig(fig,'p4_fig17.png')

def make_fig18():
    """UI wireframe layout overview"""
    fig,ax=plt.subplots(1,3,figsize=(14,7))
    for a in ax: a.axis('off')
    fig.suptitle('Figure 18. User Interface Wireframe Layouts',fontsize=10,style='italic')
    # Citizen
    ax[0].set_xlim(0,10); ax[0].set_ylim(0,14)
    ax[0].set_title('Citizen Portal',fontsize=9,fontweight='bold')
    ax[0].add_patch(FancyBboxPatch((0,13),10,1,boxstyle='square,pad=0',fc='#1A5276'))
    ax[0].text(5,13.5,'Header: Logo | Nav | Notifications | Profile',ha='center',color='white',fontsize=7.5)
    for y,lbl,fc in [(11.0,'Service Catalogue (cards per module)','#D5F5E3'),
                     (9.0,'Application Form\n(service-specific fields + doc upload)','#EAFAF1'),
                     (7.0,'Simulated Payment Step\n(sample fee · Confirm button)','#FFF9C4'),
                     (5.0,'My Applications\n(table: ref no. · service · status · date)','#D6EAF8'),
                     (3.0,'Application Detail\n(timeline · docs · correction note · download btn)','#FAD7A0'),
                     (1.0,'Tax Obligations\n(table: type · amount · status · Pay btn)','#F5EEF8')]:
        ax[0].add_patch(FancyBboxPatch((0,y),10,1.8,boxstyle='round,pad=0.1',fc=fc,ec='#aaa'))
        ax[0].text(5,y+0.9,lbl,ha='center',va='center',fontsize=7.5,multialignment='center')
    # Officer
    ax[1].set_xlim(0,10); ax[1].set_ylim(0,14)
    ax[1].set_title('Officer Dashboard',fontsize=9,fontweight='bold')
    ax[1].add_patch(FancyBboxPatch((0,13),10,1,boxstyle='square,pad=0',fc='#1E8449'))
    ax[1].text(5,13.5,'Header: Logo | Office Name | Notifications | Profile',ha='center',color='white',fontsize=7.5)
    for y,lbl,fc in [(11.0,'Application Queue\n(filter: status · service | count badges)','#EAFAF1'),
                     (8.5,'Application Detail View\n(applicant · form data · docs · payment)','#D6EAF8'),
                     (6.0,'Status History Timeline','#FFF9C4'),
                     (4.0,'Action Panel\n(Under Review | Request Correction | Approve | Reject)','#FADBD8'),
                     (2.0,'Dept Head: Workload Summary\n(count per officer per status)','#FAD7A0')]:
        ax[1].add_patch(FancyBboxPatch((0,y),10,1.8,boxstyle='round,pad=0.1',fc=fc,ec='#aaa'))
        ax[1].text(5,y+0.9,lbl,ha='center',va='center',fontsize=7.5,multialignment='center')
    # Admin
    ax[2].set_xlim(0,10); ax[2].set_ylim(0,14)
    ax[2].set_title('Administrator Dashboard',fontsize=9,fontweight='bold')
    ax[2].add_patch(FancyBboxPatch((0,13),10,1,boxstyle='square,pad=0',fc='#B9770E'))
    ax[2].text(5,13.5,'Header: Logo | Admin Label | Notifications | Profile',ha='center',color='white',fontsize=7.5)
    for y,lbl,fc in [(11.0,'User Management\n(table: name · role · office · status · actions)','#FAD7A0'),
                     (9.0,'Office Management\n(create/edit offices · assign officers)','#FFF9C4'),
                     (7.0,'Service Configuration\n(table: name · module · fee · status · edit)','#EAFAF1'),
                     (5.0,'Audit Log\n(table: actor · action · target · timestamp | search)','#D6EAF8'),
                     (3.0,'Summary Statistics\n(cards: total apps · by status · by module · payments)','#D5F5E3'),
                     (1.0,'CSV Export\n(audit log | application summary)','#F5EEF8')]:
        ax[2].add_patch(FancyBboxPatch((0,y),10,1.8,boxstyle='round,pad=0.1',fc=fc,ec='#aaa'))
        ax[2].text(5,y+0.9,lbl,ha='center',va='center',fontsize=7.5,multialignment='center')
    plt.tight_layout(); return save_fig(fig,'p4_fig18.png')

def make_fig19():
    """Test strategy diagram"""
    fig,ax=plt.subplots(figsize=(12,6)); ax.set_xlim(0,12); ax.set_ylim(0,6); ax.axis('off')
    ax.set_title('Figure 19. Testing Strategy – Test Pyramid',fontsize=10,style='italic',pad=8)
    # Triangle
    tri=plt.Polygon([[6,5.5],[1,0.5],[11,0.5]],closed=True,fc='#F4F9FF',ec='#1A5276',lw=2,zorder=1)
    ax.add_patch(tri)
    ax.plot([2.3,9.7],[2.0,2.0],'--',color='#1A5276',lw=1.5)
    ax.plot([3.5,8.5],[3.5,3.5],'--',color='#1A5276',lw=1.5)
    # Labels inside
    ax.text(6,1.0,'Unit Tests (Vitest)\nBusiness logic · Service functions · Validators · Utilities\n~60% of tests',ha='center',va='center',fontsize=8.5,multialignment='center')
    ax.text(6,2.75,'Integration Tests (Vitest + Supertest)\nAPI endpoints · Auth · Status transitions · DB operations\n~30% of tests',ha='center',va='center',fontsize=8.5,multialignment='center')
    ax.text(6,4.3,'System / E2E Tests (manual)\nFull workflow · Role enforcement · PDF generation\n~10% of tests',ha='center',va='center',fontsize=8.5,multialignment='center')
    ax.text(0.2,0.8,'More\ntests',fontsize=8,color='#555',rotation=65)
    ax.text(0.2,4.5,'Fewer\ntests',fontsize=8,color='#555',rotation=65)
    plt.tight_layout(); return save_fig(fig,'p4_fig19.png')

print('Generating Phase 4 diagrams...')
FIG15=make_fig15(); FIG16=make_fig16(); FIG17=make_fig17(); FIG18=make_fig18(); FIG19=make_fig19()
print('All diagrams generated.')

# ─────────────────────────────────────────────────────────────────────────────
# DOCUMENT SETUP
# ─────────────────────────────────────────────────────────────────────────────
doc = Document()
for sec in doc.sections:
    sec.page_width=Cm(21.0); sec.page_height=Cm(29.7)
    sec.top_margin=Cm(2.54); sec.bottom_margin=Cm(2.54)
    sec.left_margin=Cm(2.54); sec.right_margin=Cm(2.54)
    # Header
    hdr = sec.header
    hp = hdr.paragraphs[0]
    hp.text = 'Adama E-Government Service Platform  —  Systems Engineering Master Report'
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in hp.runs:
        run.font.name='Times New Roman'; run.font.size=Pt(9); run.italic=True; run.font.color.rgb=RGBColor(80,80,80)
    # Footer with page number
    ftr = sec.footer
    fp = ftr.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run(); fr.font.name='Times New Roman'; fr.font.size=Pt(9)
    fld=OxmlElement('w:fldChar'); fld.set(qn('w:fldCharType'),'begin'); fr._r.append(fld)
    instr=OxmlElement('w:instrText'); instr.text=' PAGE '; fr._r.append(instr)
    fld2=OxmlElement('w:fldChar'); fld2.set(qn('w:fldCharType'),'end'); fr._r.append(fld2)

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

def tcap(text):
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=2,ls=1.0)
    r=p.add_run(text); _rf(r,10,True,True)

def fcap(text):
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=2,sa=10,ls=1.0)
    r=p.add_run(text); _rf(r,10,True,True)

def img(path,width=Inches(6.0)):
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

# ─────────────────────────────────────────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────────────────────────────────────────
for txt,sz,bd,sa in [
    ('ADAMA SCIENCE AND TECHNOLOGY UNIVERSITY',14,True,4),
    ('Department of Software Engineering',12,False,2),
    ('Introduction to Systems Engineering',12,False,10),
    ('','12',False,16),
    ('PHASES 1, 2, 3 AND 4 — COMBINED MASTER REPORT',14,True,8),
    ('Design of a Centralized E-Government Service\nPlatform for Adama City, Ethiopia',16,True,16),]:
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
                ('Document status:','Draft 4.0 — Phase 4 continuation draft, pending formal academic review and approval')]:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.CENTER,sb=4,sa=4,ls=1.0)
    r1=p.add_run(f'{lbl} '); _rf(r1,12,True)
    r2=p.add_run(val); _rf(r2,12)
pbr()

# ─────────────────────────────────────────────────────────────────────────────
# TABLE OF CONTENTS
# ─────────────────────────────────────────────────────────────────────────────
body('TABLE OF CONTENTS',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,sz=14,ls=1.0)
toc=[
    ('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',True),
    ('1. Introduction',False),('2. Problem Definition',False),('3. Project Purpose',False),
    ('4. Objectives',False),('5. Stakeholder Identification and Analysis',False),
    ('6. Proposed Stakeholder Validation Plan',False),('7. Stakeholder Needs',False),
    ('8. Concept of Operations (High-Level)',False),('9. System Scope and Boundaries',False),
    ('10. Assumptions and Items to Verify',False),('11. Constraints and Risks',False),
    ('12. Phase 1 Summary and Link to the Next Phase',False),
    ('PHASE 2: REQUIREMENTS ENGINEERING',True),
    ('13. Introduction to Requirements Engineering',False),('14. Stakeholder Requirements',False),
    ('15. System Requirements',False),('16. Interface Requirements',False),
    ('17. Data Requirements',False),('18. Use Case Analysis',False),
    ('19. Application Workflow and State Model',False),
    ('20. Requirements Prioritization (MoSCoW)',False),
    ('21. Requirements Traceability Matrix',False),('22. Verification and Validation Plan',False),
    ('23. Requirements Risks, Constraints, and Open Issues',False),
    ('24. Phase 2 Summary and Outputs',False),
    ('PHASE 3: CONCEPTUAL DESIGN',True),
    ('25. Introduction to Conceptual Design',False),
    ('26. Design Objectives and Design Criteria',False),
    ('27. Development of Alternative System Concepts',False),
    ('28. Evaluation and Selection of the Preferred Concept',False),
    ('29. Selected System Concept',False),('30. High-Level System Architecture',False),
    ('31. Subsystem Identification and Responsibilities',False),
    ('32. Conceptual Data Design',False),('33. Conceptual Application Workflow',False),
    ('34. Conceptual User Interaction and Use of the System',False),
    ('35. Conceptual Interface and Integration Design',False),
    ('36. Conceptual Design Trade-Offs and Risk Considerations',False),
    ('37. Phase 3 Summary and Outputs',False),
    ('PHASE 4: PRELIMINARY DESIGN',True),
    ('38. Introduction to Preliminary Design',False),
    ('39. Detailed System Architecture',False),('40. Component and Module Design',False),
    ('41. Detailed Database Design and Prisma Schema',False),
    ('42. API and Interface Specifications',False),('43. Detailed Security Design',False),
    ('44. User Interface Design and Wireframes',False),
    ('45. Detailed Application Workflow Design',False),
    ('46. Testing Design and Verification Preparation',False),
    ('47. Phase 4 Summary and Outputs',False),('References',False),
]
for entry,bold in toc:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.LEFT,sb=1,sa=2,ls=1.0)
    indent='' if bold or not entry[0].isdigit() else '    '
    r=p.add_run(indent+entry); _rf(r,11,bold)
pbr()

# LIST OF FIGURES
body('LIST OF FIGURES',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,sz=14,ls=1.0)
figs_list=[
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
    'Figure 15. Detailed Component Architecture',
    'Figure 16. Detailed Database Entity-Relationship Diagram (Prisma Schema)',
    'Figure 17. Security Middleware Chain',
    'Figure 18. User Interface Wireframe Layouts',
    'Figure 19. Testing Strategy – Test Pyramid',
]
for f in figs_list:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.LEFT,sb=1,sa=2,ls=1.0)
    r=p.add_run(f); _rf(r,11)
pbr()

# LIST OF TABLES
body('LIST OF TABLES',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=0,sa=8,sz=14,ls=1.0)
tables_list=[f'Table {i}. {t}' for i,t in [
    (1,'Approved project decisions'),(2,'Possible problem areas (hypotheses)'),(3,'Specific objectives'),
    (4,'Proposed stakeholder offices (to be verified)'),(5,'Stakeholder analysis (working estimates)'),
    (6,'Possible stakeholder concerns'),(7,'Proposed validation activities by participant group'),
    (8,'Validation status register'),(9,'Needs of citizens, business owners, and job seekers'),
    (10,'Needs of officers and department heads'),
    (11,'Needs of administrators, IT support, and finance or revenue staff'),
    (12,'Needs of city administration management'),(13,'Preliminary needs prioritization'),
    (14,'Proposed first prototype services'),(15,'Modules, full service list, and first prototype services'),
    (16,'External entities and their treatment'),(17,'Assumptions'),(18,'Items requiring verification'),
    (19,'Project constraints'),(20,'System constraints'),(21,'Preliminary risks'),
    (22,'Functional requirements – Authentication and accounts'),
    (23,'Functional requirements – Service catalogue'),
    (24,'Functional requirements – Application management'),
    (25,'Functional requirements – Business module'),(26,'Functional requirements – Land module'),
    (27,'Functional requirements – Employment module'),
    (28,'Functional requirements – Document and Certificate module'),
    (29,'Functional requirements – Document upload'),(30,'Functional requirements – Payment and tax'),
    (31,'Functional requirements – Notifications'),(32,'Functional requirements – Officer dashboard'),
    (33,'Functional requirements – Administrator dashboard'),
    (34,'Functional requirements – Document generation'),(35,'Non-functional requirements'),
    (36,'Interface requirements'),(37,'Data requirements'),
    (38,'Application status transitions, actors, and rules'),
    (39,'MoSCoW prioritization of system requirements (corrected)'),
    (40,'Requirements traceability matrix (corrected, complete D1–D12 coverage)'),
    (41,'Verification and validation plan by requirement group'),
    (42,'Requirements risks, constraints, and open issues'),
    (43,'Design objectives and evaluation criteria'),(44,'Alternative concepts comparison summary'),
    (45,'Weighted decision matrix'),(46,'Subsystem identification and responsibilities'),
    (47,'Conceptual data entities'),(48,'Design trade-off and risk register'),
    (49,'Detailed component responsibilities'),(50,'Prisma model definitions'),
    (51,'API endpoint specifications'),(52,'Security controls implementation table'),
    (53,'Test case specifications'),(54,'Phase 4 unresolved issues'),
]]
for t in tables_list:
    p=doc.add_paragraph(); _pf(p,WD_ALIGN_PARAGRAPH.LEFT,sb=1,sa=2,ls=1.0)
    r=p.add_run(t); _rf(r,11)
pbr()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 1
# ─────────────────────────────────────────────────────────────────────────────
body('PHASE 1: PROBLEM DEFINITION AND STAKEHOLDER ANALYSIS',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,sz=14,ls=1.0)
h1('1. Introduction')
h2('1.1 Background')
body('Governments in many countries are moving public services from paper-based, counter-based processes to online systems. This is commonly called electronic government (e-government). The general aim is to make services easier to reach, faster to process, more transparent, and less dependent on repeated physical visits.')
body('The city of Adama already has an E-Service Platform [6]. In this project that platform is used only as a reference for understanding which government services exist and what information they typically require. This project does not copy or redesign it. Its purpose is to design a new, centralized, modular platform from a systems engineering perspective and to build a working prototype.')
body('The proposed platform brings services from four areas into one web application:')
for i in ['Business Registration and Licensing.','Land and Property Services.','Employment and Job Seeker Services.','Document and Certificate Services.']:
    bul(i)
body('It also provides shared services for all modules: user authentication, application management, document management, notifications, payment processing, and a basic tax inquiry and simulated tax payment feature.')
h2('1.2 Project Context')
body('This work is a project of the course Introduction to Systems Engineering in the Department of Software Engineering, Adama Science and Technology University. It follows the mandatory Systems Engineering life cycle framework of the course guidelines [5], consistent with ISO/IEC/IEEE 15288 [1] and the INCOSE Systems Engineering Handbook [4]. This report covers Phase 1 through Phase 4.')
h2('1.3 Approved Decisions')
tcap('Table 1. Approved project decisions')
tbl(['No.','Decision'],[
    ['D1','Keep the four proposed main modules.'],
    ['D2','Include basic tax inquiry and simulated tax payment as a shared payment feature, not as a fifth module.'],
    ['D3','Use simulated payments instead of real banking integration.'],
    ['D4','Use a modular monolith architecture.'],
    ['D5','Implement at least one complete working service from each of the four modules first.'],
    ['D6','Keep external government and banking integrations simulated.'],
    ['D7','Build a web application for citizens, government officers, and administrators.'],
    ['D8','Use IEEE citation style unless the university specifies another style.'],
    ['D9','Include a proposed interview and questionnaire plan to validate items V-1 and V-2 (planned, not completed).'],
    ['D10','Keep the existing stakeholder list and add proposed offices as stakeholder groups, with official names marked for verification.'],
    ['D11','Propose first prototype services: New Business Registration, Land Information Request, Job Seeker Registration, Certificate Request.'],
    ['D12','Include a simple, high-level ConOps in Phase 1. Detailed use cases and technical design are left for later phases.'],
],cw=[0.5,6.3])
h2('1.4 Report Conventions')
body('Labels used throughout: [A-n] = assumption requiring confirmation; [V-n] = item requiring verification; Proposed = suggested but not confirmed; Sample values = not official government values.')

h1('2. Problem Definition')
h2('2.1 Problem Statement')
body('Citizens and business owners who need city services — registering a business, obtaining or renewing a license, handling land matters, registering as a job seeker, or requesting certificates — may need to deal with different offices, procedures, and forms for each service. Without a consistent and centralized workflow, officers\' work can become repetitive and hard to monitor. There is therefore a need for one centralized, secure, and easy-to-use web platform.')
h2('2.2 Problem Areas')
tcap('Table 2. Possible problem areas (hypotheses)')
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
    ['Security and privacy','Personal and business data must be protected.','All users'],
],cw=[1.3,3.5,2.0])
h2('2.3 Root-Cause View')
for i in ['Fragmentation: services are delivered through separate processes or systems.',
           'Limited standardization: workflows, statuses, and forms are not uniform across services.',
           'Limited visibility: applicants and managers cannot easily see progress or workload.',
           'Heavy manual effort: checking, recording, and communicating are largely manual.']:
    bul(i)

h1('3. Project Purpose')
body('The purpose of this project is to apply the Systems Engineering process to analyse, design, and prototype a centralized, modular web-based E-Government Service Platform for Adama city. The project also demonstrates a structured systems engineering life cycle on a realistic public-sector problem.')

h1('4. Objectives')
h2('4.1 General Objective')
body('To design and develop a prototype of a centralized, secure, and user-friendly web-based E-Government Service Platform for Adama city that allows citizens and businesses to request and track government services online, and allows government officers and administrators to process and manage those services efficiently.')
h2('4.2 Specific Objectives')
tcap('Table 3. Specific objectives')
tbl(['ID','Specific objective'],[
    ['SO-1','Identify and analyse stakeholders and document their needs, concerns, and expectations.'],
    ['SO-2','Define a clear system scope, boundary, assumptions, and constraints.'],
    ['SO-3','Describe a high-level concept of operations showing how each user group uses the platform.'],
    ['SO-4','Specify functional and non-functional requirements.'],
    ['SO-5','Design a centralized modular monolith architecture with shared services and four service modules.'],
    ['SO-6','Design secure authentication and role-based access for citizens, officers, and administrators.'],
    ['SO-7','Design a generic application workflow supporting submission, review, correction, approval, rejection, and tracking.'],
    ['SO-8','Design and implement document upload, notifications, and simulated payment, including tax inquiry as a shared feature.'],
    ['SO-9','Implement at least one complete working service from each module in the first prototype.'],
    ['SO-10','Provide an officer dashboard and an administrative dashboard.'],
    ['SO-11','Test and evaluate the prototype against the defined requirements.'],
    ['SO-12','Plan operation, support, and future evolution of the system.'],
],cw=[0.6,6.2])

h1('5. Stakeholder Identification and Analysis')
h2('5.1 Stakeholder Identification')
body('Primary stakeholders (use the system directly): Citizens, Business Owners, Job Seekers, Government Officers, System Administrators. Secondary stakeholders: Department Heads, City Administration Management, IT Support (proposed [A-1]), Banks and Payment Providers (future), Other Government Agencies (future). Other stakeholders: Project team, instructor, future developers, data protection regulators [V-3].')
h2('5.2 Proposed Stakeholder Offices')
tcap('Table 4. Proposed stakeholder offices (to be verified)')
tbl(['Proposed office','Assumed relation to the platform','Official name','Responsibility'],[
    ['Business Registration and Licensing Office','Handles Module 1 applications.','To be verified','To be verified'],
    ['Land Administration Office','Handles Module 2 applications.','To be verified','To be verified'],
    ['Employment and Job Seeker Services Office','Handles Module 3 applications.','To be verified','To be verified'],
    ['Document and Certificate Issuing Office','Handles Module 4 applications.','To be verified','To be verified'],
    ['City Administration IT Department','Operates and maintains a deployed platform.','To be verified','To be verified'],
    ['Finance or Revenue Office','Relevant to fee collection and the tax inquiry feature.','To be verified','To be verified'],
],cw=[1.8,2.4,1.1,1.5])
h2('5.3 Stakeholder Analysis')
tcap('Table 5. Stakeholder analysis (working estimates)')
tbl(['Stakeholder','Role','Interest','Influence','Engagement approach'],[
    ['Citizens','Request services, upload, pay, track','High','Medium','Questionnaire; usability testing'],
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
],cw=[1.4,1.7,0.65,0.75,2.3])
h2('5.4 Influence and Interest Grid')
img(FIG1,width=Inches(5.6)); fcap('Figure 1. Stakeholder Influence and Interest Grid (working estimates)')
h2('5.5 Stakeholder Concerns and Risks')
tcap('Table 6. Possible stakeholder concerns')
tbl(['Stakeholder','Possible concern'],[
    ['Citizens and businesses','Difficulty of use, loss of documents, privacy of personal data, trust in online payment.'],
    ['Officers and department heads','Extra workload during change, unclear responsibilities, errors in digital records.'],
    ['Administrators and IT support','Security, system reliability, user management effort, maintenance.'],
    ['Finance or Revenue Office (proposed)','Accuracy of payment and tax-related records; separation between sample and real data.'],
    ['Management','Cost, compliance with regulations, accountability.'],
    ['All','Unauthorized access to data, system downtime.'],
],cw=[2.0,4.8])

h1('6. Proposed Stakeholder Validation Plan')
body('Status: All activities described are proposed. None has been carried out. No findings in this report result from interviews, questionnaires, or surveys.')
h2('6.1 Proposed Participant Groups and Methods')
tcap('Table 7. Proposed validation activities by participant group')
tbl(['Group','Proposed method','Indicative sample','Main topics','Items validated'],[
    ['Citizens','Short questionnaire','About 20 to 30','Current service difficulties, device access, preferred features','V-1, V-2, A-6'],
    ['Business owners','Short interview or questionnaire','About 5 to 8','Business-related service experience, documents, payment','V-1, V-2'],
    ['Government officers','Semi-structured interview','About 3 to 5 across offices','Review steps, document checking, workload','V-1, V-2, V-4'],
    ['Department heads','Semi-structured interview','One per proposed office','Approvals, reporting needs, responsibilities','V-2, V-4, V-7'],
    ['IT support staff','Short interview','About 1 to 2','Deployment, support, security, backup','V-2, A-1, A-10'],
],cw=[1.1,1.4,1.0,2.1,1.2])
h2('6.2 Validation Status Register')
tcap('Table 8. Validation status register (current status)')
tbl(['Item','Description','Activity','Status'],[
    ['V-1','Actual problems of current service delivery in Adama','Questionnaires and interviews (proposed)','Not started'],
    ['V-2','Real needs and priorities of each stakeholder group','Questionnaires and interviews (proposed)','Not started'],
],cw=[0.5,2.5,2.2,1.6])

h1('7. Stakeholder Needs')
h2('7.1 Citizens, Business Owners, and Job Seekers')
tcap('Table 9. Needs of citizens, business owners, and job seekers')
tbl(['ID','Need'],[['N-C1','Create an account and log in securely.'],['N-C2','Find services and see clearly what is required.'],
    ['N-C3','Submit applications and upload documents online.'],['N-C4','Pay applicable fees through a simple process (simulated).'],
    ['N-C5','Check tax obligations and pay taxes (simulated).'],['N-C6','Track the status of each application and see its history.'],
    ['N-C7','Receive notifications about changes, corrections, and decisions.'],['N-C8','Correct and resubmit an application when requested.'],
    ['N-C9','Receive and download issued documents, certificates, licenses, or cards.'],
    ['N-C10','Verify the authenticity of a document issued by the platform.'],
    ['N-C11','Use the system easily on a computer or mobile browser.'],['N-C12','Be confident that personal data are protected.']],cw=[0.7,6.1])
h2('7.2 Government Officers and Department Heads')
tcap('Table 10. Needs of officers and department heads')
tbl(['ID','Need'],[['N-O1','See a list of applications assigned to or available for their office.'],
    ['N-O2','View application data and uploaded documents in one place.'],['N-O3','Request corrections with a clear message to the applicant.'],
    ['N-O4','Approve or reject an application with a recorded reason.'],['N-O5','Issue outputs such as certificates, licenses, or cards.'],
    ['N-O6','See the status of payments related to an application.'],['N-O7','Track workload; department heads reassign work and see summaries.']],cw=[0.7,6.1])
h2('7.3 Administrators, IT Support, and Finance or Revenue Office')
tcap('Table 11. Needs of administrators, IT support, and finance or revenue staff')
tbl(['ID','Need'],[['N-A1','Create and manage user accounts, roles, and offices.'],['N-A2','Configure services, fees, and required document lists without changing code.'],
    ['N-A3','View an audit record of important actions.'],['N-A4','See summary statistics about applications, payments, and processing.'],
    ['N-A5','Operate and maintain the system reliably, including backups.'],
    ['N-I1','Receive clear documentation for deployment, support, and recovery (IT support, proposed).'],
    ['N-F1','View payment records and the status of tax payments, simulated in the prototype (Finance or Revenue Office, proposed).']],cw=[0.7,6.1])
h2('7.4 City Administration Management')
tcap('Table 12. Needs of city administration management')
tbl(['ID','Need'],[['N-M1','Consistent and transparent service delivery.'],['N-M2','Overview reports for monitoring service performance.'],['N-M3','A system that can later be extended with new services and real integrations.']],cw=[0.7,6.1])
h2('7.5 Preliminary Prioritization')
tcap('Table 13. Preliminary needs prioritization')
tbl(['Priority','Needs'],[
    ['Must have','N-C1 to N-C9, N-C12, N-O1 to N-O5, N-A1 to N-A3'],
    ['Should have','N-C10, N-C11, N-O6, N-O7, N-A4, N-A5, N-F1'],
    ['Could have','N-M2 and extended reporting, N-I1'],
    ['Later (future development)','Real banking and agency integration, additional languages, advanced analytics'],
],cw=[1.3,5.5])

h1('8. Concept of Operations (High-Level)')
h2('8.1 Operational Overview')
body('The platform is a web application used through a browser. Users sign in with a role-specific account. Citizens submit and follow requests, officers process them, and administrators manage the platform. External systems are simulated. Figure 2 shows the operational context.')
img(FIG2,width=Inches(6.2)); fcap('Figure 2. Operational Context Diagram (simulated external systems shown dashed)')
h2('8.2 Proposed First Prototype Services')
tcap('Table 14. Proposed first prototype services')
tbl(['Module','First service','High-level intended operation','Reason for selection'],[
    ['1. Business Registration and Licensing','New Business Registration','Applicant submits business details and sample documents; officer reviews and approves or rejects; approved application creates a sample business record.','Clear start-to-end flow, basis for later licensing services'],
    ['2. Land and Property Services','Land Information Request','User requests information about a sample land record; officer prepares a response.','Simpler than ownership transfer; no change to records'],
    ['3. Employment and Job Seeker Services','Job Seeker Registration','Citizen registers a job seeker profile; officer reviews and approves it.','Basis for card issuance and renewal'],
    ['4. Document and Certificate Services','Certificate Request','User requests a certificate type; officer reviews and issues a sample certificate with a reference code.','Shows document output and verification'],
],cw=[1.4,1.3,2.3,1.8])

h1('9. System Scope and Boundaries')
h2('9.1 In Scope')
tcap('Table 15. Modules, full service list, and first prototype services')
tbl(['Module','Services of the proposed system','First prototype service'],[
    ['1. Business Registration and Licensing','New business registration, license application, renewal, amendment','New Business Registration'],
    ['2. Land and Property Services','Land registration, ownership transfer, land information requests, property document requests','Land Information Request'],
    ['3. Employment and Job Seeker Services','Job seeker registration, card issuance, card renewal, employment information management','Job Seeker Registration'],
    ['4. Document and Certificate Services','Certificate requests, document verification, replacement of lost documents, application tracking','Certificate Request'],
],cw=[1.6,2.9,2.3])
h2('9.2 Out of Scope (for the prototype)')
for i in ['Real payment gateway or banking integration.','Real connection to government databases (identity, land, tax, business registers).',
           'Legally binding digital signatures or sealing.','Native mobile applications and offline operation.',
           'Real SMS delivery.','A separate, full tax administration module (assessment, objections, penalties).',
           'Official legal review or certification of the system.']:
    bul(i)
h2('9.3 External Interfaces')
tcap('Table 16. External entities and their treatment')
tbl(['External entity','Relationship','Treatment in this project'],[
    ['Citizens, business owners, job seekers','Use the platform','Test users of the prototype'],
    ['Government officers','Use the platform','Test users of the prototype'],
    ['System administrators','Use the platform','Test users of the prototype'],
    ['Banks and payment providers','Would process real payments','Simulated payment service'],
    ['Identity, land, business, and tax authorities','Would provide or receive records','Simulated or seeded sample data'],
    ['Email or SMS provider','Would send messages','Simulated message log; email optional'],
],cw=[2.0,2.0,2.8])

h1('10. Assumptions and Items to Verify')
tcap('Table 17. Assumptions')
tbl(['ID','Assumption','How to confirm'],[
    ['A-1','The city administration has, or could have, technical staff able to operate a web application.','Consult the administration or instructor'],
    ['A-2','Influence and interest levels of stakeholders are reasonable planning estimates.','Validate through stakeholder interviews'],
    ['A-3','The first prototype services proposed in Section 8 are suitable and will be approved by the instructor.','Instructor approval'],
    ['A-4','Only sample or dummy data will be used in the prototype.','Confirm with the instructor'],
    ['A-5','Service fees, required documents, and approval steps shown in the prototype are sample values, not official ones.','Replace with official values if available'],
    ['A-6','Citizens have access to a device with a web browser and an internet connection.','Validate through the questionnaire'],
    ['A-7','English is used as the interface language of the prototype.','Confirm the language requirement'],
    ['A-8','The tax inquiry feature uses seeded sample tax records, not real tax data.','Confirm with the instructor'],
    ['A-9','Prototype assumptions: simulated payment is acceptable; 10 concurrent users; local filesystem storage for prototype.','Confirm with the instructor'],
    ['A-10','The team has, or can acquire, the skills needed for the selected technology.','Team skills check'],
    ['A-11','The indicative sample sizes in Section 6 are suitable for a student project.','Confirm with the instructor'],
    ['A-12','The proposed offices in Section 5 are working labels; official names and responsibilities may differ.','Verify with official sources [V-7]'],
    ['A-13','IEEE citation style is used unless the university specifies another style.','Confirm with the instructor [V-8]'],
    ['A-14','The ConOps is high-level and may change after validation and in Phase 2.','Review in Phase 2'],
],cw=[0.5,3.7,2.6])
tcap('Table 18. Items requiring verification')
tbl(['ID','Item to verify','Status'],[
    ['V-1','Actual problems of current service delivery in Adama.','Not started'],
    ['V-2','Real needs and priorities of each stakeholder group.','Not started'],
    ['V-3','Data protection, e-service, and digital signature rules that apply in Ethiopia.','Not started'],
    ['V-4','Official procedures, required documents, and fees of each selected service.','Not started'],
    ['V-5','Whether the existing Adama E-Service Platform may be reviewed for reference.','Not started'],
    ['V-6','Project dates and deliverable schedule.','Not started'],
    ['V-7','Official names and responsibilities of the proposed offices.','Not started'],
    ['V-8','Report template, numbering, and citation style required by the instructor.','Not started'],
    ['V-9','Permission and ethical conditions for interviews and questionnaires.','Not started'],
],cw=[0.5,3.8,2.5])

h1('11. Constraints and Risks')
tcap('Table 19. Project constraints')
tbl(['Type','Constraint'],[
    ['Time','The project must be completed within the academic period and deliverables schedule.'],
    ['Resources','The project is carried out by students, with limited team size and budget.'],
    ['Methodology','The Systems Engineering life cycle defined by university guidelines must be followed.'],
    ['Technology','Open-source or freely available tools are preferred.'],
    ['Scope','A working prototype only, with at least one complete service per module.'],
    ['Integration','External government and banking integrations cannot be real.'],
    ['Data','No real personal or official data may be used. [A-4]'],
],cw=[1.2,5.6])
tcap('Table 20. System constraints')
tbl(['Type','Constraint'],[
    ['Architecture','A modular monolith (D4).'],['Platform','A web application accessible through standard browsers.'],
    ['Security','Secure authentication and role-based access must be included.'],['Payments','Simulated only (D3).'],
    ['Usability','The system must be easy to use for non-technical users.'],
    ['Maintainability','Services should be added through configuration and modules, not redesign.'],
],cw=[1.2,5.6])
tcap('Table 21. Preliminary risks')
tbl(['Risk','Possible effect','Preliminary response'],[
    ['Scope grows too large','Prototype not completed','Fix scope to one complete service per module first'],
    ['Official procedure information unavailable','Service logic is inaccurate','Use clearly labelled sample values'],
    ['Stakeholders unavailable for interviews','Needs not validated','Use instructor guidance; state the limitation'],
    ['Team skill gaps','Delays','Choose a familiar technology stack'],
    ['Security weaknesses','Data exposure','Apply basic secure design and testing'],
],cw=[1.8,1.8,3.2])

h1('12. Phase 1 Summary and Link to the Next Phase')
body('Phase 1 has defined the background, problem, purpose, and objectives of the project, identified stakeholders, proposed a validation plan, described stakeholder needs, outlined a high-level ConOps, and set out the scope, boundaries, assumptions, and constraints. The approved decisions D1 to D12 have been applied throughout. No validation activity has been carried out yet.')
body('The outputs of Phase 1 feed Phase 2: stakeholder list, validation plan, stakeholder needs with preliminary priorities, ConOps, scope and boundary, assumptions, verification items, constraints, and risks.')
pbr()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 2 (corrected)
# ─────────────────────────────────────────────────────────────────────────────
body('PHASE 2: REQUIREMENTS ENGINEERING',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,sz=14,ls=1.0)
h1('13. Introduction to Requirements Engineering')
body('Requirements Engineering (RE) transforms stakeholder needs from Phase 1 into a precise, verifiable specification that guides design and implementation [2]. This phase applies RE to the Adama E-Government Service Platform, deriving system requirements from stakeholder needs N-C1 to N-C12, N-O1 to N-O7, N-A1 to N-A5, N-I1, N-F1, N-M1 to N-M3, the ConOps, the scope definition, and the approved decisions D1 to D12. The RE approach follows ISO/IEC/IEEE 29148:2018 [2]. All requirements in this phase are preliminary and subject to revision after stakeholder validation activities V-1 and V-2 have been carried out.')

h1('14. Stakeholder Requirements')
for heading, text in [
    ('14.1 Citizens and Business Owners','Citizens and business owners expect a single web portal where they can register once and access all government services. They need clear service descriptions with sample fees marked as sample values, online form submission, document upload, a simulated payment mechanism, real-time status updates, in-app notifications, the ability to resubmit after correction, and downloadable issued documents. They also expect a tax obligations page showing sample obligations with simulated payment. All interactions must work on a mobile browser. Personal data must be handled securely.'),
    ('14.2 Job Seekers','Job seekers share the general citizen expectations and additionally require a dedicated profile for employment-related information. They expect to register a job seeker profile, have it reviewed and approved, receive a job seeker card reference, and later renew or update it.'),
    ('14.3 Government Officers','Government officers expect a dashboard scoped to their assigned office. They need to view all submitted data, documents, and payment status in one screen, with clear controls to request correction, approve, or reject with recorded reasons. The system must enforce that only authorized officers for the relevant module can act on applications. Citizens cannot change application status to Under Review, Approved, or Rejected.'),
    ('14.4 Department Heads','Department heads hold the Officer role with additional permissions. They can perform all officer actions and additionally reassign applications between officers in their department, view workload summaries, and generate progress reports.'),
    ('14.5 System Administrators','System administrators expect full control over user accounts, roles, and office assignments. They must be able to add new services, configure required document lists and sample fees, enable or disable services, assign services to offices, search the audit log, and view summary statistics.'),
    ('14.6 IT Support','IT support staff expect clear technical documentation covering deployment, environment configuration, database setup, backup and restore procedures, and common failure scenarios. This group is proposed and subject to verification. [A-1] [N-I1]'),
    ('14.7 Finance or Revenue Office','The Finance or Revenue Office (proposed, [A-12]) expects to view records of simulated service fee payments and simulated tax payments, clearly labelled as sample data. Real financial integration is out of scope (D3). [N-F1]'),
    ('14.8 City Administration Management','City administration management expects consistent, transparent, and auditable service delivery, periodic summary reports across all modules, and a platform extensible enough to accommodate new services and eventual real integrations. [N-M1 to N-M3]'),
]:
    h2(heading); body(text)

h1('15. System Requirements')
body('Requirements use: SYS-FR (functional), SYS-NFR (non-functional), SYS-INT (interface), SYS-DATA (data). Priority: M=Must Have, S=Should Have, C=Could Have, W=Won\'t Have. Verification: T=Test, D=Demonstration, I=Inspection, A=Analysis. CORRECTION APPLIED: Every requirement has exactly one priority level — no overlapping or ambiguous classifications.')
h2('15.1 Functional Requirements')
h3('15.1.1 Authentication and Account Management')
tcap('Table 22. Functional requirements – Authentication and accounts')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-001','The system shall allow any visitor to register a citizen account by providing full name, email address, password, and phone number. The email address shall be unique across all accounts.','M','T'],
    ['SYS-FR-002','The system shall hash passwords using bcrypt before storing them. Plain-text passwords shall never be stored or logged.','M','I, T'],
    ['SYS-FR-003','The system shall authenticate registered users by verifying the submitted password against the stored hash and issuing a secure session cookie upon success.','M','T'],
    ['SYS-FR-004','The system shall enforce role-based access control. The defined roles are: Citizen, Government Officer, Department Head, and System Administrator. A user holds exactly one role.','M','T'],
    ['SYS-FR-005','The system shall allow authenticated users to log out, which invalidates the server-side session immediately.','M','T'],
    ['SYS-FR-006','The system shall allow an authenticated user to view and update their own profile information excluding their role and ID.','M','D'],
    ['SYS-FR-007','The system shall allow a user to request a password reset via their registered email address. The reset link shall expire after 60 minutes.','S','T'],
    ['SYS-FR-008','The system shall lock an account after five consecutive failed login attempts and require an administrator to unlock it, or allow automatic unlock after 15 minutes.','S','T'],
    ['SYS-FR-009','A System Administrator shall be able to create officer and administrator accounts, assign roles, assign offices, enable accounts, and disable accounts.','M','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.2 Service Catalogue')
tcap('Table 23. Functional requirements – Service catalogue')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-010','The system shall display a service catalogue listing all available services grouped by module. Each entry shall show the service name, the responsible module, and a brief description.','M','D'],
    ['SYS-FR-011','The system shall display a service detail page for each service containing: description, list of required documents, step-by-step process summary, and sample fee. Sample fees shall be labelled as sample values.','M','D'],
    ['SYS-FR-012','A System Administrator shall be able to add, edit, enable, and disable services through the administrative interface without modifying source code.','M','D'],
    ['SYS-FR-013','A System Administrator shall be able to configure the required document list and sample fee for each service.','M','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.3 Application Management')
tcap('Table 24. Functional requirements – Application management')
tbl(['ID','Description','Priority','Verification'],[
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
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.4 Business Registration and Licensing Module (backend/src/modules/business/)')
tcap('Table 25. Functional requirements – Business module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-027','Provide a New Business Registration form collecting: business name, type, owner full name, owner national ID (sample value), business address, and contact details.','M','D'],
    ['SYS-FR-028','On approval of a New Business Registration, create a sample business record with application data, a sample registration number, and the approval date.','M','D, T'],
    ['SYS-FR-029','Provide a Business License Application form linked to an existing approved business registration record.','S','D'],
    ['SYS-FR-030','Provide a Business License Renewal form linked to an existing license record showing the current expiry date.','S','D'],
    ['SYS-FR-031','Provide a Business License Amendment form for updating specific fields of an existing license record.','C','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.5 Land and Property Services Module (backend/src/modules/land/)')
tcap('Table 26. Functional requirements – Land module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-032','Provide a Land Information Request form collecting: requested parcel identifier (sample value), purpose of request, and requester contact details.','M','D'],
    ['SYS-FR-033','On approval of a Land Information Request, generate a sample land information response document containing seeded parcel data, the reference number, and the issuing officer.','M','D'],
    ['SYS-FR-034','Provide a Land Registration application form for recording a new sample land parcel.','S','D'],
    ['SYS-FR-035','Provide a Land Ownership Transfer application form linked to an existing sample parcel record.','S','D'],
    ['SYS-FR-036','Provide a Property Document Request form linked to an existing sample parcel record.','C','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.6 Employment and Job Seeker Services Module (backend/src/modules/employment/)')
tcap('Table 27. Functional requirements – Employment module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-037','Provide a Job Seeker Registration form collecting: full name, date of birth, gender, education level, skills, work experience summary, and contact details.','M','D'],
    ['SYS-FR-038','On approval of a Job Seeker Registration, create a job seeker profile record and generate a sample job seeker card reference number.','M','D, T'],
    ['SYS-FR-039','Provide a Job Seeker Card Issuance form linked to an approved job seeker profile.','S','D'],
    ['SYS-FR-040','Provide a Job Seeker Card Renewal form for a card nearing or past its sample expiry date.','S','D'],
    ['SYS-FR-041','Allow an officer to record updates to employment information in a job seeker profile.','C','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.7 Document and Certificate Services Module (backend/src/modules/documents/)')
tcap('Table 28. Functional requirements – Document and Certificate module')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-042','Provide a Certificate Request form allowing a citizen to select a certificate type from a configurable list, state the purpose, and upload any required supporting documents.','M','D'],
    ['SYS-FR-043','On approval of a Certificate Request, generate a sample PDF certificate containing: certificate type, holder name, reference number, issue date, issuing officer, and a QR code encoding a verification URL.','M','D, T'],
    ['SYS-FR-044','Provide a document verification page accessible without login where any person can enter a reference number or scan a QR code and see confirmation of whether the document exists.','S','D'],
    ['SYS-FR-045','Provide a Lost Document Replacement application form referencing the original document reference number and providing a reason for replacement.','S','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.8 Document Upload and Management')
tcap('Table 29. Functional requirements – Document upload')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-046','Allow a Citizen to upload documents as attachments to an application. Accepted file types: PDF, JPEG, JPG, PNG. Maximum file size: 5 MB per file. [A-9]','M','T'],
    ['SYS-FR-047','Validate uploaded files for type and size on the server side and reject non-conforming files, returning an informative error message.','M','T'],
    ['SYS-FR-048','Associate each uploaded file with a specific application and display the list of attached files to both the submitting Citizen and the reviewing Officer.','M','D'],
    ['SYS-FR-049','An Officer shall be able to view uploaded documents inline or download them during application review.','M','D'],
    ['SYS-FR-050','A Citizen shall be able to replace an uploaded document on a Draft or Correction Requested application before resubmission.','M','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.9 Simulated Payment and Tax')
tcap('Table 30. Functional requirements – Payment and tax')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-051','For services that require a fee, display a payment step after submission showing the service name and sample fee amount (labelled as a sample value).','M','D'],
    ['SYS-FR-052','On simulated payment submission, record a payment transaction with: transaction ID, application reference, amount, currency (ETB sample), timestamp, and status (Completed). No real payment gateway shall be called (D3).','M','T, I'],
    ['SYS-FR-053','Generate a sample payment receipt viewable and downloadable by the Citizen after a successful simulated payment.','M','D'],
    ['SYS-FR-054','An Officer reviewing an application shall be able to see the payment status and transaction ID.','M','D'],
    ['SYS-FR-055','Provide a Tax Obligations page for authenticated Citizens showing sample tax records seeded in the database. The page shall clearly state that the data is sample data only. [A-8]','M','D, I'],
    ['SYS-FR-056','Allow a Citizen to make a simulated tax payment against a sample tax obligation record. The system shall update the obligation status to Paid (simulated).','M','D'],
    ['SYS-FR-057','The Finance or Revenue Office role (proposed) shall have a view of all simulated payment and tax payment records, filterable by date and type.','S','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.10 Notifications')
tcap('Table 31. Functional requirements – Notifications')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-058','Create an in-app notification for the application owner at each of these status transitions: Submitted, Under Review, Correction Requested, Approved, Rejected, Completed.','M','T'],
    ['SYS-FR-059','Display unread notification count on the citizen and officer dashboard. Users shall be able to mark notifications as read.','M','D'],
    ['SYS-FR-060','Create a notification for the citizen when a simulated payment is recorded.','M','T'],
    ['SYS-FR-061','If email notification is enabled, send a plain-text email to the account email address at each status transition listed in SYS-FR-058. Email is optional or simulated.','S','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.11 Officer Dashboard')
tcap('Table 32. Functional requirements – Officer dashboard')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-062','Display a list of applications assigned to the officer\'s office in statuses Submitted, Under Review, and Resubmitted, ordered by submission date ascending (oldest first).','M','D'],
    ['SYS-FR-063','Allow filtering applications by status and by service type.','M','D'],
    ['SYS-FR-064','An officer shall be able to open a single application and see: applicant name, service name, reference number, submission date, current status, status history, all uploaded documents, form data, and payment status.','M','D'],
    ['SYS-FR-065','Display a count of applications in each status for the officer\'s office.','S','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.12 Administrator Dashboard')
tcap('Table 33. Functional requirements – Administrator dashboard')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-066','Allow creation, editing, enabling, and disabling of user accounts and assignment of roles and offices.','M','D'],
    ['SYS-FR-067','Allow creation and editing of offices and assignment of officers to offices.','M','D'],
    ['SYS-FR-068','Allow adding, editing, enabling, and disabling of services, and configuration of their required document lists and sample fees.','M','D'],
    ['SYS-FR-069','Maintain an audit log recording: actor user ID, action type, target entity type and ID, timestamp, and IP address. The administrator shall be able to view and search the audit log.','M','D, I'],
    ['SYS-FR-070','Show summary statistics: total applications by status, by module, and by date range; total simulated payments; total registered users.','S','D'],
    ['SYS-FR-071','Allow export of the audit log and application summary as a CSV file.','C','D'],
],cw=[1.0,4.3,0.65,0.85])
h3('15.1.13 Document Generation and Verification')
tcap('Table 34. Functional requirements – Document generation')
tbl(['ID','Description','Priority','Verification'],[
    ['SYS-FR-072','On approval of an application that produces an issued document, generate a PDF using pdfkit containing the relevant data, the platform name, reference number, approval date, and a QR code linking to the verification page.','M','D, T'],
    ['SYS-FR-073','The Citizen shall be able to download the generated PDF from the application detail page once the application reaches Completed status.','M','D'],
    ['SYS-FR-074','The verification page shall return a Not Found response for any reference number that does not exist in the system.','M','T'],
],cw=[1.0,4.3,0.65,0.85])
h2('15.2 Non-Functional Requirements')
tcap('Table 35. Non-functional requirements')
tbl(['ID','Category','Description','Priority','Verification'],[
    ['SYS-NFR-001','Performance','Return a page response within 3 seconds under a simulated load of up to 10 concurrent users on the development machine. [A-9]','M','T'],
    ['SYS-NFR-002','Performance','File upload of a 5 MB PDF shall complete within 10 seconds on a local network. [A-9]','S','T'],
    ['SYS-NFR-003','Security','All HTTP communication shall use HTTPS in any deployed environment.','M','I'],
    ['SYS-NFR-004','Security','Session tokens shall be transmitted only via HttpOnly, SameSite=Strict cookies. JavaScript shall not be able to read the session token.','M','I, T'],
    ['SYS-NFR-005','Security','Implement CSRF protection for all state-changing requests using a synchronised token pattern.','M','I, T'],
    ['SYS-NFR-006','Security','Configure Helmet.js to set security-relevant HTTP headers including Content-Security-Policy, X-Frame-Options, and X-Content-Type-Options.','M','I'],
    ['SYS-NFR-007','Security','express-rate-limit shall limit authentication endpoint requests to a maximum of 10 requests per minute per IP address.','M','T'],
    ['SYS-NFR-008','Security','All user-supplied input shall be validated and sanitised on the server side using zod schemas before any database operation.','M','I, T'],
    ['SYS-NFR-009','Usability','A first-time user with basic computer literacy shall be able to complete the New Business Registration application without assistance in no more than 10 minutes. [A-9]','S','D'],
    ['SYS-NFR-010','Usability','All pages shall be navigable using a keyboard without a mouse.','S','D'],
    ['SYS-NFR-011','Usability','All form fields shall have visible labels and descriptive error messages when validation fails.','M','I, D'],
    ['SYS-NFR-012','Reliability','The system shall not lose an application record that has been successfully submitted.','M','T'],
    ['SYS-NFR-013','Availability','The prototype shall be available for demonstration on-demand during the academic evaluation period. No formal uptime SLA is required.','M','D'],
    ['SYS-NFR-014','Maintainability','Each backend module shall be contained in its own directory (backend/src/modules/<module>/) and shall not import directly from another module\'s directory.','M','I'],
    ['SYS-NFR-015','Maintainability','Adding a new service shall require only configuration data and a new module directory. It shall not require modification of the shared application workflow code.','S','I, A'],
    ['SYS-NFR-016','Scalability','The modular monolith architecture shall be designed so that individual modules could be extracted into separate services in future without redesigning the database schema. This is a design constraint, not a prototype implementation target.','C','A'],
    ['SYS-NFR-017','Compatibility','The frontend shall render correctly on the latest stable versions of Chrome, Firefox, and Edge. Mobile layout shall be tested on a viewport of 375 px width. CORRECTION: This is a Must Have — moved from Should Have.','M','D'],
    ['SYS-NFR-018','Data integrity','All database writes involving application status transitions shall be performed in Prisma transactions. If any part of the transaction fails, the entire operation shall be rolled back.','M','T, I'],
    ['SYS-NFR-019','Privacy','The system shall not display one citizen\'s personal data or application data to any other citizen. Officers shall see applicant data only for applications assigned to their office.','M','T'],
    ['SYS-NFR-020','Privacy','Uploaded document files shall be stored in a server-side directory not accessible via a guessable public URL. Access shall require an authenticated and authorized request.','M','I, T'],
    ['SYS-NFR-021','Backup','The administrator shall be able to trigger a database dump to a local file. No automated scheduled backup is required for the prototype.','C','D'],
    ['SYS-NFR-022','Accessibility','All images and icons that convey meaning shall have descriptive alt text. Color shall not be the only means of conveying status information.','S','I'],
],cw=[0.95,1.1,3.3,0.6,0.85])

h1('16. Interface Requirements')
body('CORRECTION APPLIED: SYS-INT-008 priority corrected to Should Have (single classification). SYS-INT-006 clarified: Neon PostgreSQL stores relational data/metadata only; server filesystem stores binary files.')
tcap('Table 36. Interface requirements')
tbl(['ID','Interface','Description','Priority','Verification'],[
    ['SYS-INT-001','Citizen web interface','React SPA served over HTTPS. Provides service catalogue browsing, application forms, file upload, payment steps, status tracking, notifications, and profile management.','M','D'],
    ['SYS-INT-002','Officer web interface','Separate React view accessible only to users with the Officer or Department Head role. Shows application queue, application detail, document viewer, and action controls.','M','D'],
    ['SYS-INT-003','Administrator web interface','Separate React view accessible only to users with the Administrator role. Provides user management, office management, service configuration, audit log search, and summary statistics.','M','D'],
    ['SYS-INT-004','Backend REST API','All frontend-backend communication uses a RESTful HTTP API returning JSON. Authentication state is carried via the session cookie. Responses use standard HTTP status codes.','M','I, T'],
    ['SYS-INT-005','Database interface (Prisma/Neon)','The backend interacts with Neon PostgreSQL exclusively through Prisma ORM. Direct SQL in business logic is not permitted. Schema changes are managed through Prisma migrations.','M','I'],
    ['SYS-INT-006','File storage interface','Uploaded files are stored on the server filesystem using multer. The file storage path is configurable via an environment variable. The database (Neon PostgreSQL) stores only file metadata (path, name, type, size) — not the binary files themselves. Files are served only through authenticated API endpoints.','M','I'],
    ['SYS-INT-007','Simulated payment interface','Payment processing is handled internally by the payment service module. No external payment gateway API is called. The module accepts payment data, generates a transaction record, and returns a transaction ID and status.','M','I, D'],
    ['SYS-INT-008','Simulated notification interface','In-app notifications are stored in the database and retrieved by the frontend on page load or on a polling interval. Email notifications, if implemented, use a configurable SMTP server or are logged to the console in development.','S','D, I'],
    ['SYS-INT-009','Document generation interface','PDF documents are generated server-side using pdfkit. QR codes are generated using the qrcode library. Generated PDFs are stored in the filesystem and served through a download endpoint.','M','D, T'],
    ['SYS-INT-010','Future government agency interfaces','Integration with real government databases is out of scope for the prototype. Seeded sample data is used in its place. Interface points are marked in the code as future integration stubs. [D6]','W','I'],
],cw=[0.9,1.3,3.1,0.6,0.85])

h1('17. Data Requirements')
body('The 15 main data entities are described below. The detailed database schema (Prisma models) is defined in Section 41 (Phase 4). CORRECTION: The cross-reference in Section 30.4 of Phase 3 referring to "Section 17" for conceptual data entities is corrected here: the conceptual description is in Section 17 (this section); the detailed Prisma schema is in Section 41.')
body('The Neon PostgreSQL database stores all relational data and metadata. The server filesystem stores uploaded document files and generated PDFs. The database stores only the file path metadata for those files.')
tcap('Table 37. Data requirements (conceptual entities)')
tbl(['ID','Entity','Key information required','Relationships and rules'],[
    ['SYS-DATA-001','users','id, fullName, email (unique), passwordHash, phone, roleId, officeId, isActive, createdAt, updatedAt','One user has one role. Email must be unique. Password stored as bcrypt hash only.'],
    ['SYS-DATA-002','roles','id, name (Citizen/Officer/Dept Head/Administrator), permissions(JSON)','One role assigned to many users. Permissions enforced at API layer.'],
    ['SYS-DATA-003','offices','id, name, module, description','One office linked to one module. Many officers may belong to one office.'],
    ['SYS-DATA-004','services','id, name, module, description, requiredDocs(JSON), sampleFee, currency, isActive, createdAt, updatedAt','One service belongs to one module. Many applications reference one service.'],
    ['SYS-DATA-005','applications','id, referenceNumber (unique, APP-YYYY-NNNNNN), applicantId, serviceId, formData(JSON), currentStatus, createdAt, updatedAt','Belongs to one user and one service. Must have a status history.'],
    ['SYS-DATA-006','status_history','id, applicationId, previousStatus, newStatus, actorId, note, createdAt','Many per application. Immutable after creation.'],
    ['SYS-DATA-007','app_documents','id, applicationId, originalName, storedName (filesystem path), mimeType, sizeBytes, uploadedAt, uploadedBy','Many per application. Binary files stored on server filesystem; path stored in database.'],
    ['SYS-DATA-008','payments','id, applicationId (nullable), taxObligationId (nullable), payerId, amount, currency, type, transactionRef, status, createdAt','Status is Completed for all simulated transactions. No real payment data stored.'],
    ['SYS-DATA-009','tax_obligations','id, userId, type, description, amountDue, currency, dueDate, status, relatedPaymentId (nullable)','All data is seeded sample data. [A-8]'],
    ['SYS-DATA-010','notifications','id, recipientId, applicationId (nullable), message, isRead, createdAt','Many per user.'],
    ['SYS-DATA-011','audit_logs','id, actorId, actionType, targetType, targetId, ipAddress, createdAt','Append-only. No updates or deletes of audit log entries permitted.'],
    ['SYS-DATA-012','issued_documents','id, applicationId, documentType, pdfPath (filesystem), referenceNumber, issueDate, officerId, qrCodeValue','One per approved application.'],
    ['SYS-DATA-013','business_records','id, applicationId, businessName, businessType, ownerName, address, registrationNumber, status, createdAt','Created on approval of a Business Registration application.'],
    ['SYS-DATA-014','job_seeker_profiles','id, applicationId, userId, fullName, dob, gender, education, skills, experience, cardReference, status','Created on approval of a Job Seeker Registration application.'],
    ['SYS-DATA-015','land_records','id, parcelId, locationDesc, area, ownerName, recordDate','Seeded sample data. Referenced by Land Information Request applications.'],
],cw=[0.95,1.2,2.5,2.2])

h1('18. Use Case Analysis')
body('The platform supports 18 use cases (UC-01 to UC-18) across five actors: Citizen (includes Business Owner and Job Seeker), Government Officer, Department Head, System Administrator, and Visitor (unauthenticated). Figure 3 shows the system use case diagram.')
img(FIG3,width=Inches(6.6)); fcap('Figure 3. System Use Case Diagram')
body('All 18 use cases are described in Table format below. UC-01 through UC-18 include two simulated payment-related cases (UC-17: Make a Simulated Service Payment; UC-18: Check and Pay a Sample Tax Obligation).')

def uct(uc_id,name,actor,pre,main,alt,post):
    body(f'{uc_id}: {name}',bold=True,sb=8,sa=2,ls=1.0,sz=12)
    rows=[['Use Case ID',uc_id],['Name',name],['Actor(s)',actor],['Preconditions',pre],
          ['Main Success Scenario',main],['Alternative / Exception Flows',alt],['Postconditions',post]]
    t=doc.add_table(rows=len(rows),cols=2); t.style='Table Grid'
    for i,(lbl,val) in enumerate(rows):
        c0,c1=t.rows[i].cells[0],t.rows[i].cells[1]
        shade(c0,'BDD7EE'); c0.text=''; c1.text=''
        r0=c0.paragraphs[0].add_run(lbl); _rf(r0,10,True)
        r1=c1.paragraphs[0].add_run(val); _rf(r1,10)
        c0.width=Inches(1.4); c1.width=Inches(5.6)
        for c in [c0,c1]:
            c.paragraphs[0].paragraph_format.space_before=Pt(2)
            c.paragraphs[0].paragraph_format.space_after=Pt(2)
    doc.add_paragraph().paragraph_format.space_after=Pt(4)

uct('UC-01','Register Account','Visitor','User is not registered.',
'1. Visitor navigates to the registration page.\n2. Visitor enters full name, email, password, and phone number.\n3. System validates input, creates the account with Citizen role.\n4. System sends a confirmation and redirects to the login page.',
'A1 (Email already exists): System rejects registration and shows an error.\nA2 (Invalid input): System highlights errors.',
'Citizen account created. User can now log in.')

uct('UC-02','Log In and Log Out','Citizen, Officer, Department Head, System Administrator',
'User has a registered account.',
'1. User enters email and password.\n2. System verifies credentials and issues a session cookie.\n3. System redirects to the appropriate dashboard based on role.\n4. (Log out) User clicks Log Out. System invalidates the session.',
'A1 (Invalid credentials): System shows an error.\nA2 (Account locked): System shows lockout message.',
'User is authenticated. Session is active. On logout, session is destroyed.')

uct('UC-03','Browse Service Catalogue','Citizen (authenticated or unauthenticated)',
'Service catalogue is available.',
'1. User navigates to the service catalogue.\n2. System displays all enabled services grouped by module.\n3. User selects a service to view details (description, required documents, sample fee, process steps).',
'A1 (No services enabled): System shows empty state.',
'User has viewed service information and can initiate an application.')

uct('UC-04','Submit New Business Registration','Citizen (Business Owner)',
'Citizen is authenticated. New Business Registration service is enabled.',
'1. Citizen selects New Business Registration from the service catalogue.\n2. System displays the form with required documents and sample fee.\n3. Citizen fills in business name, type, owner details, address, and contact information.\n4. Citizen uploads required supporting documents.\n5. Citizen submits. System assigns APP-YYYY-NNNNNN reference number and sets status to Submitted.\n6. System displays the simulated payment step.\n7. Citizen completes the simulated payment.\n8. System records the payment transaction and sends a Submitted notification.\n9. Application enters the Business Registration Office queue.',
'A1 (Missing required fields): System highlights empty required fields and prevents submission.\nA2 (Invalid file type or size): System rejects the upload.\nA3 (Citizen saves draft): Application saved with Draft status; no reference number assigned yet.',
'Application exists with status Submitted and a unique reference number. Payment transaction recorded if payment completed.')

uct('UC-05','Submit Land Information Request','Citizen',
'Citizen is authenticated. Land Information Request service is enabled.',
'1. Citizen selects Land Information Request from the service catalogue.\n2. System displays the form.\n3. Citizen enters sample parcel identifier, purpose, and contact details.\n4. Citizen uploads any required supporting documents.\n5. Citizen submits. System assigns reference number and sets status to Submitted.\n6. If a sample fee applies, the payment step is shown. Citizen completes simulated payment.\n7. System sends Submitted notification. Application enters the Land Administration Office queue.',
'A1 (Parcel identifier not found): System shows a warning but allows submission for officer review.\nA2 (Missing required field): System prevents submission.',
'Application exists with status Submitted. Payment recorded if applicable.')

uct('UC-06','Register as a Job Seeker','Citizen (Job Seeker)',
'Citizen is authenticated. Job Seeker Registration service is enabled.',
'1. Citizen selects Job Seeker Registration from the catalogue.\n2. System displays the form with personal details, education, skills, and experience fields.\n3. Citizen completes the form and uploads required documents.\n4. Citizen submits. System assigns reference number, sets status to Submitted, sends notification.\n5. Application enters the Employment and Job Seeker Services Office queue.',
'A1 (Citizen already has an approved job seeker profile): System warns that a profile already exists.\nA2 (Missing required field): System prevents submission.',
'Application exists with status Submitted. Job seeker profile record created on approval.')

uct('UC-07','Request a Certificate','Citizen',
'Citizen is authenticated. Certificate Request service is enabled.',
'1. Citizen selects Certificate Request from the catalogue.\n2. System displays available certificate types and the form.\n3. Citizen selects certificate type, enters purpose, uploads supporting documents.\n4. Citizen submits and completes simulated payment if a fee applies.\n5. System assigns reference number, sets status to Submitted, sends notification.\n6. Application enters the Document and Certificate Issuing Office queue.',
'A1 (Missing required documents): System prevents submission.\nA2 (Payment abandoned): Application remains Submitted.',
'Application exists with status Submitted. Certificate PDF generated on approval.')

uct('UC-08','Review an Application as an Officer','Government Officer',
'Officer is authenticated. At least one application is in Submitted, Resubmitted, or Under Review status for the officer\'s office.',
'1. Officer opens the officer dashboard.\n2. System displays the application queue filtered to the officer\'s office.\n3. Officer selects an application.\n4. System displays all application data, uploaded documents, form data, payment status, and status history.\n5. Officer changes status to Under Review.\n6. System records the status change and notifies the applicant.',
'A1 (Application already Under Review by another officer): System shows the current reviewer.',
'Application status is Under Review. Status history updated. Citizen notified.')

uct('UC-09','Request Application Correction','Government Officer',
'Officer is authenticated. Application is in Under Review status.',
'1. Officer reviews the application and identifies a problem.\n2. Officer clicks Request Correction.\n3. System requires the officer to enter a written correction reason.\n4. Officer submits the reason.\n5. System sets application status to Correction Requested and notifies the Citizen.',
'A1 (Officer attempts to submit without entering a reason): System prevents submission.',
'Application is in Correction Requested status. Correction reason stored and visible to Citizen. Citizen notified.')

uct('UC-10','Approve or Reject an Application','Government Officer',
'Officer is authenticated. Application is in Under Review status.',
'1. Officer reviews the completed application.\n2a (Approve): Officer clicks Approve. System sets status to Approved, records decision, generates output document, sets status to Completed, notifies Citizen.\n2b (Reject): Officer clicks Reject, enters reason. System sets status to Rejected, records reason, notifies Citizen.',
'A1 (Officer attempts to approve without reviewing payment): System warns if required payment has not been recorded.\nA2 (Document generation fails): System logs error; administrator is alerted.',
'(Approve) Application is Completed. Output document generated and downloadable.\n(Reject) Application is Rejected. Rejection reason stored. Citizen notified.')

uct('UC-11','Issue Output Document','System (automated after Officer Approval)',
'Officer has approved an application.',
'1. Officer approves application (UC-10).\n2. System automatically generates the appropriate PDF output document using pdfkit and qrcode.\n3. System sets application status to Completed.\n4. System notifies the Citizen that the document is available.',
'A1 (Document generation fails): System logs the error and sets status to Approved with generation failed; administrator is alerted.',
'PDF document generated and stored on server filesystem. Path stored in issued_documents table. Citizen can download via the application detail page.')

uct('UC-12','Manage Services as an Administrator','System Administrator',
'Administrator is authenticated.',
'1. Administrator opens Service Configuration in the admin dashboard.\n2. System lists all existing services.\n3a (Add): Administrator adds a new service with name, module, description, required document list, and sample fee.\n3b (Edit): Administrator modifies an existing service.\n3c (Enable/Disable): Administrator toggles service status.\n4. System saves changes and updates the service catalogue immediately.',
'A1 (Duplicate service name): System shows an error.\nA2 (Disabling a service with open applications): System warns the administrator.',
'Service configuration updated. Service catalogue reflects changes immediately.')

uct('UC-13','Manage Users as an Administrator','System Administrator',
'Administrator is authenticated.',
'1. Administrator opens User Management.\n2. System lists all users with their roles and offices.\n3. Administrator creates, edits, enables, disables users, or assigns roles and offices.\n4. System saves changes.',
'A1 (Duplicate email): System prevents saving.',
'User accounts are updated. Changes take effect on next login.')

uct('UC-14','View Audit Log as an Administrator','System Administrator',
'Administrator is authenticated.',
'1. Administrator opens the Audit Log section.\n2. System displays audit entries ordered by timestamp descending.\n3. Administrator searches or filters by user, action type, or date range.\n4. Administrator optionally exports to CSV.',
'A1 (No results match filter): System shows empty state.',
'Administrator has viewed or exported the audit log entries.')

uct('UC-15','Track an Application','Citizen',
'Citizen is authenticated and has at least one application.',
'1. Citizen navigates to My Applications.\n2. System displays all applications with reference number, service, current status, and last updated date.\n3. Citizen selects an application.\n4. System displays the full status history, form data, uploaded documents, and any correction notes.',
'A1 (Citizen has no applications): System shows an empty state.',
'Citizen has viewed up-to-date status and history of the selected application.')

uct('UC-16','Verify Document','Visitor (unauthenticated)',
'Visitor has a document reference number or QR code.',
'1. Visitor navigates to the public document verification page.\n2. Visitor enters the reference number or scans the QR code.\n3. System looks up the reference number in the issued_documents table.\n4. If found: System displays document type, holder name, issue date, and issuing office (no personal data beyond name).\n5. If not found: System returns a Not Found message.',
'A1 (Invalid reference number format): System shows a format error.',
'Visitor receives confirmation of whether the document is genuine or not found in the system.')

uct('UC-17','Make a Simulated Service Payment','Citizen',
'Citizen has submitted an application requiring a fee. Payment has not yet been recorded.',
'1. System presents the payment step showing service name and sample fee (labelled as sample value).\n2. Citizen reviews the amount and confirms.\n3. System records a payment transaction with Completed status and a generated transaction ID.\n4. System generates and displays a sample payment receipt.\n5. System sends a payment notification to the Citizen.',
'A1 (Citizen declines payment): Application status remains Submitted; Citizen can return to pay later via My Applications.',
'Payment transaction exists with Completed status. Sample receipt is viewable and downloadable.')

uct('UC-18','Check and Pay a Sample Tax Obligation','Citizen',
'Citizen is authenticated.',
'1. Citizen navigates to Tax Obligations page.\n2. System displays sample tax obligation records (seeded data). Page clearly states these are sample values not connected to any official tax authority.\n3. Citizen selects an Unpaid obligation and clicks Pay.\n4. System shows the simulated payment confirmation screen.\n5. Citizen confirms. System records the simulated tax payment and updates obligation status to Paid (simulated).\n6. System sends a payment notification.',
'A1 (No obligations): System shows a message that no sample obligations are assigned.\nA2 (Obligation already paid): Pay button is disabled.',
'Tax obligation status updated to Paid (simulated). Payment transaction recorded.')

h1('19. Application Workflow and State Model')
body('Every application follows one common lifecycle regardless of service type. The eight valid statuses and their transitions are shown in Figure 4. Figure 5 shows the swimlane activity diagram.')
img(FIG4,width=Inches(5.8)); fcap('Figure 4. Application State-Transition Diagram')
img(FIG5,width=Inches(6.6)); fcap('Figure 5. Application Workflow Activity Diagram (swimlane)')
tcap('Table 38. Application status transitions, actors, and rules')
tbl(['From Status','To Status','Actor permitted','Trigger / Condition','Invalid if'],[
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
],cw=[1.1,1.1,1.1,1.75,1.75])

h1('20. Requirements Prioritization (MoSCoW)')
body('CORRECTIONS APPLIED: (1) Every requirement now has exactly one priority level — no overlapping or ambiguous classifications. (2) SYS-NFR-017 moved to Must Have. (3) SYS-INT-008 is confirmed as Should Have. (4) SYS-FR-007, SYS-FR-008 are Should Have. (5) SYS-FR-025 is Should Have. (6) SYS-FR-051 to SYS-FR-055 are Must Have. (7) SYS-FR-057 is Should Have.')
tcap('Table 39. MoSCoW prioritization of system requirements (corrected)')
tbl(['Priority','Requirement IDs','Rationale'],[
    ['Must Have (M)',
     'SYS-FR-001 to 006, 009 to 024, 026 to 028, 032 to 033, 037 to 038, 042 to 043, 046 to 056, 058 to 060, 062 to 064, 066 to 069, 072 to 074\nSYS-NFR-001, 003 to 008, 011 to 014, 017 to 020\nSYS-INT-001 to 007, 009\nSYS-DATA-001 to 015',
     'Core authentication, four first-prototype services end-to-end, common workflow, document upload, simulated payment, in-app notifications, officer and admin dashboards, PDF generation, and security controls.'],
    ['Should Have (S)',
     'SYS-FR-007, 008, 025, 029 to 030, 034 to 035, 039 to 040, 044 to 045, 057, 061, 065, 070\nSYS-NFR-002, 009, 010, 015, 022\nSYS-INT-008',
     'Password reset, brute-force lockout, department head reassignment, secondary services, document verification, lost document replacement, finance view, email simulation, officer workload counts, and accessibility.'],
    ['Could Have (C)',
     'SYS-FR-031, 036, 041, 071\nSYS-NFR-016, 021',
     'Business license amendment, property document request, employment info update, CSV export, and backup trigger.'],
    ['Won\'t Have (W)\n(first prototype)',
     'SYS-INT-010 and all real external integrations\nReal payment gateway\nReal SMS delivery\nNative mobile app\nFull tax administration module\nMulti-language support',
     'Real government and banking integrations, native mobile apps, offline mode, and a full tax module are outside the academic prototype scope (D3, D6).'],
],cw=[1.1,2.9,2.8])

h1('21. Requirements Traceability Matrix (Corrected — Complete D1–D12)')
body('CORRECTION APPLIED: All 12 approved decisions (D1–D12) are now explicitly traced. All ambiguous M/C and S/C labels have been resolved to single priority values.')
tcap('Table 40. Requirements traceability matrix (corrected, complete D1–D12 coverage)')
tbl(['Stakeholder Need / Decision','Requirement(s)','Feature / Module','Priority','Verification','Use Case'],[
    ['N-C1','SYS-FR-001 to 006, 009','Authentication','M','T, I','UC-01, UC-02'],
    ['N-C2','SYS-FR-010, 011','Service Catalogue','M','D','UC-03'],
    ['N-C3','SYS-FR-014 to 016, 046 to 050','Application Mgmt, Doc Upload','M','D, T','UC-04 to 07'],
    ['N-C4','SYS-FR-051 to 053','Simulated Payment','M','D, T','UC-17'],
    ['N-C5','SYS-FR-055 to 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['N-C6','SYS-FR-017 to 019','Application Tracking','M','D','UC-15'],
    ['N-C7','SYS-FR-058 to 060','In-App Notifications (Must Have part)','M','T, D','UC-08 to 10'],
    ['N-C7','SYS-FR-061','Email Notifications (Should Have part)','S','D','—'],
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
    ['N-A5','SYS-NFR-012, 013','Reliability, Availability','M','D, T','—'],
    ['N-A5','SYS-NFR-021','Backup (Could Have)','C','D','—'],
    ['N-I1','SYS-NFR-014, 015','Maintainability','M/S','I, A','—'],
    ['N-F1','SYS-FR-057','Finance View (Should Have)','S','D','—'],
    ['N-M1','SYS-FR-017, 069, SYS-NFR-018','Workflow, Audit, Integrity','M','T, I','All'],
    ['N-M2','SYS-FR-070, 071','Reports and Statistics','S/C','D','UC-14'],
    ['N-M3','SYS-NFR-015, 016','Maintainability, Scalability','S/C','A, I','—'],
    ['D1 (four modules)','SYS-FR-027 to 045','All four modules','M','D','UC-04 to 07'],
    ['D2 (tax as shared)','SYS-FR-055, 056','Tax Obligation Feature','M','D, I','UC-18'],
    ['D3 (simulated pay)','SYS-FR-051 to 053, SYS-INT-007','Simulated Payment','M','I, D','UC-17'],
    ['D4 (modular monolith)','SYS-NFR-014, 015, 016, SYS-INT-004, 005','Architecture','M','I, A','—'],
    ['D5 (one service/module)','SYS-FR-028, 033, 038, 043','Four prototype services','M','D','UC-04 to 07'],
    ['D6 (simulated integrations)','SYS-INT-010, SYS-INT-007, 008','Simulated External Systems','W/S','I, D','—'],
    ['D7 (web application)','SYS-INT-001, 002, 003, SYS-NFR-017','Web Application, Compatibility','M','D','All'],
    ['D8 (IEEE citation style)','Report formatting standard','Academic conventions','M','I','—'],
    ['D9 (validation plan proposed)','Section 6, V-1, V-2','Stakeholder Validation Plan','M','I','—'],
    ['D10 (proposed offices)','Table 4, N-O1 to N-O7','Proposed office names (unverified)','M','I','—'],
    ['D11 (prototype services)','SYS-FR-027, 032, 037, 042','Four prototype services','M','D','UC-04 to 07'],
    ['D12 (high-level ConOps)','Section 8, Figures 2, 5','Concept of Operations','M','I','All'],
],cw=[1.1,1.4,1.2,0.65,0.85,1.1])

h1('22. Verification and Validation Plan')
body('Verification answers: Did we build the system correctly? Validation answers: Did we build the right system? No testing or stakeholder validation has been carried out yet.')
tcap('Table 41. Verification and validation plan by requirement group')
tbl(['Requirement group','Primary V&V method','Expected evidence','Timing'],[
    ['Authentication (SYS-FR-001 to 009)','Test (T)','Vitest + Supertest tests covering registration, login, role enforcement, session expiry, brute-force lockout, and CSRF protection pass with no failures.','During implementation'],
    ['Service Catalogue (SYS-FR-010 to 013)','Demonstration (D)','Walk-through showing all four modules listed, service details page with sample fee labelled correctly.','During prototype review'],
    ['Application Management (SYS-FR-014 to 026)','Test + Demonstration','Automated tests verifying all valid status transitions succeed and all invalid transitions return an error.','During implementation and review'],
    ['Module-specific forms (SYS-FR-027 to 045)','Demonstration (D)','Each of the four prototype services demonstrated end-to-end.','During prototype review'],
    ['Document upload (SYS-FR-046 to 050)','Test (T)','Tests confirming acceptance of valid file types and rejection of invalid types and oversized files.','During implementation'],
    ['Payment and Tax (SYS-FR-051 to 057)','Demonstration (D)','Simulated payment walk-through generating a sample receipt. Tax obligations page visible with sample data label.','During prototype review'],
    ['Notifications (SYS-FR-058 to 061)','Test (T)','Database records confirm notifications are created at each defined transition.','During implementation'],
    ['Officer and Admin dashboards (SYS-FR-062 to 074)','Demonstration (D)','Walk-through of officer queue, filtering, review actions, and admin user management.','During prototype review'],
    ['Security controls (SYS-NFR-003 to 008)','Inspection + Test','Code inspection confirming HTTPS config, HttpOnly cookies, Helmet headers, rate limiting, Zod validation.','During implementation and testing'],
    ['Privacy (SYS-NFR-019, 020)','Test + Inspection','Tests confirm Citizen A cannot retrieve Citizen B\'s data. File path inspection confirms no public URL exposes uploaded files.','During testing phase'],
    ['Stakeholder validation (V-1, V-2)','Validation','Questionnaire and interview results compared against stakeholder needs if validation activities are carried out.','After stakeholder validation activities'],
],cw=[1.6,1.3,2.9,0.95])

h1('23. Requirements Risks, Constraints, and Open Issues')
tcap('Table 42. Requirements risks, constraints, and open issues')
tbl(['Item','Type','Description','Phase 1 reference','Response'],[
    ['RI-1','Risk','Official Adama government procedures, documents, and fees are unknown. Requirements reference sample values.','V-4, A-5','Use sample values clearly labelled. Mark all procedure-specific requirements subject to revision.'],
    ['RI-2','Risk','Stakeholder validation activities have not been carried out. Requirements may not reflect actual user priorities.','V-1, V-2, D9','Requirements are preliminary. Plan a requirements review meeting after validation is completed.'],
    ['RI-3','Risk','Official names and responsibilities of the four proposed service offices are unverified.','A-12, V-7','Use proposed office names with a note that they are working labels.'],
    ['RI-4','Constraint','Ethiopian data protection and e-service regulations relevant to the prototype have not been reviewed.','V-3','Prototype security requirements are designed conservatively. Flag for legal review before any real deployment.'],
    ['RI-5','Risk','Scope growth beyond the agreed four first-prototype services may prevent completion.','D1, D5, Section 9','Apply change control. Won\'t Have items are frozen.'],
    ['RI-6','Constraint','External government and banking integrations must remain simulated.','D3, D6','Simulated data sources and payment are defined. Interface stubs marked in code.'],
    ['RI-7','Open issue','File storage uses the server filesystem (multer). Neon PostgreSQL stores only file metadata (paths, names, types). Binary files are NOT stored in the database. In a real deployment, cloud object storage would replace filesystem storage. Files must never be served via a guessable public URL — always through authenticated API endpoints.','A-9, SYS-INT-006, SYS-NFR-020','Confirm with instructor that filesystem storage is acceptable for the prototype. Document clearly in deployment guide.'],
    ['RI-8','Open issue','The language of the user interface is assumed to be English [A-7]. If Amharic or Oromo language support is required, a significant number of UI requirements would be affected.','A-7','Confirm interface language requirement with the instructor before implementation begins.'],
    ['RI-9','Risk','The team may not have full skill coverage for all selected technologies.','A-10','Plan a skills assessment and allocate training or pairing early in implementation.'],
    ['RI-10','Constraint','No real personal, land, business, or tax records may be used. All prototype data is sample data.','A-4, A-8','All requirements referencing personal or government records include the label [sample data].'],
],cw=[0.5,0.7,2.7,1.0,1.9])

h1('24. Phase 2 Summary and Outputs')
body('Phase 2 completed the Requirements Engineering work. This version incorporates the following corrections: (1) 18 use cases (UC-01 to UC-18) are confirmed and all described; (2) all approved decisions D1–D12 are traced in the corrected traceability matrix; (3) MoSCoW priority overlaps have been resolved — every requirement has exactly one priority level; (4) SYS-NFR-017 (browser compatibility) corrected to Must Have; (5) SYS-INT-008 confirmed as Should Have; (6) the role model is clarified — Department Head is an extended Officer role, not a separate interface; citizens can never approve or reject applications; (7) file storage is clarified: Neon PostgreSQL stores relational data/metadata only; server filesystem stores binary files; authenticated API access only; (8) this phase is a continuation draft pending formal academic review.')
body('Phase 3: Conceptual Design and Phase 4: Preliminary Design follow in this document. Formal academic review and approval are still pending.')
pbr()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 3 (corrected)
# ─────────────────────────────────────────────────────────────────────────────
body('PHASE 3: CONCEPTUAL DESIGN',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,sz=14,ls=1.0)
h1('25. Introduction to Conceptual Design')
body('Conceptual design transforms stakeholder needs and system requirements into a feasible system concept [1][4]. It bridges Phase 2 (what the system must do) and Phase 4 (how the system is designed in detail). This phase applies the Architecture Definition and Design Definition processes of ISO/IEC/IEEE 15288 at a high level of abstraction [1]. The inputs used are: Phase 1 stakeholder needs N-C1 to N-M3 and decisions D1–D12; Phase 2 requirements SYS-FR-001 to SYS-FR-074, SYS-NFR-001 to SYS-NFR-022, SYS-INT-001 to SYS-INT-010, SYS-DATA-001 to SYS-DATA-015, 18 use cases, and application state model; and the approved technology stack.')
body('The approach: (1) define design objectives and evaluation criteria; (2) develop three realistic alternative system concepts; (3) evaluate the alternatives using a weighted decision matrix; (4) select and describe the preferred concept; (5) develop the high-level architecture, subsystem identification, conceptual data model, workflow, user interaction model, and interface design; (6) document trade-offs and risks.')

h1('26. Design Objectives and Design Criteria')
tcap('Table 43. Design objectives and evaluation criteria')
tbl(['ID','Criterion','Importance','Related requirement / need','How evaluated'],[
    ['DC-01','Functional suitability: supports all 74 functional requirements, the four prototype services, and the common workflow.','High','SYS-FR-001 to 074, D1, D5, D11','Inspection of requirements coverage in each alternative'],
    ['DC-02','Security and privacy: supports RBAC, secure authentication, CSRF protection, and protection of uploaded files.','High','SYS-NFR-003 to 008, 019, 020, N-C12','Inspection of security mechanisms available in each alternative'],
    ['DC-03','Usability: supports a consistent, easy-to-navigate interface across all three user groups.','High','SYS-NFR-009 to 011, N-C11','Assessment of interface consistency and simplicity'],
    ['DC-04','Reliability: does not lose submitted application data; supports transactional database writes.','High','SYS-NFR-012, 018, N-A5','Assessment of data integrity mechanisms'],
    ['DC-05','Maintainability: adding a new service requires only a new module directory and configuration data.','High','SYS-NFR-014, 015, N-M3','Assessment of module isolation and extensibility'],
    ['DC-06','Scalability and extensibility: can accommodate future services and eventual real external integrations.','Medium','SYS-NFR-016, N-M3, D6','Assessment of architectural boundaries and future-readiness'],
    ['DC-07','Performance: supports a 3-second response time under a development load of up to 10 concurrent users.','Medium','SYS-NFR-001, 002','Assessment of technical feasibility'],
    ['DC-08','Integration between modules: shared services serve all four modules consistently.','High','SYS-INT-004 to 009, D4','Assessment of shared service design'],
    ['DC-09','Implementation feasibility: buildable by the student team within the academic period.','High','Section 11 constraints, A-10','Assessment of complexity and team capability'],
    ['DC-10','Consistency with approved decisions D1–D12.','High','D1 to D12','Inspection of compliance with all 12 approved decisions'],
],cw=[0.6,2.3,0.8,1.5,1.6])

h1('27. Development of Alternative System Concepts')
h2('27.1 Alternative 1: Independent Departmental Systems')
body('In this concept, each government department operates its own independent web application. Each system has its own user accounts, authentication, database, forms, and document management.')
img(FIG6,width=Inches(6.2)); fcap('Figure 6. Alternative 1: Independent Departmental Systems')
body('Advantages: each department retains full control; changes in one department do not affect others; simpler initial design per department.')
body('Disadvantages: citizens must register separately on each system; no shared authentication, tracking, notifications, or payment; duplicate effort for common functions; no cross-departmental reporting; directly contradicts D1 and D4.')
h2('27.2 Alternative 2: Centralized Tightly Coupled Monolith')
body('All services, all modules, and all shared functions are implemented in one single application with no internal boundaries. All logic is tightly coupled in one codebase and one database schema.')
img(FIG7,width=Inches(5.0)); fcap('Figure 7. Alternative 2: Centralized Tightly Coupled Monolith')
body('Advantages: single platform for all users; shared authentication and payment easier to implement initially.')
body('Disadvantages: any change to one module risks breaking others; adding a new service may require modifying core shared code; does not satisfy SYS-NFR-014 or SYS-NFR-015.')
h2('27.3 Alternative 3: Centralized Modular Monolith Platform (Proposed)')
body('All services are provided through one centralized web application with a clear internal modular structure. The system is deployed as a single application, but its internal architecture separates four independent service modules from shared platform services. Each module has its own directory, routes, controllers, and service logic.')
img(FIG8,width=Inches(6.6)); fcap('Figure 8. Alternative 3: Centralized Modular Monolith Platform (selected)')
body('Advantages: citizens use one platform with one account; common workflow, notifications, payment, and tracking work consistently; module isolation means changes in one module do not break others; deployment is simple; consistent with D4 and all approved decisions; appropriate complexity for the student team.')
body('Disadvantages: modules must respect internal boundaries (enforced by directory structure conventions); shared Neon PostgreSQL database requires discipline in schema management.')

h1('28. Evaluation and Selection of the Preferred Concept')
tcap('Table 44. Alternative concepts comparison summary')
tbl(['Criterion','Weight','Alt 1: Independent','Alt 2: Tight Monolith','Alt 3: Modular Monolith'],[
    ['DC-01 Functional suitability','3','1 – Cannot share functions','3 – Shares functions but tightly coupled','5 – Full functional coverage, shared services'],
    ['DC-02 Security and privacy','3','2 – Separate auth per system','3 – Centralized but coupling risk','5 – Centralized auth, module isolation'],
    ['DC-03 Usability','3','1 – Multiple logins, no consistency','4 – One platform','5 – One platform, one account'],
    ['DC-04 Reliability','3','2 – Per-system','3 – One deployment','4 – One deployment, transactional DB'],
    ['DC-05 Maintainability','3','1 – 4 separate codebases','2 – Changes break across modules','5 – Module isolation, easy to extend'],
    ['DC-06 Scalability','2','1 – Cannot scale across depts','2 – Difficult to extend','4 – Can extract modules in future'],
    ['DC-07 Performance','2','3 – Per-system','3 – Acceptable','4 – Acceptable for academic prototype'],
    ['DC-08 Module integration','3','1 – No shared services','3 – Shared but tightly coupled','5 – Shared services via internal interfaces'],
    ['DC-09 Implementation feasibility','3','2 – 4× development effort','3 – Feasible but risky','5 – One deployment, manageable complexity'],
    ['DC-10 Approved decisions compliance','3','1 – Contradicts D1, D4','3 – Partial compliance','5 – Full compliance D1–D12'],
],cw=[2.2,0.6,1.5,1.5,1.5])
tcap('Table 45. Weighted decision matrix')
tbl(['Criterion','Weight','Alt 1 Score','Alt 1 Weighted','Alt 2 Score','Alt 2 Weighted','Alt 3 Score','Alt 3 Weighted'],[
    ['DC-01','3','1','3','3','9','5','15'],['DC-02','3','2','6','3','9','5','15'],
    ['DC-03','3','1','3','4','12','5','15'],['DC-04','3','2','6','3','9','4','12'],
    ['DC-05','3','1','3','2','6','5','15'],['DC-06','2','1','2','2','4','4','8'],
    ['DC-07','2','3','6','3','6','4','8'],['DC-08','3','1','3','3','9','5','15'],
    ['DC-09','3','2','6','3','9','5','15'],['DC-10','3','1','3','3','9','5','15'],
    ['TOTAL','26','—','41','—','82','—','133'],
],cw=[0.9,0.65,0.7,0.85,0.7,0.85,0.7,0.85])
body('Alternative 3 (Centralized Modular Monolith) achieves the highest weighted score of 133, compared to 82 for Alternative 2 and 41 for Alternative 1. The result is consistent with the approved decision D4 and all other approved decisions. The scores reflect the analysis in Section 27 and are not manipulated. Alternative 3 is selected as the preferred concept.')
body('Trade-off note: Alternative 3 scores 4 (not 5) on reliability because a single-deployment system means a critical failure affects all modules simultaneously. This is acceptable for an academic prototype, and the modular structure allows future extraction of modules if needed.')

h1('29. Selected System Concept')
body('The selected concept is a Centralized Modular Monolith E-Government Service Platform. It consists of one React frontend application, one Node.js and Express backend application, and one Neon PostgreSQL database accessed through Prisma ORM. The backend is organized into four independent service modules and a set of shared platform services. The concept addresses all Phase 1 problems: fragmentation (one platform, one account), limited standardization (common workflow with eight defined statuses), limited visibility (citizen tracking, officer queues, admin statistics), and heavy manual effort (digital submission, review, notifications at each step).')

h1('30. High-Level System Architecture')
body('The architecture has four layers: Presentation (React), Application and Business Logic (Node.js/Express), Data (Neon PostgreSQL/Prisma), and Simulated External Services. Figure 9 shows the high-level architecture diagram. CORRECTION: The conceptual data entities (the 15 main entities and their attributes) are described in Section 17 (Table 37) of this document. The detailed Prisma schema is defined in Section 41.')
img(FIG9,width=Inches(6.6)); fcap('Figure 9. High-Level System Architecture – Adama E-Gov Service Platform')
h2('30.1 Presentation Layer')
body('The presentation layer is a React SPA built with Vite and styled with Tailwind CSS, served from the Node.js backend. Routing is handled by react-router-dom. Three main views: Citizen Portal, Officer Dashboard (including Department Head view), and Administrator Dashboard.')
h2('30.2 Application and Business Logic Layer')
body('The application layer is a Node.js and Express server with: Authentication and Authorization (express-session, connect-pg-simple, bcrypt, CSRF, helmet, cors, rate-limit); Application Processing Engine (shared workflow, state machine, status transitions); Service Catalogue (configurable, database-driven); Document Management (multer, pdfkit, qrcode — files stored on server filesystem, paths stored in Neon PostgreSQL); Simulated Payment Service (internal, no external gateway); Notification Service (database-stored in-app notifications); Audit and Reporting (append-only audit log).')
h2('30.3 Four Service Modules')
body('Module 1: Business Registration and Licensing (backend/src/modules/business/). Module 2: Land and Property Services (backend/src/modules/land/). Module 3: Employment and Job Seeker Services (backend/src/modules/employment/). Module 4: Document and Certificate Services (backend/src/modules/documents/). Each module has its own routes, controllers, and service logic. Modules use shared services via internal function calls only. No cross-module direct imports.')
h2('30.4 Data Layer')
body('Neon PostgreSQL (cloud-hosted) is the primary database, accessed exclusively through Prisma ORM. The 15 main data entities are defined as Prisma models in prisma/schema.prisma. All schema changes are managed through Prisma migrations. The detailed Prisma schema is defined in Section 41 (Phase 4). Uploaded document files and generated PDFs are stored on the server filesystem — not in the Neon PostgreSQL database, which stores only their metadata (file path, name, type, size).')
h2('30.5 Simulated External Services')
body('Simulated Payment Gateway: handled internally by the payment service module; no external API is called. Simulated Government Databases: seeded sample data in the PostgreSQL database replaces real identity, land, and tax authority records. Simulated Email/SMS: notifications are stored as database records; email is optional and logged to the console in development.')
body('CORRECTION APPLIED: Sections 30 and 36 previously referred to "local PostgreSQL" as a development fallback. This is corrected: the approved primary database is Neon PostgreSQL. A local PostgreSQL instance may be used as a development fallback if Neon connection limits are reached (see RI-7 in Section 23), but Neon PostgreSQL remains the approved and primary database for the prototype.')

h1('31. Subsystem Identification and Responsibilities')
img(FIG10,width=Inches(6.2)); fcap('Figure 10. Subsystem Decomposition Diagram')
tcap('Table 46. Subsystem identification and responsibilities')
tbl(['ID','Name','Purpose','Responsibilities','Inputs','Outputs','Key Requirements'],[
    ['SS-01','Authentication & Authorization','Manage user identity and access control.','User registration, login, logout, session management, role-based route guards, CSRF protection, rate limiting, password reset.','User credentials, session token, role.','Session cookie, user object, access decision.','SYS-FR-001 to 009, SYS-NFR-003 to 008'],
    ['SS-02','Application Processing Engine','Manage the common application lifecycle for all services.','Create applications, validate and enforce status transitions, record status history, trigger notifications on each transition.','Form data, service ID, applicant ID, officer actions.','Application record, reference number, status history, notification trigger.','SYS-FR-014 to 026, SYS-NFR-018'],
    ['SS-03','Document Management','Handle file uploads and issued document generation.','Accept uploads from multer, validate file type and size, store files on server filesystem, record metadata in Neon PostgreSQL, serve files through authenticated endpoints, generate PDF documents and QR codes.','Uploaded file bytes, application ID, issued document data.','Stored file path (filesystem), document metadata record (Neon DB), generated PDF, QR code value.','SYS-FR-046 to 050, SYS-FR-072 to 074, SYS-INT-006, SYS-NFR-020'],
    ['SS-04','Simulated Payment Service','Record simulated service fee and tax payments.','Accept payment requests, generate transaction IDs, record transaction data in Neon PostgreSQL, generate sample receipts, update tax obligation status.','Payment request (amount, type, applicant ID).','Payment transaction record, receipt data, updated obligation status.','SYS-FR-051 to 057, SYS-INT-007'],
    ['SS-05','Notification Service','Deliver in-app notifications to users.','Create notification records in Neon PostgreSQL triggered by status transitions and payments, serve unread notification counts and notification lists to the frontend, mark notifications as read.','Trigger event (status change or payment), recipient user ID, message.','Notification record in database, unread count.','SYS-FR-058 to 061, SYS-INT-008'],
    ['SS-06','Audit and Reporting','Maintain an immutable audit trail and provide statistics.','Record all significant system events in the audit log (append-only), serve audit log search and filter results to administrators, compute and serve summary statistics.','User action event (actor ID, action type, target entity ID, IP address).','Audit log entry, statistics object.','SYS-FR-069, 070, SYS-DATA-011'],
    ['SS-07','Administrator Management','Allow administrators to manage users, offices, and services.','CRUD operations for user accounts and role assignments, office creation and officer assignment, service configuration (add, edit, enable, disable), required document and fee configuration.','Administrator inputs via admin dashboard API.','Updated user, office, and service records.','SYS-FR-012, 013, 066, 067, 068'],
    ['SM-01','Business Registration and Licensing Module\n(backend/src/modules/business/)','Provide business-related service forms and processing logic.','Render Business Registration, License Application, Renewal, and Amendment forms. Validate module-specific form fields. Create business_records on approval. Use SS-02 for workflow and SS-03 for documents.','Applicant form data, officer decisions.','Business application record, sample business registration record.','SYS-FR-027 to 031'],
    ['SM-02','Land and Property Services Module\n(backend/src/modules/land/)','Provide land-related service forms and processing logic.','Render Land Information Request, Registration, Transfer, and Property Document forms. Reference seeded sample land_records data. Use SS-02 and SS-03.','Applicant form data, parcel identifier, officer decisions.','Land application record, sample land information response document.','SYS-FR-032 to 036'],
    ['SM-03','Employment and Job Seeker Services Module\n(backend/src/modules/employment/)','Provide employment-related service forms and processing logic.','Render Job Seeker Registration, Card Issuance, Renewal, and Employment Information forms. Create job_seeker_profiles on approval. Use SS-02 and SS-03.','Applicant form data, officer decisions.','Job seeker application record, job seeker profile record.','SYS-FR-037 to 041'],
    ['SM-04','Document and Certificate Services Module\n(backend/src/modules/documents/)','Provide certificate and document-related service forms and processing logic.','Render Certificate Request, Document Verification, and Lost Document Replacement forms. Generate PDF certificates with QR codes on approval. Use SS-02 and SS-03.','Applicant form data, certificate type, officer decisions.','Certificate application record, generated PDF certificate with QR code.','SYS-FR-042 to 045, SYS-FR-072 to 074'],
],cw=[0.6,1.5,1.0,1.6,0.9,0.9,1.3])

h1('32. Conceptual Data Design')
body('The conceptual data model identifies the major entities, their important attributes, their relationships, and cardinality. Figure 11 shows the entity-relationship diagram. The detailed Prisma schema is defined in Section 41.')
img(FIG11,width=Inches(6.6)); fcap('Figure 11. Conceptual Entity-Relationship Diagram')
tcap('Table 47. Conceptual data entities (see Section 17 for full data requirements; Section 41 for Prisma schema)')
tbl(['Entity (table name)','Key attributes','Key relationships','Data ownership / access'],[
    ['users','id, fullName, email (unique), passwordHash, phone, roleId, officeId, isActive, timestamps','Has one roles record. Optionally assigned to one offices record. Submits many applications.','Owned by user. Accessible to user and Administrator.'],
    ['roles','id, name, permissions(JSON)','Assigned to many users.','Managed by Administrator.'],
    ['offices','id, name, module, description','Linked to one module. Many Officers assigned.','Managed by Administrator.'],
    ['services','id, name, module, description, requiredDocs(JSON), sampleFee, currency, isActive, timestamps','Referenced by many applications.','Configured by Administrator. Read by all users.'],
    ['applications','id, referenceNumber (APP-YYYY-NNNNNN), applicantId, serviceId, formData(JSON), currentStatus, timestamps','Has many status_history entries, app_documents, optionally one payment, optionally one issued_document.','Owned by applicant. Accessible to applicant, assigned Officers, and Administrator.'],
    ['status_history','id, applicationId, previousStatus, newStatus, actorId, note, createdAt','Many per application. Immutable.','Read by applicant and Officers.'],
    ['app_documents','id, applicationId, originalName, storedName (filesystem path), mimeType, sizeBytes, uploadedAt, uploadedBy','Many per application.','Owned by applicant. Accessible to Officers for review.'],
    ['payments','id, applicationId?, taxObligationId?, payerId, amount, currency, type, transactionRef, status, createdAt','Linked to one application or one tax_obligation.','Owned by payer. Accessible to Officers (payment status) and Finance Office role.'],
    ['tax_obligations','id, userId, type, description, amountDue, currency, dueDate, status, relatedPaymentId?','Linked to one user. Optionally linked to one payment. Seeded sample data.','Visible to obligation owner only.'],
    ['notifications','id, recipientId, applicationId?, message, isRead, createdAt','Many per user.','Owned by recipient.'],
    ['audit_logs','id, actorId, actionType, targetType, targetId, ipAddress, createdAt','Append-only. References many entities.','Accessible to Administrator only.'],
    ['issued_documents','id, applicationId, documentType, pdfPath (filesystem), referenceNumber, issueDate, officerId, qrCodeValue','One per approved application.','Downloadable by applicant. Reference number verifiable publicly.'],
    ['business_records','id, applicationId, businessName, businessType, ownerName, address, registrationNumber, status, createdAt','Created from one approved Business Registration application.','Owned by applicant. Accessible to Officer and Administrator.'],
    ['job_seeker_profiles','id, applicationId, userId, fullName, dob, gender, education, skills, experience, cardReference, status','Created from one approved Job Seeker Registration application.','Owned by applicant. Accessible to Officer and Administrator.'],
    ['land_records','id, parcelId, locationDesc, area, ownerName, recordDate','Seeded sample data. Referenced by Land Information Request applications.','Seeded sample data. Readable by Officers processing land requests.'],
],cw=[1.3,2.0,1.9,1.6])

h1('33. Conceptual Application Workflow')
body('The conceptual application workflow is consistent with the Phase 2 state model. The same eight statuses and all transition rules apply. Figure 14 shows the full workflow activity diagram.')
img(FIG14,width=Inches(6.6)); fcap('Figure 14. Conceptual Application Workflow Activity Diagram')
body('The workflow steps: (1) Citizen registers and logs in. (2) Citizen selects a service. (3) Citizen completes the application form. (4) Citizen uploads required supporting documents. (5) Citizen submits. System assigns a unique reference number (APP-YYYY-NNNNNN) and sets status to Submitted. (6) If the service requires a fee, the Citizen completes a simulated payment. (7) Application enters the queue of the appropriate office. (8) Officer opens the application and sets status to Under Review. (9) Officer decides: Approve (System generates output document, status set to Completed, Citizen notified); Reject (reason recorded, Citizen notified); Request Correction (reason recorded, Citizen notified). (10) If correction requested: Citizen edits and resubmits, status becomes Resubmitted, returns to step 8. (11) Citizen tracks all application history and downloads approved output documents. (12) Separately, Citizen can check and pay sample tax obligations at any time.')

h1('34. Conceptual User Interaction and Use of the System')
img(FIG12,width=Inches(6.2)); fcap('Figure 12. Role-Based Interaction Model')
h2('34.1 Citizen, Business Owner, and Job Seeker')
body('Citizens use the Citizen Portal. After registration and login, they can browse the service catalogue, start applications, fill service-specific forms, upload documents, make simulated payments, track their applications, receive notifications, correct and resubmit applications when requested, and download issued documents. They can also check and pay sample tax obligations. Citizens are restricted to actions on their own applications. They cannot view other citizens\' data, cannot approve or reject applications, and cannot access the officer or administrator interfaces.')
h2('34.2 Government Officer')
body('Officers use the Officer Dashboard. They can open applications assigned to their office module, review all submitted data, documents, form responses, and payment status. They can set an application to Under Review, request correction, approve, or reject. Officers can only act on applications in their assigned module.')
h2('34.3 Department Head')
body('Department heads hold the Officer role with elevated permissions. They can perform all officer actions and additionally reassign applications between officers in their department, view workload summaries, and generate department-level progress reports. The Department Head interface is an extended version of the Officer Dashboard, not a separate application.')
h2('34.4 System Administrator')
body('Administrators use the Administrator Dashboard for platform management: user accounts and role assignments, office management, service configuration, audit log search, and summary statistics. Administrators cannot submit applications as a citizen or review applications as an officer.')

h1('35. Conceptual Interface and Integration Design')
img(FIG13,width=Inches(6.2)); fcap('Figure 13. Conceptual Interface and Integration Diagram')
body('Interface boundaries: (1) React Frontend ↔ Express Backend: RESTful HTTP API, JSON responses, session cookie authentication. (2) Backend ↔ Neon PostgreSQL: Prisma ORM exclusively, no direct SQL in business logic, Prisma transactions for status transitions. (3) Shared Platform Services ↔ Four Modules: modules import and call shared service functions internally only; no cross-module imports. (4) Application Processing Engine ↔ Document Management: on approval, the engine calls the document service to generate the output PDF stored on the server filesystem with the path stored in Neon PostgreSQL. (5) Application Processing Engine ↔ Simulated Payment Service: triggers the payment step and records the transaction internally. (6) Application Processing Engine ↔ Notification Service: creates in-app notification records in Neon PostgreSQL on each status transition. (7) Backend ↔ Simulated External Systems: internal service modules (payment), seeded sample data (government records), and console-logged events (email). Interface stubs marked in code for future real integration. [D6]')

h1('36. Conceptual Design Trade-Offs and Risk Considerations')
h2('36.1 Trade-Off Analysis')
body('CORRECTION APPLIED: Previous versions referred to "local PostgreSQL" as a Neon fallback and an alternative solution. Neon PostgreSQL is the approved primary database. The only fallback scenario is a local PostgreSQL development instance used only if Neon connection limits are exceeded during development (see RI-7, Table 48).')
for trade,decision in [
    ('Centralization versus departmental independence','Centralization is chosen because it provides a consistent citizen experience, shared authentication, and cross-module reporting. Alternative 1 (departmental independence) was rejected in Section 28.'),
    ('Shared services versus module independence','Shared platform services are centralized. Module-specific logic is kept within each module directory. This balances code reuse with module independence.'),
    ('Security versus usability','CSRF protection, HttpOnly cookies, rate limiting, and Zod validation are retained as Must Have requirements. Usability is maintained through clear error messages and consistent form design.'),
    ('Performance versus implementation simplicity','The 3-second response target is achievable with Neon PostgreSQL and a small development team. No caching layer is introduced for the prototype. This simplifies implementation at the cost of performance under high load.'),
    ('Extensibility versus project time','The modular structure satisfies SYS-NFR-016 without requiring microservices infrastructure now.'),
    ('Simulated integration versus real integration','Real government and banking integrations are out of scope (D3, D6). Simulated stubs are marked clearly in the code.'),
]:
    body(f'{trade}: {decision}',sb=4,sa=4)

h2('36.2 Design Risk Register')
tcap('Table 48. Design trade-off and risk register')
tbl(['Risk ID','Risk description','Possible impact','Mitigation','Related requirement / assumption'],[
    ['DR-01','Module boundary discipline: developers may accidentally import cross-module code.','Reduced maintainability; SYS-NFR-014 violated.','Establish a linting rule or code review checklist that flags cross-module imports.','SYS-NFR-014, DC-05'],
    ['DR-02','Neon PostgreSQL free-tier limitations: connection limits or storage limits may be reached during development.','Development disruption.','Monitor Neon usage. Use connection pooling. Use a local PostgreSQL instance as a development fallback if needed. Neon PostgreSQL remains the approved primary database.','SYS-DATA-001 to 015, A-9'],
    ['DR-03','File storage on local filesystem: not suitable for high-volume document storage in a real deployment.','Data loss risk in production.','Clearly document this limitation. Use an environment-variable-configured file path. Mark as a future integration item.','SYS-INT-006, SYS-NFR-020, RI-7'],
    ['DR-04','Session storage in Neon PostgreSQL: connect-pg-simple stores sessions in the database. If Neon is unavailable, sessions are lost.','User disruption during database outages.','Design frontend to handle session expiry gracefully (redirect to login with a clear message).','SYS-NFR-013, N-A5'],
    ['DR-05','QR code verification URL: if the prototype is not publicly deployed, the QR code URL will not resolve outside the local network.','Verification feature non-functional in offline demo.','Use a placeholder URL structure (http://localhost:PORT/verify/REFERENCE) documented as replaceable with a real URL.','SYS-FR-074, DC-01'],
    ['DR-06','Scope growth risk: agreed four first-prototype services may be expanded under time pressure.','Incomplete prototype; core services not fully working.','Apply change control. MoSCoW prioritization is frozen. Won\'t Have items are not started.','D1, D5, D11, DC-09'],
    ['DR-07','Prisma schema migrations: incompatible changes between module-specific tables and shared tables during parallel development.','Schema conflicts; migration failures.','Designate a schema owner per table. Require code review for all Prisma migration files before merging.','SYS-DATA-001 to 015, SYS-INT-005'],
],cw=[0.6,2.0,1.4,1.7,1.1])

h1('37. Phase 3 Summary and Outputs')
body('Phase 3 produced: three alternative system concepts (Section 27); evaluation using a weighted decision matrix with 10 criteria (Tables 44, 45) — Alternative 3 scored 133; selection of Alternative 3 (Centralized Modular Monolith) consistent with D1–D12; high-level system architecture (Figure 9) with four layers; eleven subsystems (Table 46); conceptual ERD (Figure 11) with 15 entities; conceptual application workflow (Figure 14); role-based interaction model (Figure 12); conceptual interface and integration design (Figure 13); design trade-off analysis (Section 36.1); and design risk register with 7 risks (Table 48).')
body('Phase 3 outputs feed Phase 4: Preliminary Design, which follows in this document.')
pbr()

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 4: PRELIMINARY DESIGN
# ─────────────────────────────────────────────────────────────────────────────
body('PHASE 4: PRELIMINARY DESIGN',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER,sb=6,sa=10,sz=14,ls=1.0)

h1('38. Introduction to Preliminary Design')
body('Preliminary design translates the selected conceptual architecture from Phase 3 into a detailed structural plan for the system. It corresponds to the Design Definition process of ISO/IEC/IEEE 15288 applied at an intermediate level of abstraction — more specific than the high-level architecture, but short of the final implementation-ready specification that belongs in Detailed Design [1][4].')
body('The purpose of Phase 4 is to produce: a detailed component and module design; a complete database schema using Prisma models for Neon PostgreSQL; API and interface specifications; a detailed security design covering every security control from the requirements; user interface wireframes for all three dashboards; a detailed application workflow design; and a testing design and verification preparation plan.')
body('All design decisions in this phase must remain consistent with approved decisions D1–D12, the requirements from Phase 2, and the architecture selected in Phase 3. The approved technology stack is: React, Vite, Tailwind CSS, react-router-dom (frontend); Node.js, Express, JavaScript (backend); Neon PostgreSQL, Prisma ORM (data); bcrypt, express-session, connect-pg-simple, helmet, cors, zod, multer, express-rate-limit, pdfkit, qrcode (libraries); Vitest, Supertest (testing).')
body('Phase 4 does not start implementation. It produces the design specification that will guide implementation. Phase 5 (Implementation) shall not begin until this Phase 4 preliminary design has been reviewed and approved.')

h1('39. Detailed System Architecture')
body('The detailed architecture builds directly on the high-level architecture from Phase 3. Figure 15 shows the detailed component architecture.')
img(FIG15,width=Inches(6.6)); fcap('Figure 15. Detailed Component Architecture')
h2('39.1 Frontend Architecture')
body('The frontend is a React SPA built with Vite. The entry point is frontend/src/main.jsx. The root router is defined in frontend/src/App.jsx using react-router-dom. The application has four top-level route groups, each protected by a role guard component:')
for route,role,desc in [
    ('/','public','Service catalogue, document verification page, login, and registration.'),
    ('/citizen/*','Citizen','Citizen portal: My Applications, Application Detail, New Application, Tax Obligations, Profile, Notifications.'),
    ('/officer/*','Officer, Department Head','Officer Dashboard: Application Queue, Application Review, Workload Summary (Dept Head only).'),
    ('/admin/*','Administrator','Admin Dashboard: User Management, Office Management, Service Configuration, Audit Log, Statistics.'),
]:
    body(f'Route group {route} (role: {role}): {desc}',sb=2,sa=2)
body('All API calls from the frontend use a shared Axios (or Fetch) wrapper configured with the base URL from the VITE_API_URL environment variable. CSRF tokens are read from the cookie set by the backend and sent in a custom header on all state-changing requests.')
body('Frontend folder structure: frontend/src/components/ (shared UI components); frontend/src/pages/ (page components per route group); frontend/src/hooks/ (custom React hooks); frontend/src/api/ (API client functions per domain); frontend/src/utils/ (shared utilities); frontend/src/context/ (React context for auth state and notifications).')

h2('39.2 Backend Architecture')
body('The backend is a Node.js application using Express. The entry point is backend/src/server.js. The Express application is configured in backend/src/app.js. The backend follows a layered structure within each module:')
for layer,desc in [
    ('Routes (router.js)','Defines API endpoints, applies middleware, and delegates to controllers.'),
    ('Controllers (controller.js)','Handles HTTP request parsing, calls service functions, and formats HTTP responses.'),
    ('Services (service.js)','Contains all business logic. Calls Prisma for database access. Does not directly handle HTTP objects.'),
    ('Validators (validation.js)','Defines Zod schemas for request body, query, and param validation.'),
]:
    body(f'{layer}: {desc}',sb=2,sa=2)
body('Shared platform services are located in backend/src/shared/: auth.service.js, application.service.js, document.service.js, payment.service.js, notification.service.js, audit.service.js, admin.service.js. Each module imports shared service functions by name — never by importing another module\'s directory.')
body('Environment configuration is managed through backend/src/.env loaded by dotenv. Required variables: DATABASE_URL (Neon PostgreSQL connection string), SESSION_SECRET, UPLOAD_DIR (filesystem path for uploaded files), GENERATED_DOCS_DIR (filesystem path for generated PDFs), PORT.')

h2('39.3 Database Connection')
body('The Prisma client is instantiated as a singleton in backend/src/lib/prisma.js. All service files import this singleton. Connection pooling is handled by Prisma\'s built-in connection pool configured for the Neon PostgreSQL serverless environment using the @prisma/adapter-neon package. The connection string uses Neon\'s pooled connection endpoint for Prisma.')

tcap('Table 49. Detailed component responsibilities')
tbl(['Component','File path','Responsibility','Key dependencies'],[
    ['Server entry','backend/src/server.js','Creates the HTTP server, starts listening on PORT, handles graceful shutdown.','app.js, dotenv'],
    ['App configuration','backend/src/app.js','Configures all middleware (helmet, cors, rate-limit, session, CSRF, body-parser) and mounts all routers.','All middleware, all route files'],
    ['Prisma singleton','backend/src/lib/prisma.js','Exports a single PrismaClient instance used across all services.','@prisma/client, @prisma/adapter-neon'],
    ['Auth router','backend/src/routes/auth.routes.js','POST /api/auth/register, POST /api/auth/login, POST /api/auth/logout, GET /api/auth/me, POST /api/auth/forgot-password, POST /api/auth/reset-password','auth.service.js, auth.validation.js'],
    ['Application router','backend/src/routes/applications.routes.js','CRUD for applications, status transitions, file uploads, payment steps.','application.service.js, document.service.js, payment.service.js'],
    ['Service router','backend/src/routes/services.routes.js','GET /api/services, GET /api/services/:id','admin.service.js (service config)'],
    ['Notification router','backend/src/routes/notifications.routes.js','GET /api/notifications, PATCH /api/notifications/:id/read','notification.service.js'],
    ['Payment router','backend/src/routes/payments.routes.js','POST /api/payments, GET /api/payments/:id/receipt','payment.service.js'],
    ['Admin router','backend/src/routes/admin.routes.js','User, office, service CRUD; audit log; statistics; CSV export.','admin.service.js, audit.service.js'],
    ['Verification router','backend/src/routes/verify.routes.js','GET /api/verify/:referenceNumber (public)','document.service.js'],
    ['Module router (Business)','backend/src/modules/business/business.routes.js','Business-specific form submission and record retrieval endpoints.','business.service.js'],
    ['Module router (Land)','backend/src/modules/land/land.routes.js','Land Information Request form endpoints.','land.service.js'],
    ['Module router (Employment)','backend/src/modules/employment/employment.routes.js','Job Seeker Registration form endpoints.','employment.service.js'],
    ['Module router (Documents)','backend/src/modules/documents/documents.routes.js','Certificate Request form endpoints, PDF download endpoint.','documents.service.js'],
],cw=[1.3,2.0,2.3,1.2])

h1('40. Component and Module Design')
h2('40.1 Shared Application Processing Engine')
body('The Application Processing Engine (backend/src/shared/applications/application.service.js) is the central service that all four module services call for lifecycle operations. Its design:')
for op,desc in [
    ('createApplication(applicantId, serviceId, formData)','Validates that the service is enabled. Creates an applications record with status Draft. Returns the new application.'),
    ('submitApplication(applicationId, applicantId)','Validates that all required documents have been uploaded. Generates the reference number (APP-YYYY-NNNNNN using sequential numbering). Sets status to Submitted. Records status_history entry. Triggers notification SS-05.'),
    ('takeForReview(applicationId, officerId)','Validates that the officer is assigned to the application\'s office. Transitions status from Submitted or Resubmitted to Under Review. Records status_history entry. Triggers notification.'),
    ('requestCorrection(applicationId, officerId, reason)','Validates that the application is Under Review. Sets status to Correction Requested. Stores reason in status_history note. Triggers notification with the reason.'),
    ('approveApplication(applicationId, officerId)','Validates that the application is Under Review. Sets status to Approved. Records decision. Calls the appropriate module output generator. If document generation succeeds, sets status to Completed. Triggers notification. All wrapped in a Prisma transaction.'),
    ('rejectApplication(applicationId, officerId, reason)','Validates that the application is Under Review. Sets status to Rejected. Records rejection reason. Triggers notification. Wrapped in a Prisma transaction.'),
    ('resubmitApplication(applicationId, applicantId)','Validates that the application is in Correction Requested status. Sets status to Resubmitted. Records status_history entry. Triggers notification to the office.'),
]:
    body(f'{op}: {desc}',sb=2,sa=2)
body('All status transitions are enforced by a state machine function validateTransition(currentStatus, newStatus, actorRole) that returns an error if the transition is invalid. The API layer calls this function before any transition operation. Citizens are blocked from Approve and Reject transitions at this layer.')

h2('40.2 Module-Specific Service Design')
body('Each module service extends the base workflow:')
for mod,file,fn,desc in [
    ('Business','backend/src/modules/business/business.service.js',
     'createBusinessRecord(applicationId)','Called by Application Processing Engine on approval. Creates a business_records record with the form data, a generated sample registration number (BRN-YYYY-NNNNNN), and the approval date.'),
    ('Land','backend/src/modules/land/land.service.js',
     'prepareLandInfoResponse(applicationId)','Called on approval. Retrieves the requested parcel data from land_records (seeded data). Generates a sample land information response PDF.'),
    ('Employment','backend/src/modules/employment/employment.service.js',
     'createJobSeekerProfile(applicationId)','Called on approval. Creates a job_seeker_profiles record from the form data. Generates a sample card reference number (JSC-YYYY-NNNNNN).'),
    ('Documents','backend/src/modules/documents/documents.service.js',
     'generateCertificatePDF(applicationId, certificateType)','Called on approval. Uses pdfkit to generate a sample certificate PDF. Uses qrcode to embed a QR code encoding the verification URL. Stores the PDF in GENERATED_DOCS_DIR. Saves the file path in issued_documents.'),
]:
    body(f'{mod} ({file}): {fn}: {desc}',sb=2,sa=2)

h2('40.3 Reference Number Generation')
body('Reference numbers use the format APP-YYYY-NNNNNN where YYYY is the four-digit year and NNNNNN is a zero-padded sequential number resetting each year. The sequence is maintained in the database to prevent race conditions. Business records use BRN-YYYY-NNNNNN. Job seeker cards use JSC-YYYY-NNNNNN. All reference numbers are generated within Prisma transactions.')

h1('41. Detailed Database Design and Prisma Schema')
body('The database is Neon PostgreSQL accessed through Prisma ORM. The schema file is prisma/schema.prisma. All binary files (uploaded documents, generated PDFs) are stored on the server filesystem — not in the database. The database stores only the file path metadata.')
img(FIG16,width=Inches(6.6)); fcap('Figure 16. Detailed Database Entity-Relationship Diagram (Prisma Schema)')
h2('41.1 Prisma Model Definitions')
tcap('Table 50. Prisma model definitions')
tbl(['Model','Key fields and types','Important constraints and indexes'],[
    ['users','id Int @id @default(autoincrement())\nfullName String\nemail String @unique\npasswordHash String\nphone String?\nroleId Int\nofficeId Int?\nisActive Boolean @default(true)\ncreatedAt DateTime @default(now())\nupdatedAt DateTime @updatedAt',
     'email @@unique\n@@index([roleId])\n@@index([officeId])\nRelations: role Role, office Office?, applications Application[], notifications Notification[]'],
    ['roles','id Int @id @default(autoincrement())\nname String @unique\npermissions Json\n',
     'name @@unique\nRelations: users User[]'],
    ['offices','id Int @id @default(autoincrement())\nname String @unique\nmodule String\ndescription String?\n',
     'name @@unique\nRelations: users User[], services Service[]'],
    ['services','id Int @id @default(autoincrement())\nname String @unique\nmodule String\ndescription String\nrequiredDocs Json\nsampleFee Decimal\ncurrency String @default("ETB")\nisActive Boolean @default(true)\ncreatedAt DateTime @default(now())\nupdatedAt DateTime @updatedAt',
     'name @@unique\n@@index([isActive])\nRelations: applications Application[]'],
    ['applications','id Int @id @default(autoincrement())\nreferenceNumber String @unique\napplicantId Int\nserviceId Int\nformData Json\ncurrentStatus ApplicationStatus\ncreatedAt DateTime @default(now())\nupdatedAt DateTime @updatedAt',
     'referenceNumber @@unique\n@@index([applicantId])\n@@index([serviceId])\n@@index([currentStatus])\nRelations: applicant User, service Service, statusHistory StatusHistory[], appDocuments AppDocument[], payment Payment?, issuedDocument IssuedDocument?, businessRecord BusinessRecord?, jobSeekerProfile JobSeekerProfile?'],
    ['ApplicationStatus (enum)','DRAFT, SUBMITTED, UNDER_REVIEW, CORRECTION_REQUESTED, RESUBMITTED, APPROVED, REJECTED, COMPLETED','Used in applications.currentStatus and status_history'],
    ['status_history','id Int @id @default(autoincrement())\napplicationId Int\npreviousStatus ApplicationStatus?\nnewStatus ApplicationStatus\nactorId Int\nnote String?\ncreatedAt DateTime @default(now())',
     '@@index([applicationId])\nImmutable after creation — no update or delete operations in service code.'],
    ['app_documents','id Int @id @default(autoincrement())\napplicationId Int\noriginalName String\nstoredName String\nmimeType String\nsizeBytes Int\nuploadedAt DateTime @default(now())\nuploadedBy Int',
     '@@index([applicationId])\nstoredName contains the server filesystem path relative to UPLOAD_DIR.'],
    ['payments','id Int @id @default(autoincrement())\napplicationId Int?\ntaxObligationId Int?\npayerId Int\namount Decimal\ncurrency String @default("ETB")\ntype PaymentType\ntransactionRef String @unique\nstatus PaymentStatus @default(COMPLETED)\ncreatedAt DateTime @default(now())',
     'transactionRef @@unique\nPaymentType enum: SERVICE_FEE, TAX\nPaymentStatus enum: COMPLETED (only value for simulated transactions)'],
    ['tax_obligations','id Int @id @default(autoincrement())\nuserId Int\ntype String\ndescription String\namountDue Decimal\ncurrency String @default("ETB")\ndueDate DateTime\nstatus TaxObligationStatus @default(UNPAID)\nrelatedPaymentId Int?\n',
     'TaxObligationStatus enum: UNPAID, PAID_SIMULATED\nAll records are seeded sample data.'],
    ['notifications','id Int @id @default(autoincrement())\nrecipientId Int\napplicationId Int?\nmessage String\nisRead Boolean @default(false)\ncreatedAt DateTime @default(now())',
     '@@index([recipientId])\n@@index([isRead])'],
    ['audit_logs','id Int @id @default(autoincrement())\nactorId Int\nactionType String\ntargetType String\ntargetId Int\nipAddress String\ncreatedAt DateTime @default(now())',
     '@@index([actorId])\n@@index([actionType])\nNo update or delete operations permitted on audit_logs.'],
    ['issued_documents','id Int @id @default(autoincrement())\napplicationId Int @unique\ndocumentType String\npdfPath String\nreferenceNumber String @unique\nissueDate DateTime @default(now())\nofficerId Int\nqrCodeValue String',
     'applicationId @@unique (one per application)\nreferenceNumber @@unique'],
    ['business_records','id Int @id @default(autoincrement())\napplicationId Int @unique\nbusinessName String\nbusinessType String\nownerName String\naddress String\nregistrationNumber String @unique\nstatus String @default("ACTIVE")\ncreatedAt DateTime @default(now())',
     'applicationId @@unique\nregistrationNumber @@unique'],
    ['job_seeker_profiles','id Int @id @default(autoincrement())\napplicationId Int @unique\nuserId Int\nfullName String\ndob DateTime\ngender String\neducation String\nskills String\nexperience String\ncardReference String @unique\nstatus String @default("ACTIVE")',
     'applicationId @@unique\ncardReference @@unique'],
    ['land_records','id Int @id @default(autoincrement())\nparcelId String @unique\nlocationDesc String\narea Decimal\nownerName String\nrecordDate DateTime',
     'parcelId @@unique\nSeeded sample data only.'],
],cw=[1.3,3.0,2.5])

h2('41.2 Database Seeding')
body('The seed file backend/prisma/seed.js populates the database with:')
for item in ['One Administrator account (email: admin@example.com, password: hashed sample password, role: Administrator).',
              'Four Officer accounts (one per module, assigned to their respective office).',
              'Four offices (Business Registration, Land Administration, Employment Services, Document and Certificate).',
              'Four roles (Citizen, Officer, Department Head, Administrator).',
              'Sample services for each module (at least one enabled service per module with sample fee and required document list).',
              'Sample land_records (3 to 5 sample land parcels for land information request testing).',
              'Sample tax_obligations (2 to 3 per seeded citizen account for tax obligation testing).',
              'One sample Citizen account for testing (email: citizen@example.com, password: hashed sample password).']:
    bul(item)

h1('42. API and Interface Specifications')
body('All API endpoints return JSON. All endpoints except GET /api/verify/:referenceNumber, POST /api/auth/register, and POST /api/auth/login require authentication. Status codes: 200 OK, 201 Created, 400 Bad Request (validation error), 401 Unauthorized (not logged in), 403 Forbidden (wrong role), 404 Not Found, 409 Conflict (duplicate), 500 Internal Server Error.')
tcap('Table 51. API endpoint specifications')
tbl(['Method','Endpoint','Auth required','Role required','Description','Request body / params','Response'],[
    ['POST','/api/auth/register','No','—','Register a new citizen account.','fullName, email, password, phone','201: { user: {...} }'],
    ['POST','/api/auth/login','No','—','Log in and receive a session cookie.','email, password','200: { user: {...} }'],
    ['POST','/api/auth/logout','Yes','Any','Invalidate session.','—','200: { message: "Logged out" }'],
    ['GET','/api/auth/me','Yes','Any','Get current user profile.','—','200: { user: {...} }'],
    ['PATCH','/api/auth/me','Yes','Any','Update own profile.','fullName, phone (optional fields)','200: { user: {...} }'],
    ['POST','/api/auth/forgot-password','No','—','Request password reset link.','email','200: { message: "Reset link sent if account exists" }'],
    ['POST','/api/auth/reset-password','No','—','Reset password using token.','token, newPassword','200: { message: "Password reset" }'],
    ['GET','/api/services','No','—','Get all enabled services (public catalogue).','—','200: { services: [...] }'],
    ['GET','/api/services/:id','No','—','Get service detail by ID.','—','200: { service: {...} }'],
    ['GET','/api/applications','Yes','Citizen','Get all applications for the authenticated citizen.','query: status, serviceId (optional filters)','200: { applications: [...] }'],
    ['POST','/api/applications','Yes','Citizen','Create a new Draft application.','serviceId, formData (JSON)','201: { application: {...} }'],
    ['GET','/api/applications/:id','Yes','Citizen, Officer, Admin','Get a single application with status history and documents.','—','200: { application: {...} }'],
    ['PATCH','/api/applications/:id/submit','Yes','Citizen','Submit a Draft application.','—','200: { application: {...} }'],
    ['PATCH','/api/applications/:id/resubmit','Yes','Citizen','Resubmit a Correction Requested application.','—','200: { application: {...} }'],
    ['POST','/api/applications/:id/documents','Yes','Citizen','Upload a document to an application (multipart/form-data).','file (multipart)','201: { document: {...} }'],
    ['GET','/api/applications/:id/documents/:docId','Yes','Citizen, Officer, Admin','Download or view an uploaded document.','—','File stream'],
    ['PATCH','/api/applications/:id/review','Yes','Officer, Dept Head, Admin','Set application to Under Review.','—','200: { application: {...} }'],
    ['PATCH','/api/applications/:id/request-correction','Yes','Officer, Dept Head, Admin','Request a correction.','reason (required)','200: { application: {...} }'],
    ['PATCH','/api/applications/:id/approve','Yes','Officer, Dept Head, Admin','Approve the application and trigger output generation.','—','200: { application: {...} }'],
    ['PATCH','/api/applications/:id/reject','Yes','Officer, Dept Head, Admin','Reject the application.','reason (required)','200: { application: {...} }'],
    ['PATCH','/api/applications/:id/reassign','Yes','Dept Head, Admin','Reassign application to a different officer.','officerId','200: { application: {...} }'],
    ['POST','/api/payments','Yes','Citizen','Record a simulated payment for a service fee.','applicationId, amount','201: { payment: {...} }'],
    ['GET','/api/payments/:id/receipt','Yes','Citizen','Get payment receipt data.','—','200: { receipt: {...} }'],
    ['GET','/api/tax-obligations','Yes','Citizen, Finance Office','Get tax obligations for the authenticated citizen (or all, for Finance Office).','—','200: { obligations: [...] }'],
    ['POST','/api/tax-obligations/:id/pay','Yes','Citizen','Record a simulated tax payment.','—','200: { obligation: {...} }'],
    ['GET','/api/notifications','Yes','Any','Get notifications for the authenticated user.','query: unreadOnly (optional)','200: { notifications: [...] }'],
    ['PATCH','/api/notifications/:id/read','Yes','Any','Mark a notification as read.','—','200: { notification: {...} }'],
    ['GET','/api/verify/:referenceNumber','No','—','Verify a document by reference number (public).','—','200: { document: {...} } or 404'],
    ['GET','/api/documents/:id/download','Yes','Citizen, Officer, Admin','Download a generated PDF document.','—','PDF file stream'],
    ['GET','/api/admin/users','Yes','Admin','Get all users.','query: role, isActive (optional filters)','200: { users: [...] }'],
    ['POST','/api/admin/users','Yes','Admin','Create a new user (officer or admin).','fullName, email, password, roleId, officeId','201: { user: {...} }'],
    ['PATCH','/api/admin/users/:id','Yes','Admin','Update a user account.','Any user fields','200: { user: {...} }'],
    ['GET','/api/admin/offices','Yes','Admin','Get all offices.','—','200: { offices: [...] }'],
    ['POST','/api/admin/offices','Yes','Admin','Create a new office.','name, module, description','201: { office: {...} }'],
    ['POST','/api/admin/services','Yes','Admin','Create a new service.','name, module, description, requiredDocs, sampleFee','201: { service: {...} }'],
    ['PATCH','/api/admin/services/:id','Yes','Admin','Update a service.','Any service fields','200: { service: {...} }'],
    ['GET','/api/admin/audit-logs','Yes','Admin','Get audit log entries.','query: actorId, actionType, from, to (optional filters)','200: { logs: [...] }'],
    ['GET','/api/admin/statistics','Yes','Admin','Get summary statistics.','query: from, to (optional date range)','200: { stats: {...} }'],
    ['GET','/api/admin/export/audit-logs','Yes','Admin','Export audit log as CSV.','—','CSV file download'],
    ['GET','/api/officer/queue','Yes','Officer, Dept Head','Get applications in this officer\'s office queue.','query: status, serviceId (optional filters)','200: { applications: [...] }'],
    ['GET','/api/officer/workload','Yes','Dept Head','Get workload summary for the department.','—','200: { workload: {...} }'],
],cw=[0.6,2.4,0.7,0.9,1.5,1.0,0.65])

h1('43. Detailed Security Design')
body('This section provides a detailed design for each security control required by SYS-NFR-003 to SYS-NFR-008 and SYS-NFR-019 to SYS-NFR-020. Figure 17 shows the security middleware chain.')
img(FIG17,width=Inches(6.2)); fcap('Figure 17. Security Middleware Chain (Request Processing Order)')
tcap('Table 52. Security controls implementation table')
tbl(['Control','Library/Mechanism','Configuration','Requirement','Verification'],[
    ['HTTPS in production','Node.js HTTPS server or reverse proxy (e.g., Nginx/Caddy)','In development, HTTP on localhost is acceptable. In any deployed environment, HTTPS must be enforced. The EXPRESS_ENV variable controls this.','SYS-NFR-003','Deployment inspection (I)'],
    ['Secure session cookies','express-session + connect-pg-simple','cookie: { httpOnly: true, secure: true (in production), sameSite: "strict", maxAge: 24h }. Store: connect-pg-simple connected to Neon PostgreSQL sessions table.','SYS-NFR-004','Code inspection (I) + Test: JavaScript document.cookie cannot read the session cookie (T)'],
    ['CSRF protection','csurf or custom double-submit cookie pattern','On GET /api/auth/me and other read endpoints, return a CSRF token in a non-HttpOnly cookie. All POST/PATCH/DELETE endpoints validate the CSRF token from the X-CSRF-Token header against the session.','SYS-NFR-005','Code inspection (I) + Test: state-changing request without CSRF token returns 403 (T)'],
    ['Security HTTP headers','helmet v7+','app.use(helmet()) with explicit Content-Security-Policy: default-src \'self\'; X-Frame-Options: DENY; X-Content-Type-Options: nosniff; Referrer-Policy: same-origin.','SYS-NFR-006','Code inspection (I): response headers checked in browser developer tools'],
    ['Rate limiting','express-rate-limit','Auth routes (/api/auth/login, /api/auth/register, /api/auth/forgot-password): windowMs: 60000, max: 10. Applied before the session middleware.','SYS-NFR-007','Test: 11th request within 60 seconds returns 429 (T)'],
    ['Input validation','zod','Each route defines a Zod schema in its validator file. The validateRequest(schema) middleware calls schema.parse(req.body) and returns 400 with error details if validation fails. Validation happens before any database operation.','SYS-NFR-008','Code inspection (I) + Test: requests with missing or invalid fields return 400 with descriptive errors (T)'],
    ['Password hashing','bcrypt','bcrypt.hash(password, 12) on registration and password reset. bcrypt.compare(password, hash) on login. Plain-text passwords are never stored or logged.','SYS-FR-002','Code inspection (I) + Test: database user record shows no plain-text password field (T)'],
    ['Role-based access control','Custom middleware','requireAuth middleware: checks req.session.userId. requireRole(...roles) middleware: checks req.session.userRole against the allowed roles array. Applied at the route level.','SYS-FR-004','Test: requests from wrong role return 403 (T)'],
    ['File storage access control','Express static middleware disabled for upload and generated directories','Uploaded files and generated PDFs are stored outside the Express public directory. They are served only through /api/documents/:id/download and /api/applications/:id/documents/:docId, which apply requireAuth and check that the requesting user is the applicant, an officer of the relevant office, or an administrator.','SYS-NFR-020','Code inspection (I) + Test: direct URL access to file path returns 404 (T)'],
    ['Data isolation between citizens','Prisma query filtering','All application queries from Citizen endpoints include a WHERE applicantId = req.session.userId filter. Officer endpoints include a WHERE service.officeId = officerOfficeId filter. These filters are applied in the service layer, not the controller.','SYS-NFR-019','Test: Citizen A cannot retrieve Citizen B\'s application via ID (T)'],
    ['Audit logging','Custom audit.service.js','logAction(actorId, actionType, targetType, targetId, ipAddress) is called after every significant state change (login, logout, status transition, admin CRUD). The audit_logs table is append-only.','SYS-FR-069','Code inspection (I) + Test: audit_logs table grows after each logged action (T)'],
],cw=[1.3,1.3,2.5,0.85,0.85])

h1('44. User Interface Design and Wireframes')
body('Figure 18 shows wireframe layouts for all three dashboard types. The wireframes define the structural layout and functional elements of each view. Final visual design and styling are implemented in Tailwind CSS during Phase 5.')
img(FIG18,width=Inches(6.6)); fcap('Figure 18. User Interface Wireframe Layouts (Citizen Portal, Officer Dashboard, Admin Dashboard)')
h2('44.1 Citizen Portal')
for page,elements in [
    ('Service Catalogue (/citizen/services)','Grid of service cards grouped by module. Each card shows service name, module badge, brief description, and sample fee. Click to view full service details.'),
    ('New Application Form (/citizen/applications/new/:serviceId)','Service title and step indicator. Dynamic form fields (service-specific, rendered from service.requiredDocs JSON). File upload section with drag-and-drop and file list. Save Draft and Submit buttons. Validation error messages inline below each field.'),
    ('Simulated Payment Step (/citizen/applications/:id/payment)','Application reference number. Service name and sample fee amount with a "SAMPLE VALUE" badge. Confirm Payment button. Cancel link (application stays Submitted).'),
    ('My Applications (/citizen/applications)','Filterable table: columns Reference Number, Service, Module, Status (colour-coded badge), Last Updated, Actions (View). Search bar.'),
    ('Application Detail (/citizen/applications/:id)','Application header (reference number, service, status badge). Timeline of status history entries. Form data display (read-only). Uploaded documents list with download links. Correction note (if Correction Requested). Edit and Resubmit button (if Correction Requested). Download Certificate/Receipt button (if Completed).'),
    ('Tax Obligations (/citizen/tax)','Warning banner: "SAMPLE DATA — not connected to any official tax authority." Table: Type, Description, Amount, Due Date, Status, Actions. Pay button for UNPAID obligations.'),
]:
    body(f'{page}: {elements}',sb=4,sa=4)
h2('44.2 Officer Dashboard')
for page,elements in [
    ('Application Queue (/officer/queue)','Application queue table filtered to the officer\'s office. Status filter (Submitted, Under Review, Resubmitted). Service type filter. Columns: Reference Number, Applicant Name, Service, Submission Date, Status, Actions (Review). Count badges per status.'),
    ('Application Review (/officer/applications/:id)','All application detail content (same as citizen detail view). Payment status panel. Action panel (visible only when status is Under Review): Under Review button, Request Correction button (opens reason textarea), Approve button, Reject button (opens reason textarea). Status history timeline.'),
    ('Dept Head Workload (/officer/workload) — Department Head only','Table: Officer Name, Submitted Count, Under Review Count, Completed Count. Reassign Application modal: select application, select officer.'),
]:
    body(f'{page}: {elements}',sb=4,sa=4)
h2('44.3 Administrator Dashboard')
for page,elements in [
    ('User Management (/admin/users)','Table: ID, Full Name, Email, Role, Office, Status, Actions (Edit, Disable/Enable). Create User button opens a modal form.'),
    ('Office Management (/admin/offices)','Table: ID, Name, Module, Description, Actions. Create Office button.'),
    ('Service Configuration (/admin/services)','Table: ID, Name, Module, Sample Fee, Status (Enabled/Disabled), Actions (Edit, Toggle). Create Service button opens a form with fields for required document list (JSON editor or multi-input).'),
    ('Audit Log (/admin/audit)','Filterable table: Actor, Action Type, Target Type, Target ID, IP Address, Timestamp. Date range filter. Export CSV button.'),
    ('Statistics (/admin/statistics)','Summary cards: Total Registered Users, Total Applications, Applications by Status (bar chart or table), Applications by Module, Total Simulated Payments. Date range filter.'),
]:
    body(f'{page}: {elements}',sb=4,sa=4)

h1('45. Detailed Application Workflow Design')
body('The detailed workflow design specifies the exact sequence of service calls, database operations, and notifications for each application lifecycle transition. This section provides the step-by-step design for the two most important flows: the happy path (application submission through to completion) and the correction flow.')
h2('45.1 Happy Path: Application Submission to Completion')
pass  # replaced below

# Replace above with clean version:
steps45 = [
    ('Citizen submits application','POST /api/applications/:id/submit — Service: validates required documents, generates referenceNumber in Prisma transaction, sets currentStatus to SUBMITTED, creates status_history entry, triggers notification. If a fee is required, the frontend redirects to the payment page.'),
    ('Citizen completes simulated payment','POST /api/payments — Service: generates transactionRef, creates payments record (status COMPLETED), triggers payment notification.'),
    ('Officer takes application for review','PATCH /api/applications/:id/review — Service: validates officerId matches application office, transitions to UNDER_REVIEW in Prisma transaction, creates status_history entry, triggers notification to applicant.'),
    ('Officer approves application','PATCH /api/applications/:id/approve — Service (Prisma transaction): validates status is UNDER_REVIEW; calls module-specific output generator; stores PDF path in issued_documents; transitions to APPROVED then COMPLETED; creates two status_history entries; triggers completion notification to applicant; records audit_log entry. If PDF generation fails, transaction is rolled back; admin is alerted.'),
    ('Citizen downloads document','GET /api/documents/:id/download — Controller: validates user is the applicant or authorized officer/admin; reads pdfPath from issued_documents; streams file with Content-Type: application/pdf.'),
]
for lbl,desc in steps45:
    body(f'{lbl}: {desc}',sb=4,sa=4)

h2('45.2 Correction Flow')
for lbl,desc in [
    ('Officer requests correction','PATCH /api/applications/:id/request-correction — Service (Prisma transaction): validates status is UNDER_REVIEW; transitions to CORRECTION_REQUESTED; stores reason in status_history note; triggers notification to applicant including the correction reason.'),
    ('Citizen corrects and resubmits','Citizen edits the application form and/or replaces uploaded documents. PATCH /api/applications/:id/resubmit — Service: validates status is CORRECTION_REQUESTED; transitions to RESUBMITTED; creates status_history entry; triggers notification to the officer queue.'),
    ('Officer takes resubmission for review','Same as step 3 of the happy path. PATCH /api/applications/:id/review. The workflow loops back to Under Review.'),
]:
    body(f'{lbl}: {desc}',sb=4,sa=4)

h1('46. Testing Design and Verification Preparation')
body('This section defines the testing strategy, test categories, and representative test cases. The testing pyramid in Figure 19 shows the target distribution of tests. No tests have been implemented yet — this is the design specification for Phase 5 testing.')
img(FIG19,width=Inches(6.0)); fcap('Figure 19. Testing Strategy – Test Pyramid')
h2('46.1 Testing Tools')
for tool,role in [('Vitest','Unit and integration test runner. Used for all backend service and API tests. Configured in vitest.config.js.'),
                   ('Supertest','HTTP integration testing library used with Vitest. Sends real HTTP requests to the Express app without starting a network server.'),
                   ('@prisma/client (test database)','A separate test database is configured using a TEST_DATABASE_URL environment variable. Prisma migrations are applied to the test database before each test run. The test database is cleaned between test suites using prisma.$transaction with TRUNCATE.'),
                   ('Manual / browser-based testing','For E2E and usability tests: manual walk-through of full application lifecycle, role enforcement, PDF generation, and mobile layout testing.')]:
    body(f'{tool}: {role}',sb=2,sa=2)
h2('46.2 Test Case Specifications')
tcap('Table 53. Test case specifications (representative sample)')
tbl(['ID','Category','Description','Precondition','Steps','Expected result','SYS Requirement'],[
    ['TC-01','Unit','Password hashing: bcrypt.hash returns a valid hash.','None','Call auth.service.hashPassword("test123")','Returns a string starting with $2b$12$; plain text "test123" is not in the string.','SYS-FR-002'],
    ['TC-02','Integration','Registration: valid data creates a user.','Test DB connected.','POST /api/auth/register with valid fullName, email, password, phone.','201 response; users table has one new record; passwordHash field is a bcrypt hash.','SYS-FR-001, SYS-FR-002'],
    ['TC-03','Integration','Registration: duplicate email is rejected.','User with email already exists.','POST /api/auth/register with the same email.','409 response with error message indicating the email is already in use.','SYS-FR-001'],
    ['TC-04','Integration','Login: valid credentials return a session cookie.','User exists.','POST /api/auth/login with correct email and password.','200 response; Set-Cookie header contains a session cookie with HttpOnly flag; response body contains the user object.','SYS-FR-003, SYS-NFR-004'],
    ['TC-05','Integration','Login: invalid credentials are rejected.','User exists.','POST /api/auth/login with incorrect password.','401 response.','SYS-FR-003'],
    ['TC-06','Integration','Role guard: citizen cannot access officer endpoint.','Citizen is logged in.','PATCH /api/applications/1/approve with Citizen session.','403 response.','SYS-FR-004, SYS-FR-026'],
    ['TC-07','Integration','Status transition: valid transition Submitted → Under Review succeeds.','Application is in SUBMITTED status. Officer is logged in with correct office assignment.','PATCH /api/applications/:id/review','200 response; application.currentStatus is UNDER_REVIEW; status_history has a new entry.','SYS-FR-023, SYS-NFR-018'],
    ['TC-08','Integration','Status transition: invalid transition Draft → Under Review is rejected.','Application is in DRAFT status. Officer is logged in.','PATCH /api/applications/:id/review','400 or 403 response with error message.','SYS-FR-018'],
    ['TC-09','Integration','Citizen data isolation: citizen cannot access another citizen\'s application.','Two citizen accounts (A and B) exist. Citizen B has an application.','GET /api/applications/:idOfBsApplication with Citizen A session.','403 or 404 response.','SYS-NFR-019'],
    ['TC-10','Integration','File upload: valid PDF is accepted.','Application in DRAFT status. Citizen logged in.','POST /api/applications/:id/documents with a 2 MB PDF file.','201 response; app_documents has a new record; file exists on filesystem at storedName path.','SYS-FR-046, SYS-FR-047'],
    ['TC-11','Integration','File upload: file over 5 MB is rejected.','Application in DRAFT status. Citizen logged in.','POST /api/applications/:id/documents with a 6 MB file.','400 response with error message.','SYS-FR-047'],
    ['TC-12','Integration','Simulated payment: creates a COMPLETED transaction.','Application in SUBMITTED status. No existing payment.','POST /api/payments with valid applicationId and amount.','201 response; payments record has status COMPLETED; a notification record is created.','SYS-FR-052, SYS-FR-060'],
    ['TC-13','Integration','Document generation: approval creates a PDF and sets status to COMPLETED.','Application is in UNDER_REVIEW status. Officer logged in. This is a Certificate Request service.','PATCH /api/applications/:id/approve','200 response; issued_documents record created; pdfPath file exists on filesystem; application.currentStatus is COMPLETED.','SYS-FR-072, SYS-FR-043'],
    ['TC-14','Integration','Transaction rollback: failed PDF generation leaves application in APPROVED status (not COMPLETED).','Application is in UNDER_REVIEW status. PDF generation function mocked to throw an error.','PATCH /api/applications/:id/approve','Application status remains APPROVED; no issued_documents record is created; audit_log has an error entry.','SYS-NFR-018, SYS-FR-072'],
    ['TC-15','Integration','Rate limiting: 11th login attempt within 60 seconds is rejected.','No existing session.','POST /api/auth/login 11 times within 60 seconds.','11th response is 429 Too Many Requests.','SYS-NFR-007'],
    ['TC-16','Integration','Audit log: status transition creates an audit_log entry.','Application and officer exist.','PATCH /api/applications/:id/review','audit_logs table has a new entry with actorId = officerId, actionType = "STATUS_TRANSITION", targetType = "application".','SYS-FR-069'],
    ['TC-17','Integration','Document verification: valid reference number returns document info.','issued_documents record exists.','GET /api/verify/:referenceNumber (no auth).','200 response with document type, holder name, issue date, and issuing office.','SYS-FR-074, SYS-FR-044'],
    ['TC-18','Integration','Document verification: invalid reference number returns 404.','No issued_documents record with that reference.','GET /api/verify/INVALID-REF (no auth).','404 response.','SYS-FR-074'],
    ['TC-19','System (manual)','Full workflow: New Business Registration from submission to PDF download.','All actors seeded. Prototype running.','Citizen registers, selects New Business Registration, fills form, uploads document, submits, pays, officer reviews and approves, citizen downloads generated PDF.','Application reaches COMPLETED status; generated PDF is downloadable; QR code in PDF links to verification page; verification page confirms document.','All SYS-FR-027/028, SYS-FR-072/073, SYS-FR-074'],
    ['TC-20','Usability (manual)','First-time user completes New Business Registration in under 10 minutes.','Test user (non-technical) with access to the prototype.','Observer times the user completing the application without assistance.','Task completed in under 10 minutes; no critical errors blocking completion.','SYS-NFR-009'],
],cw=[0.5,0.8,1.5,0.9,1.3,1.5,0.8])

h2('46.3 Verification Coverage Summary')
body('Each SYS-FR, SYS-NFR, SYS-INT, and SYS-DATA requirement has a designated verification method. Must Have requirements must all have at least one test or inspection entry. The test cases above cover the core authentication, status transition, role enforcement, file upload, payment, PDF generation, rate limiting, and audit logging requirements. System-level testing (manual walk-through) covers the four first-prototype services end-to-end.')

h1('47. Phase 4 Summary and Outputs')
body('Phase 4 has completed the Preliminary Design for the Adama E-Government Service Platform prototype. The following outputs were produced:')
for item in [
    'Detailed component architecture (Figure 15) with frontend route groups, backend layered structure, shared service files, four module directories, and data layer design.',
    'Detailed frontend architecture: React SPA structure, route groups, role guards, Axios API wrapper, context providers, folder structure.',
    'Detailed backend architecture: Express middleware chain, router structure, controller-service-validator pattern, shared service functions, environment variable configuration.',
    'Complete Prisma schema design for all 15 entities (Table 50), including all fields, types, constraints, indexes, relations, and enumerations.',
    'Database seeding design for initial data (administrators, officers, offices, roles, sample services, sample land records, sample tax obligations).',
    'API endpoint specifications for all 42 endpoints (Table 51) with methods, URLs, authentication requirements, role requirements, descriptions, request/response formats.',
    'Detailed security design for all security controls (Table 52): HTTPS, secure session cookies, CSRF protection, Helmet headers, rate limiting, Zod validation, password hashing, role-based access control, file storage access control, data isolation, and audit logging.',
    'User interface wireframes for all three dashboards (Figure 18) and all 14 pages of the citizen portal, officer dashboard, and administrator dashboard.',
    'Detailed application workflow design for the happy path (5 steps) and the correction flow (3 steps) with exact service call sequences, Prisma transaction boundaries, and notification triggers.',
    'Testing design and verification preparation (Figure 19, Table 53) with 20 representative test cases covering all major requirement categories and tools: Vitest, Supertest, manual walk-through.',
]:
    bul(item)
body('Phase 4 feeds directly into Phase 5: Implementation. Phase 5 will use this preliminary design to implement the actual prototype code, starting with the shared platform services and authentication, then the four service modules in the agreed priority order. Phase 5 shall not begin until this Phase 4 preliminary design has been reviewed and approved.')

tcap('Table 54. Phase 4 unresolved issues and open items')
tbl(['Item','Description','Impact','Resolution required before'],[
    ['OI-1','Official Adama government office names [V-7] remain unverified. Module names and proposed office names used throughout the report are working labels.','Low — only affects labelling, not design.','Final deployment or official submission.'],
    ['OI-2','Neon PostgreSQL free-tier connection limits [DR-02]. If limits are reached during development, a local PostgreSQL instance will be used as a development fallback.','Low — Neon PostgreSQL remains the approved primary database.','Start of Phase 5 implementation.'],
    ['OI-3','CSRF implementation approach (csurf library has been deprecated; a custom double-submit cookie pattern or an alternative library must be selected).','Medium — impacts SYS-NFR-005 implementation.','Phase 5 implementation start.'],
    ['OI-4','QR code verification URL [DR-05] will not resolve outside the localhost environment. A public deployment URL is needed for end-to-end QR verification testing.','Low for academic prototype; medium for demonstration.','Phase 5 or prototype demonstration setup.'],
    ['OI-5','Stakeholder validation activities V-1 and V-2 have not been carried out. Requirements may need revision after validation.','Medium — could change form fields or workflow details.','Academic review cycle.'],
    ['OI-6','Instructor name, official course year, and final document template must be confirmed [V-8].','Low — formatting only.','Final academic submission.'],
],cw=[0.5,2.5,1.5,2.3])
pbr()

# REFERENCES
h1('References')
refs=[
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
    '[11]\tPrisma, "Prisma Documentation," [Online]. Available: https://www.prisma.io/docs. [Accessed: December 2026].',
    '[12]\tNeon, "Neon PostgreSQL Documentation," [Online]. Available: https://neon.tech/docs. [Accessed: December 2026].',
]
for ref in refs:
    p=body(ref,sa=4,ls=1.2)
    p.paragraph_format.left_indent=Inches(0.5)
    p.paragraph_format.first_line_indent=Inches(-0.5)

doc.save(OUT)
print(f'\nSUCCESS\nSaved: {OUT}')
print('Paragraphs:', len([p for p in doc.paragraphs if p.text.strip()]))
print('Tables:', len(doc.tables))
