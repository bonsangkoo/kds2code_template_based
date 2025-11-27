# Paper Review: KDS2Code Manuscript
**Date:** 2025-10-23
**Reviewer:** Claude Code
**Document:** /Users/bonsangkoo/My projects 2025/kds2code/template_based_v2/paper/manuscript/paper.md

---

## Overall Assessment

This is a **strong, well-structured paper** with significant contributions to automated code generation from regulatory documents. The work is thorough, the evaluation is comprehensive, and the writing is generally clear. However, there are several areas that could be strengthened before submission.

## Major Strengths

1. **Novel contributions**: The 5-level validation framework, semantic aggregation for composite workflows, and validation methodology insights are genuinely novel
2. **Comprehensive evaluation**: 75 rules with dual validation (GT + smoke testing) is thorough
3. **Clear methodology**: Good separation between pipeline creation and experimental evaluation
4. **Honest about limitations**: The discussion of specification ambiguity and structural dependencies is refreshingly candid
5. **Practical focus**: 94.5% correctness makes this deployable, not just academic

## Major Issues to Address

### 1. **Abstract is too dense**
The abstract tries to cover too much (97.3%, 94.5%, 9.6%, 70%, 5-level framework, 16 templates, 75 rules, semantic aggregation). Consider:
- Lead with the main achievement (automated pipeline from PDF to code)
- Focus on 2-3 key results instead of listing every metric
- Save detailed numbers for the body

**Suggested revision** (lines 11-13):
> "We demonstrate that 16 manually crafted templates can guide LLM generation across 75 diverse KDS rules, achieving 94.5% functional correctness through a novel 5-level validation framework that distinguishes structural validity from semantic interpretation challenges."

### 2. **Semantic Aggregation feels like a separate paper**
Section 7.2 (Composite Workflow Detection) is substantial and could be its own contribution. Currently it:
- Appears only in Discussion (not Methods or Results formally)
- Uses different methodology (not part of the 5-phase pipeline)
- Has its own complete evaluation (25 candidates, 3 composites, 9.6% reduction)

**Options:**
1. **Integrate fully**: Move to Section 4 as "Phase 5: Semantic Aggregation" and add to Results
2. **Reduce scope**: Present as "future work" with preliminary results
3. **Separate paper**: This is substantial enough for a focused follow-up paper

I recommend **Option 1** since you mention it in the abstract and contributions. It's currently confusing that a claimed contribution doesn't appear in Methods/Results.

### 3. **Results organization is confusing**
Section 6 has duplicate information:
- Sections 6.1-6.4 report by pipeline phase
- Section 6.5 reports by research objective
- Same data presented twice with different framing

**Suggestion**: Choose one primary organization (I recommend by research objective since that's what readers care about), and move phase-level details to appendices if needed.

### 4. **Some numbers don't match**
- Line 553: "73 valid programs" but line 616 says Unicode bug was fixed and included
- Line 782: "64 discovered rules" but line 779 says "62/64" generated
- Line 556: "62 rules" for smoke tests but line 779 says 64 discovered

**Action needed**: Carefully audit all numbers for consistency. Create a data flow diagram showing exactly how many rules at each stage.

### 5. **The "5.8× discovery rate" claim needs context**
Line 780: Claiming 5.8× more rules than manual implementation sounds impressive but needs caveats:
- Were the 11 GT rules meant to be exhaustive, or just examples?
- How many of the 64 discovered rules are actually useful in practice?
- Does discovering more rules = better, or could some be noise?

**Suggestion**: Add context about whether manual implementation aimed for completeness or just selected representative rules.

## Section-Specific Comments

### Introduction (Section 1)
- **Good**: Clear motivation, well-defined contributions
- **Issue**: Line 48 - "19% of initial failures" seems inconsistent with "70% of initial test failures (12 of 17)" in line 44
- **Suggestion**: Reconcile these numbers or clarify what's different

### Related Work (Section 2)
- **Good**: Covers relevant areas
- **Missing**: Recent work on LLM-based code generation (2023-2024 papers on GPT-4 for code)
- **Issue**: Lines 84-99 - The discussion of why you can't compare to HumanEval is good, but defensive. Consider shortening or moving to Discussion

### Methodology (Section 3)
- **Excellent**: The distinction between pipeline creation and experimental evaluation is very clear
- **Issue**: Line 107 - You reference `figures/flow_overall_methodology.txt` but it's not clear if readers will have access to this
- **Suggestion**: Ensure all referenced figures are included in submission

### Pipeline (Section 4)
- **Strong**: Detailed, clear, good running example
- **Issue**: Section 4.5 (Generation) lacks detail on prompt engineering
  - How exactly do you select which 2-3 templates?
  - What's the full prompt structure?
  - Appendix B helps, but should be referenced earlier
- **Issue**: Quality Assurance (4.7) feels out of place - consider integrating into relevant sections instead of separate subsection

### Experimental Design (Section 5)
- **Good**: Clear objectives and metrics
- **Issue**: Table 6 (line 468) - You show 11 GT rules but later say some failed validation? Clarify which ones passed 100%
- **Suggestion**: Add a table showing which GT rules map to which sections in KDS 11 50 15

### Results (Section 6)
- **Major issue**: As mentioned above, reorganization needed
- **Issue**: Figure references (lines 558, 635, 697) - ensure all figures exist and are properly captioned
- **Good**: Table 6 (Semantic Interpretation Challenges) is excellent - this is a key insight

### Discussion (Section 7)
- **Excellent**: Honest, thorough, insightful
- **Issue**: Section 7.2 (Semantic Aggregation) should be in Methods/Results if it's a claimed contribution
- **Issue**: Section 7.4 (Limitations) is too long - consider condensing or moving some to appendices
- **Good**: Section 7.5 (Implications for Code Generation Research) has valuable insights

### Conclusion (Section 8)
- **Good**: Clear summary
- **Issue**: Line 1219 - "eliminating 92% of manual implementation effort" - where does this number come from? Not mentioned earlier
- **Issue**: Too much repetition from abstract and intro

## Technical Issues

### 1. **Validation methodology evolution is confusing**
You present two different validation approaches:
- Initial naive testing (73% pass rate)
- Improved type-aware testing (93.5% pass rate)

But which results are you reporting in Results section? Make this crystal clear.

### 2. **The "100% structural validity" claim needs qualification**
Lines 595, 686 - You claim 100% structural validity, but earlier (line 612-614) you mention 2 rules where LLM refused to generate code. Are these:
- Not counted in the 73 generated programs?
- Counted as structural failures?
- Excluded from analysis?

### 3. **Template selection algorithm is vague**
Section 4.5.1 describes adaptive selection but doesn't give the algorithm. Add pseudocode or clearer decision rules.

### 4. **Statistical significance missing**
With only 75 rules (11 GT + 64 discovered), some of your percentage differences may not be statistically significant. Consider:
- Adding confidence intervals
- Statistical tests for key comparisons
- Acknowledging small sample size limitations

## Minor Issues

### Writing Quality
- **Line 122**: "See `figures/flow_overall_methodology.txt`" - use proper figure references
- **Line 654**: "# BSK: this in discussion?" - remove author comment
- **Line 813**: "This suggests that domain-specific code generation benefits more from careful template design than from large training datasets" - strong claim, needs more support
- Many sentences are very long (100+ words) - break up for readability

### Figures
- Ensure all figure references (fig1, fig2, fig3, fig4, fig6) exist
- Note: You reference fig6 before fig5 (line 697 vs not referenced)
- Add figure captions in the markdown where referenced

### Tables
- Table numbering is inconsistent (Table 1 appears at line 546, Table 2 at line 179, Table 3 at line 286)
- Renumber tables in order of appearance

### References
- References 10-12 are cited in text but not used - remove or use them
- Add more recent 2023-2024 references on LLMs for code

## Suggestions for Improvement

1. **Add a limitations box** early in the paper stating this is KDS-specific and requires adaptation for other building codes

2. **Clarify the semantic aggregation contribution** - either integrate it fully or present it as preliminary/future work

3. **Add examples of discovered rules** that are genuinely useful and were missed by manual implementation - this validates the 5.8× discovery claim

4. **Create a clear data flow table** showing: 256 sections → 79 filtered → 75 atomic → 73 generated → 69 validated → 66 optimized

5. **Consider adding**:
   - Comparison with fine-tuned smaller models (e.g., CodeLlama)
   - User study with actual structural engineers
   - Analysis of which template patterns are most reusable

## Final Recommendation

This is **strong work** that makes genuine contributions. With revision addressing the issues above (especially reorganization, number consistency, and semantic aggregation integration), this could be published at a top venue (ICSE, FSE, or ASE for software engineering; or a domain conference for building informatics).

**Priority fixes before submission:**
1. Reconcile all numbers and create consistent data flow
2. Decide how to handle semantic aggregation (integrate vs separate)
3. Reorganize Results section for clarity
4. Shorten abstract to focus on key contributions
5. Add statistical rigor (confidence intervals, significance tests)

---

## Next Steps

The reviewer recommends addressing major issues 1-5 first, then proceeding with technical issues and minor writing improvements. The paper has strong potential and the core contributions are valuable.
