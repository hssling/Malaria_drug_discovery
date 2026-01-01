"""Generate Cover Letter for Malaria HDT Manuscript"""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent

def create_cover_letter():
    doc = Document()
    
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)
    
    # Date
    doc.add_paragraph(datetime.now().strftime('%B %d, %Y'))
    doc.add_paragraph()
    
    # Address
    doc.add_paragraph('The Editor')
    doc.add_paragraph('Indian Journal of Medical Microbiology')
    doc.add_paragraph()
    
    # Subject
    subject = doc.add_paragraph()
    subject.add_run('Subject: ').bold = True
    subject.add_run('Manuscript Submission – Host-Directed Therapy for Severe and Cerebral Malaria')
    doc.add_paragraph()
    
    # Salutation
    doc.add_paragraph('Dear Editor,')
    doc.add_paragraph()
    
    # Body
    body_paragraphs = [
        'We are pleased to submit our manuscript entitled "Host-Directed Therapy for Severe and Cerebral Malaria: An Integrated Multi-omics Pipeline Identifying Endothelial Stabilization and Cytokine Modulation as Priority Therapeutic Strategies" for consideration as an Original Research article in the Indian Journal of Medical Microbiology.',
        
        'Despite effective artemisinin-based treatment, severe malaria continues to claim 619,000 lives annually, with mortality rates of 15-25% in cerebral malaria even with optimal care. Deaths occur after parasite clearance, indicating that host immunopathological responses drive mortality. No adjunctive therapy has demonstrated survival benefit in decades of clinical trials.',
        
        'Our computational pipeline systematically identifies host-directed therapy targets by integrating transcriptomic signatures from 245 patient samples with druggability assessments. We prioritize endothelial stabilization (angiopoietin pathway) and neuroprotection (erythropoietin signaling) as priority strategies. Notably, erythropoietin has demonstrated Phase 2 efficacy in reducing neurological sequelae in cerebral malaria children, representing a concrete therapeutic opportunity.',
        
        'This work is original and has not been published elsewhere. All authors have approved the manuscript and agree with its submission. No conflicts of interest exist. The study used only publicly available de-identified data and did not require ethics approval.',
        
        'We believe this systematic approach to identifying host-directed adjunctive therapies addresses an urgent unmet need and would be of significant interest to IJMM readers working on malaria and infectious disease pharmacology.',
        
        'Thank you for considering our submission. We look forward to your response.'
    ]
    
    for para in body_paragraphs:
        doc.add_paragraph(para)
    
    doc.add_paragraph()
    doc.add_paragraph('Sincerely,')
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Signature
    sig = doc.add_paragraph()
    sig.add_run('Dr. Siddalingaiah H S').bold = True
    doc.add_paragraph('Professor, Department of Community Medicine')
    doc.add_paragraph('Shridevi Institute of Medical Sciences and Research Hospital')
    doc.add_paragraph('Tumkur – 572106, Karnataka, India')
    doc.add_paragraph('Email: hssling@yahoo.com')
    doc.add_paragraph('Phone: +91-8941087719')
    doc.add_paragraph('ORCID: 0000-0002-4771-8285')
    
    # Save
    output_path = BASE_DIR / 'manuscripts' / 'CoverLetter_Malaria_IJMM.docx'
    doc.save(str(output_path))
    print(f'Created: {output_path}')

if __name__ == '__main__':
    create_cover_letter()
