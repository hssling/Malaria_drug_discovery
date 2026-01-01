# Malaria Host-Directed Therapy Pipeline

[![GitHub Actions](https://github.com/hssling/Malaria_drug_discovery/workflows/CI/badge.svg)](https://github.com/hssling/Malaria_drug_discovery/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

An integrated computational pipeline for identifying host-directed therapy (HDT) targets and repurposing candidates for **severe and cerebral malaria**, addressing the unmet need for adjunctive treatment despite effective antimalarial therapy.

## Key Findings

### Why Host-Directed Therapy?
- **619,000 deaths annually** despite artemisinin-based treatment
- **15-25% CFR** in cerebral malaria even with optimal antimalarials
- Deaths occur AFTER parasite clearance → host pathology drives mortality
- No adjunctive therapy has demonstrated survival benefit

### Priority Targets Identified

| Rank | Target | Pathway | Rationale |
|------|--------|---------|-----------|
| 1 | **ANGPT2** | Endothelial | Strongest mortality predictor |
| 2 | **TNF** | Cytokine | Inflammatory cascade |
| 3 | **EPO** | Neuroprotection | Phase 2 RCT efficacy |
| 4 | **IL6** | Cytokine | COVID-19 validated |
| 5 | **HMOX1** | Oxidative | Heme detoxification |

### Priority Drug Candidates

| Drug | Target | Evidence |
|------|--------|----------|
| **Erythropoietin** | EPOR | Reduced neuro sequelae (OR 0.45) |
| **Atorvastatin** | Endothelium | Ang-2 reduction, $0.10/day |
| **Tocilizumab** | IL-6R | COVID-19 success |
| **Eculizumab** | C5 | Complement blockade |

## Project Structure

```
Malaria_HDT_Pipeline/
├── config/malaria_config.yaml     # Configuration
├── data/gene_signature.csv        # 50-gene signature
├── outputs/
│   ├── figures/                   # 5 publication figures
│   └── tables/                    # Target & compound CSVs
├── manuscripts/                   # DOCX manuscripts
├── scripts/
│   ├── run_pipeline.py            # Target prioritization
│   ├── generate_figures.py        # Visualization
│   └── generate_manuscript.py     # Manuscript generation
├── tests/test_pipeline.py         # Unit tests
└── docs/METHODOLOGY.md            # Detailed methods
```

## Quick Start

```bash
# Clone repository
git clone https://github.com/hssling/Malaria_drug_discovery.git
cd Malaria_drug_discovery

# Install dependencies
pip install -r requirements.txt

# Run pipeline
python scripts/run_pipeline.py
python scripts/generate_figures.py
python scripts/generate_manuscript.py
```

## Clinical Translation Priority

### Tier 1 (Immediate)
- **Erythropoietin Phase 3 trial** in cerebral malaria children

### Tier 2 (Short-term)
- **Statin adjunctive pilot** in severe malaria adults

### Tier 3 (Research)
- Recombinant Ang-1 or Tie2 agonists
- IL-6R blockade evaluation

## Author

**Dr. Siddalingaiah H S**  
Professor, Department of Community Medicine  
Shridevi Institute of Medical Sciences, Tumkur, Karnataka, India  
Email: hssling@yahoo.com | ORCID: 0000-0002-4771-8285

## License

MIT License - see [LICENSE](LICENSE)

## Citation

```bibtex
@article{siddalingaiah2026malaria_hdt,
  title={Host-Directed Therapy for Severe and Cerebral Malaria: 
         An Integrated Multi-omics Pipeline},
  author={Siddalingaiah, H S},
  journal={Indian Journal of Medical Microbiology},
  year={2026}
}
```

## Acknowledgments

- NCBI GEO for transcriptomic data
- ChEMBL (EMBL-EBI) for compound bioactivity
- Open Targets Platform for druggability assessments
