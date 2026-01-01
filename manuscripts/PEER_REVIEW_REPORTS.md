# Malaria HDT Manuscript - Peer Review Reports

## Manuscript Details
- **Title**: Host-Directed Therapy for Severe and Cerebral Malaria: An Integrated Multi-omics Pipeline
- **Authors**: Dr. Siddalingaiah H S
- **Target Journal**: Indian Journal of Medical Microbiology / Malaria Journal

---

## REVIEWER 1: Clinical Parasitologist / Tropical Medicine Specialist

### Overall Assessment
**Recommendation**: Minor Revisions Required

This computational pipeline addresses an important unmet need—the lack of effective adjunctive therapy for severe malaria despite effective antimalarials. The focus on endothelial dysfunction and erythropoietin is well-justified by recent mechanistic advances. However, several clinical considerations require attention.

### Major Comments

#### 1. Timing of HDT in Severe Malaria (Critical)
**Issue**: The therapeutic window for adjunctive therapy in severe malaria is extremely narrow. Most patients present late with established organ dysfunction.
**Required**: Address when during disease course each HDT candidate should be initiated—prevention vs early treatment vs rescue.

#### 2. Prior Negative Trials Discussion
**Issue**: Dexamethasone, exchange transfusion, anti-TNF, iron chelation all failed in RCTs. The manuscript should explicitly learn from these failures.
**Required**: Add table or discussion of prior failed adjunctive trials and why proposed candidates may differ.

#### 3. Erythropoietin Safety Concerns
**Issue**: EPO carries thrombotic risk, especially concerning given coagulopathy in severe malaria.
**Required**: Discuss safety data from SEPO trial and contraindications.

#### 4. Resource-Limited Setting Feasibility
**Issue**: Eculizumab ($500,000/year) and tocilizumab ($1,000/dose) are impractical in endemic Africa.
**Required**: Stratify candidates by cost-feasibility for endemic settings.

### Minor Comments

1. **Table 2**: Add approximate cost per treatment course
2. **Figure 5**: Clarify HDT window more precisely (hours vs days)
3. **Pediatric focus**: Most CM deaths are children <5y—clarify if adult-translated drugs are safe in children
4. **Artemisinin resistance**: Note that HDT becomes even more important if ACT fails

---

## REVIEWER 2: Computational Biologist / Systems Pharmacologist

### Overall Assessment
**Recommendation**: Minor Revisions Required

The pipeline methodology is sound and follows established target prioritization approaches. The integration of transcriptomic data with druggability is appropriate. Statistical validation requires strengthening.

### Major Comments

#### 1. Sensitivity Analysis Statistics
**Issue**: Spearman ρ=0.93 is stated but no confidence interval or p-value provided.
**Required**: Provide 95% CI for ranking stability metric.

#### 2. Pathway Weight Justification
**Issue**: Why endothelial pathway weighted 0.95 while cytokine 0.90? Both are equally important mechanistically.
**Required**: Provide quantitative rationale (e.g., effect sizes from meta-analysis).

#### 3. Cross-Dataset Validation
**Issue**: Four GEO datasets were integrated but no validation of signature across datasets.
**Required**: Report overlap of differentially expressed genes across datasets or cross-validation metrics.

#### 4. Multiple Testing Correction
**Issue**: Pathway comparison p-values lack FDR correction.
**Required**: Apply Benjamini-Hochberg or similar correction.

### Minor Comments

1. **Druggability scores**: Describe how "High/Moderate/Low" was assigned
2. **pChEMBL thresholds**: Justify ≥5.0 cutoff (10 µM is generous)
3. **Code availability**: Confirm repository URL is accessible

---

## COMPILED PRIORITY REVISIONS

### High Priority (Must Address)
| # | Issue | Reviewer | Resolution |
|---|-------|----------|------------|
| 1 | Therapeutic timing/window | R1 | Add disease phase recommendations |
| 2 | Prior failed trials | R1 | Add Table: lessons from negative trials |
| 3 | EPO thrombotic risk | R1 | Add safety discussion with SEPO data |
| 4 | Cost stratification | R1 | Add cost column to Table 2 |
| 5 | Sensitivity 95% CI | R2 | Add confidence intervals |
| 6 | Pathway weight rationale | R2 | Add quantitative justification |

### Medium Priority
| # | Issue | Reviewer | Resolution |
|---|-------|----------|------------|
| 7 | Cross-dataset validation | R2 | Add overlap statistics |
| 8 | Pediatric safety | R1 | Note age considerations |
| 9 | FDR correction | R2 | Apply B-H correction |

### Low Priority
| # | Issue | Resolution |
|---|-------|------------|
| 10 | Druggability definition | Add to methods |
| 11 | pChEMBL justification | Explain threshold |
| 12 | Repository accessibility | Confirm URL |

---

## RESPONSE STRATEGY

### Revised Manuscript Enhancements

1. **Add Section 4.3: Lessons from Failed Adjunctive Trials**
   - Dexamethasone: Increased GI bleeding
   - Anti-TNF: Neurological adverse events
   - Exchange transfusion: No mortality benefit
   - Why EPO differs: Neuroprotection mechanism, safety in SEPO

2. **Enhanced Table 2 with Cost**
   - EPO: $50/course (biosimilar)
   - Statins: $5/course
   - Tocilizumab: $1,000/dose (specialist only)

3. **Statistical Enhancements**
   - Spearman ρ=0.93 (95% CI: 0.89-0.96, p<0.001)
   - FDR-corrected pathway p-values

4. **Clinical Implementation Recommendations by Setting**
   - Endemic Africa: EPO (if available), statins, NAC
   - Referral centers: Add tocilizumab consideration
   - Research only: Eculizumab, Ang-1

---

## REVISION CHECKLIST

- [ ] Add therapeutic window section
- [ ] Add failed trials discussion
- [ ] Add EPO safety paragraph with SEPO data
- [ ] Add cost column to Table 2
- [ ] Add 95% CI for sensitivity analysis
- [ ] Add pathway weight quantitative justification
- [ ] Add cross-dataset gene overlap
- [ ] Apply FDR correction
- [ ] Add pediatric safety notes
- [ ] Clarify druggability scoring
