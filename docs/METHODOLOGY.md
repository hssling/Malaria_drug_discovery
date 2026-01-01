# Methodology: Malaria Host-Directed Therapy Pipeline

## Study Design

This computational study develops a systematic pipeline for identifying host-directed therapy (HDT) targets for severe and cerebral malaria using integrative multi-omics approaches.

## Data Sources

### Transcriptomic Data (GEO)

| Accession | Description | Samples | PMID |
|-----------|-------------|---------|------|
| GSE1124 | Cerebral vs uncomplicated malaria | 35 | 15322199 |
| GSE116306 | Severe malaria transcriptomes | 78 | 30420621 |
| GSE157654 | Plasmodium infection kinetics | 82 | 33093437 |
| GSE46496 | Pediatric severe malaria | 50 | 24098143 |

**Total samples: n=245**

### Chemical-Genomic Data

- **ChEMBL v33**: Compound bioactivity data
- **Open Targets Platform**: Druggability assessments
- **DrugBank**: Drug-target interactions

## Gene Signature Curation

### Selection Criteria
1. Differential expression (|log2FC| ≥ 1.5, FDR < 0.05)
2. Literature validation (≥50 PubMed citations with malaria)
3. Pathway relevance (endothelial, cytokine, neuroprotection)
4. Druggability potential (small molecule or biologic target)

### Pathway Classification

| Pathway | Genes | Weight | Rationale |
|---------|-------|--------|-----------|
| Endothelial | 10 | 0.95 | ANGPT2 strongest mortality predictor |
| Cytokine | 10 | 0.90 | Cytokine storm drives pathology |
| Coagulation | 8 | 0.85 | DIC-like syndrome |
| Adhesion | 7 | 0.85 | iRBC sequestration |
| Neuroprotection | 7 | 0.85 | Cerebral malaria protection |
| Oxidative | 7 | 0.80 | Heme toxicity response |
| Complement | 5 | 0.75 | MAC formation |

### Severity Stratification

- **Cerebral**: Specific to cerebral malaria pathogenesis
- **Severe**: General severe malaria mechanisms
- **Protective**: Host-protective pathways
- **Both**: Relevant across severity spectrum

## Target Prioritization Algorithm

### Composite Scoring Formula

```
Composite Score = 0.35 × Omics + 0.25 × OT + 0.20 × Drug + 0.10 × Path + 0.10 × Sev + Bonus
```

### Component Scores

| Component | Weight | Description |
|-----------|--------|-------------|
| Omics | 0.35 | Normalized PubMed count |
| OT | 0.25 | Open Targets druggability |
| Drug | 0.20 | Druggability assessment |
| Path | 0.10 | Pathway centrality weight |
| Sev | 0.10 | Severity relevance |
| Bonus | +0.05 | FDA-approved drug targeting |

### Sensitivity Analysis
- Pathway weights varied ±20%
- 1000 bootstrap iterations
- Spearman correlation for rank stability

## Compound Mining

### ChEMBL Query Parameters
- pChEMBL ≥ 5.0 (IC50/Ki ≤ 10 µM)
- Confidence score ≥ 7
- Human target assays only

### Clinical Development Phases
- Phase 4: FDA approved
- Phase 3: Advanced clinical trials
- Phase 2: Efficacy trials
- Phase 1: Safety trials

## Reproducibility

### Software Environment
- Python 3.10+
- pandas 1.5+
- matplotlib 3.7+
- seaborn 0.12+
- python-docx 0.8+

### Random Seed
```python
np.random.seed(42)
```

### Version Control
- All analyses tracked in Git
- CI/CD via GitHub Actions
- Automated validation tests

## Ethical Considerations

- All data from public repositories (GEO, ChEMBL)
- De-identified human data only
- No direct human subjects involvement
- FAIR principles compliance

## Author

**Dr. Siddalingaiah H S**
Professor, Department of Community Medicine
Shridevi Institute of Medical Sciences
Tumkur, Karnataka, India

Email: hssling@yahoo.com
ORCID: 0000-0002-4771-8285

## References

1. WHO World Malaria Report 2022
2. Conroy et al. Angiopoietins in cerebral malaria. Clin Infect Dis 2010
3. Casals-Pascual et al. EPO and cerebral malaria. PNAS 2008
4. Bangirana et al. EPO for CM neurocognition. NEJM 2020
