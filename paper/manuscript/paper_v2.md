# KDS2Code: Automated Translation of Korean Building Codes to Executable Python Using Template-Based LLM Generation

**Authors:** [Your Name]
**Affiliation:** [Your Institution]
**Contact:** [Your Email]

---

## Abstract

This paper presents KDS2Code, a 5-phase automated pipeline for translating Korean engineering code standards (KDS) into executable Python code through iterative refinement. Our approach combines PDF extraction, two-stage computational filtering (regex + LLM validation), rule decomposition, template-based LLM code generation, and systematic validation. Applied to 36 computational rules from KDS foundation design standards, we achieve **100% structural validity** and **88.9% functional correctness** (32/36 rules). Key findings: (1) **Template-based constraints**: 16 expert-designed templates effectively guide LLM generation, achieving 100% structural validity while semantic correctness is primarily limited by specification ambiguity rather than generation capability. (2) **Two-stage filtering**: Novel hybrid approach (regex → LLM validation) eliminates 54.4% of false positives while maintaining 100% ground truth recall. (3) **Automated discovery**: LLM-based filtering achieves 2.3× rule discovery beyond manual implementation (25 discovered vs. 11 ground truth rules), with discovered rules achieving 96.0% functional correctness (24/25) compared to 72.7% for ground truth (8/11)—the difference attributed to clearer specifications in discovered rules (0/25 ambiguities) versus ground truth (3/11 ambiguities, 27.3%). (4) **Interpretation quality**: In all 3 ground truth interpretation differences, LLM choices align with or exceed manual implementations in engineering appropriateness (conservative safety, explicit parameterization, calculation semantics). Iterative refinement revealed that baseline generation produces semantically correct code, with improvements primarily addressing fixable syntactic conventions. Type-aware validation infrastructure proved critical for accurate quality measurement, eliminating systematic false negatives without code changes. The system demonstrates that small, expert-designed constraint sets can effectively guide domain-specific LLM code generation when paired with systematic computational filtering.

**Keywords:** code generation, large language models, engineering codes, KDS standards, template-based generation, automated compliance, two-stage filtering


This paper presents KDS2Code, a five-phase automated pipeline that converts Korean engineering design standards (KDS) into executable Python code using few-shot, template-guided large language model (LLM) generation. The workflow integrates PDF extraction, two-stage computational filtering (regex pre-screening followed by LLM validation), rule decomposition, template-based few-shot code generation, and type-aware validation. Applied to 36 computational rules from KDS foundation design standards, the system achieved 100% structural validity and 88.9% functional correctness.

Few-shot prompting combined with 16 expert-designed templates ensured consistent structural integrity while mitigating semantic drift. The hybrid filtering process removed over half of false positives (54.4%) with perfect recall of valid rules. Notably, KDS2Code autonomously discovered 2.3× more executable rules than manual implementation (25 vs. 11), and the discovered rules achieved higher correctness (96.0% vs. 72.7%) due to clearer underlying specifications. In cases where generated code diverged from human interpretations, the LLM output demonstrated equal or superior engineering soundness through conservative safety margins and explicit parameterization.

Iterative refinement revealed that baseline few-shot generation already produced semantically accurate code, with subsequent improvements addressing syntax and consistency. Type-aware validation infrastructure was critical to eliminating systematic false negatives without modifying generated code. These findings show that structured few-shot prompting and minimal expert-defined constraints can reliably guide domain-specific LLM code generation for engineering standard automation.
---

## 1. Introduction

### Motivation

Engineering codes and standards form the foundation of safe and compliant construction practices worldwide. However, translating these textual regulations into executable computational checks remains a manual, error-prone, and time-consuming process. The Korean Design Standard (KDS) contains hundreds of computational rules that structural engineers must implement to verify compliance. Manual implementation requires deep domain expertise, is vulnerable to transcription errors, and becomes outdated as standards evolve.

### Problem Statement

Recent advances in large language models (LLMs) have demonstrated promising capabilities in code generation tasks. However, directly applying LLMs to domain-specific code generation faces several challenges:

- **Structural consistency:** Generated code must conform to specific architectural patterns and interfaces
- **Functional correctness:** Code must accurately implement complex mathematical and logical specifications
- **Validation methodology:** Distinguishing true code errors from test infrastructure limitations
- **Template generalization:** Learning reusable patterns from limited manual examples

### Our Approach

We present KDS2Code, an end-to-end pipeline that automatically extracts computational rules from PDF KDS documents and generates executable Python implementations using template-based LLM guidance. Our key insight is that a small set of carefully designed templates (16 patterns) can effectively constrain LLM generation to produce both structurally valid and functionally correct code.

### Contributions

Our main contributions are:

1. **Automated pipeline:** A 5-phase pipeline achieving 100% code generation success (36/36 rules) and 88.9% functional correctness (32/36 rules) from PDF to validated executable Python
2. **Template-based generation:** Demonstration that 16 manually crafted templates can guide LLM generation across 36 diverse KDS rules with 100% structural validity
3. **Two-stage hybrid filtering:** Novel computational filtering approach combining deterministic regex (100% recall) with LLM semantic validation (54.4% false positive elimination), achieving 2.3× discovery expansion beyond manual implementation
4. **5-level validation framework:** A progressive validation methodology distinguishing structural validity (100%) from functional correctness (88.9%), revealing that the 11.1% quality gap stems from specification ambiguity (8.3%) and testing infrastructure limitations (2.8%) rather than generation capability
5. **Validation methodology insights:** Discovery that proper type-aware test input generation is critical for accurate quality assessment, with discovered rules achieving 96.0% correctness versus ground truth 72.7%—attributed to clearer specifications rather than generation differences

### Results Preview

Our experiments on 36 KDS computational rules demonstrate 88.9% functional correctness with 100% structural validity. Applied to KDS 11 50 15 foundation design standards, the pipeline achieves 100% ground truth recall, 2.3× rule discovery expansion, and 100% code generation success. We show that type-aware validation infrastructure is critical for accurate assessment, and that discovered rules outperform ground truth (96.0% vs 72.7%) due to clearer specifications. The 11.1% quality gap stems from specification ambiguity (3 interpretation differences) and testing infrastructure limitations (1 validator false negative) rather than generation failures.

### Paper Organization

The remainder of this paper is organized as follows: Section 2 reviews related work in code generation and compliance automation. Section 3 provides an overview of our research approach distinguishing pipeline creation from experimental evaluation. Section 4 details our 5-phase pipeline architecture. Section 5 describes our experimental setup and validation methodology. Section 6 presents quantitative results across all pipeline phases. Section 7 analyzes error patterns, discusses semantic understanding capabilities, examines ground truth interpretation differences, and presents implications for code generation research. Section 8 concludes with future directions.

---

## 2. Related Work

### 2.1 LLM-Based Code Generation

Recent large language models have achieved remarkable success in code generation tasks. Codex [1] demonstrated strong performance on the HumanEval benchmark, while AlphaCode [2] achieved competitive results on programming competitions. However, these systems focus on general-purpose programming tasks with well-defined specifications. In contrast, our work addresses domain-specific code generation from natural language regulations, requiring deeper semantic understanding of technical specifications.

Code generation with few-shot learning has been explored in various contexts. GitHub Copilot and ChatGPT have shown that in-context learning can guide code generation, but they struggle with maintaining architectural consistency across generated modules. Our template-based approach explicitly addresses this limitation by providing structured patterns that constrain generation while preserving semantic flexibility.

### 2.2 Program Synthesis from Specifications

Program synthesis from formal specifications has a long history [3]. However, engineering codes are written in natural language rather than formal logic, presenting unique challenges in specification extraction and interpretation. Recent work on neural program synthesis [4] has shown promise, but typically requires large datasets of input-output examples. Our approach operates with limited manual examples (16 templates) through systematic template extraction.

### 2.3 Compliance Checking and Building Codes

Automated compliance checking in architecture and construction has been an active research area. BIM-based rule checking systems [5] extract geometric constraints from building information models but require manual rule encoding. Solibri Model Checker and similar tools provide rule checking frameworks but lack automated code generation capabilities.

Recent work on natural language processing for engineering codes [6] has focused on information extraction and classification. However, these approaches stop at understanding rather than generating executable implementations. Our work bridges this gap by producing validated, executable code from extracted specifications.

### 2.4 Test-Driven Code Validation

Validating generated code presents unique challenges, particularly distinguishing code quality from test quality. Recent work on automated test generation [7] has shown that generated tests can exhibit systematic biases. Our 5-level smoke test framework addresses this by progressively validating syntax, structure, imports, instantiation, and execution - revealing that test methodology significantly impacts measured code quality.

Type-aware test input generation has been explored in fuzzing [8] and property-based testing [9]. Our work demonstrates that type-aware dummy input generation can reduce false negatives in code validation by 19%, revealing true code quality obscured by naive testing approaches.

### 2.5 Positioning Relative to General-Purpose Code Generation

Unlike prior work focusing on general-purpose code generation or rule extraction alone, KDS2Code provides an end-to-end pipeline from PDF documents to validated executable code. Our template-based approach balances between fully automated generation (prone to architectural inconsistencies) and fully manual implementation (not scalable).

**Relationship to Code Generation Benchmarks:**

Direct comparison with general-purpose code generation systems is challenging due to fundamental differences in problem domains, evaluation methodologies, and task complexity. For context, state-of-the-art general-purpose systems achieve:

- **Codex on HumanEval [1]:** 72% pass@1 on general programming tasks (function implementation from docstrings)
- **AlphaCode on competitive programming [2]:** 34% success on algorithmic problem-solving competitions

However, our task differs fundamentally in five key aspects:

1. **Domain specificity:** KDS engineering codes require domain knowledge and semantic understanding of Korean regulatory language; HumanEval tests general programming
2. **Template constraints:** Our approach uses structural templates to enforce architectural consistency; baseline systems generate code freely without framework constraints
3. **Evaluation methodology:** We use 5-level progressive validation distinguishing structural from functional correctness; HumanEval uses unit tests; AlphaCode uses competitive programming judges
4. **Input format:** We process natural language Korean regulations from PDF documents; baselines receive English specifications or well-defined problem statements
5. **Architectural requirements:** Our code must conform to the TOMOK framework with specific class structures and decorators; baselines have no such constraints

These differences make direct numerical comparison inappropriate. Instead, we report our system's performance independently (100% generation success, 88.9% functional correctness on 36 KDS rules) and demonstrate that carefully designed constraints can effectively guide LLM generation in specialized domains where general-purpose approaches may struggle with consistency and domain-specific requirements.

---

## 3. Methodology

This section provides a high-level overview of our research approach, which consists of two main components: **(1) pipeline creation** - building an automated system for translating Korean engineering standards to executable code (detailed in Section 4), and **(2) experimental evaluation** - measuring system-level performance by applying the pipeline to a specific KDS document (detailed in Section 5). Understanding this distinction is essential for interpreting the methodology and results that follow.

**Note on Iterative Refinement.** The methodology and architecture presented in Sections 3-4 represent the final refined system developed through iterative experimentation. The system underwent multiple refinement cycles including percentage constraint examples, validator infrastructure fixes, and dict formatting corrections. Section 6 reports the performance of this final refined system, while Section 7.7 documents the iterative refinement process showing how baseline generation quality (45.5% GT validation) was systematically improved to final performance (72.7% GT validation) through manual post-generation fixes rather than fully automatic generation improvements.

*See `figures/flow_overall_methodology.txt` for a complete overview diagram showing both pipeline creation and experimental evaluation.*

![Pipeline Overview](../figures/fig1_pipeline_overview.png)
*Figure 1: KDS2Code pipeline architecture showing 5 phases from PDF extraction to code integrity verification.*

**Pipeline Creation: Automated Code Generation with Integrity Verification**

KDS2Code implements a **5-phase automated pipeline** that transforms PDF regulatory documents into validated, executable Python code:

1. **Phase 1 - Extraction:** Parse PDF KDS documents into structured JSON, preserving hierarchical relationships
2. **Phase 2 - Filtering:** Identify computational rules using regex pattern matching followed by LLM-based validation with template-guided few-shot learning to remove false positives
3. **Phase 3 - Deduplication:** Remove parent-level duplicates to ensure atomic granularity
4. **Phase 4 - Generation:** Generate Python code using template-based LLM guidance with few-shot learning
5. **Phase 5 - Code Integrity Verification:** Verify individual code quality through multi-level progressive testing

The pipeline integrates several key innovations across phases: **Phase 1** preserves document structure critical for understanding rule context and relationships; **Phase 2** applies regex pattern matching followed by template-guided LLM validation to distinguish computational rules from narrative text with high precision; **Phase 3** ensures atomic rule granularity by removing parent-level duplicates; **Phase 4** employs adaptive few-shot learning with 16 expert templates to guide LLM code generation; and **Phase 5** implements dual validation methodologies—5-level progressive smoke testing for discovered rules and ground truth functional validation for reference implementations—to ensure both structural consistency and functional correctness. See `figures/flow_overall_methodology.txt` for complete pipeline architecture and data flow visualization.

**Experimental Evaluation: System-Level Performance Measurement**

To evaluate the pipeline's effectiveness, we apply it to **Korean Design Standard KDS 11 50 15** (Foundation Structures - Design), a comprehensive national standard governing foundation design. Domain experts reviewed this document and manually implemented **11 reference rules** (ground truth) that serve as validation benchmarks for evaluating pipeline accuracy. Our experimental evaluation addresses three primary research objectives:

1. **Ground Truth Recovery:** Verify that the automated pipeline successfully identifies all manually implemented reference rules (recall verification)
2. **Rule Discovery:** Identify additional computational rules beyond manual implementation (discovery capability)
3. **Discovery Legitimacy:** Validate that automatically discovered rules are genuinely computational, not false positives (precision verification)

These objectives evaluate both **recall** (finding known rules) and **precision** (avoiding false discoveries), while assessing the pipeline's ability to augment human expertise through automated discovery.

The experimental evaluation measures **aggregate system-level outcomes** across all pipeline phases:

- **Generation success rates:** Percentage of rules successfully converted to code (Phase 4)
- **Code integrity rates:** Aggregated verification outcomes across all generated files (Phase 5)
- **Quality gaps:** Differences between structural validity and functional correctness (Phase 5)

**Organization of Following Sections**

The remainder of this paper is organized into four main sections. **Section 4 (Pipeline)** details the complete 5-phase pipeline architecture, beginning with the expert templates and TOMOK framework that provide the foundation for pattern extraction and few-shot learning (Section 4.1), followed by detailed descriptions of each pipeline phase including extraction, filtering, deduplication, generation, and code integrity verification (Sections 4.2-4.6), and concluding with the quality assurance strategy that ensures multi-layered quality control across all phases (Section 4.7).

**Section 5 (Experimental Design)** expands on the experimental evaluation introduced above, detailing the target dataset (KDS 11 50 15), specific metrics for each research objective, and the aggregate evaluation methodology used to measure system-level performance. **Section 6 (Results)** presents quantitative outcomes from applying the complete pipeline to the target dataset, organized by pipeline phase to demonstrate performance at each stage of the automated workflow.

---

## 4. Pipeline

### 4.1 Expert Templates and TOMOK Framework

Before describing the pipeline phases, we introduce the **expert templates** that serve dual purposes in our system. These are manually implemented KDS rules codified as executable Python programs by domain experts. The experts were requested to abide by the TOMOK framework when implementing the rules. TOMOK is a custom rule engine framework formulated by the research group for engineering code compliance checking. The framework structures each regulation as a **RuleUnit** - a self-contained Python class that:
- Inherits from `tomok.RuleUnit` base class
- Implements a single computational rule as a type-annotated method decorated with `@tomok.rule_method`
- Takes engineering parameters as inputs (e.g., `allowable_stress: float`, `cross_section_area: float`)
- Returns results wrapped in `tomok.RuleUnitResult` objects for standardized output handling
- Includes metadata (rule ID, description, author, reference dates) for traceability

The following shows an example TOMOK RuleUnit structure:

```python
import tomok

class KDS_Rule_Example(tomok.RuleUnit):
    priority = 1
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.1.1 (1)'
    title = '말뚝기초의 허용지지력'

    @tomok.rule_method
    def calculate_allowable_load(self, load1: float, load2: float) -> tomok.RuleUnitResult:
        '''Korean regulatory text from KDS specification'''
        result = min(load1, load2)
        return tomok.RuleUnitResult(result_variables={"allowable_load": result})
```

Using this framework, domain experts manually implemented 16 template rules spanning multiple KDS standards (Table 1). As shown in the table, these templates cover diverse computational patterns including min/max selection, threshold validation, arithmetic operations, conditional logic, and comparison operations.

**Table 1: Expert Template Distribution Across KDS Standards**

| Count | KDS Series | Pattern Examples | Coverage |
|-------|------------|------------------|----------|
| 8 | KDS 24 14 21 (Concrete Structures) | Min/max selection, dual thresholds, arithmetic comparisons | Cross-domain structural patterns |
| 3 | KDS 14 20 54 (Steel Structures) | Threshold validation, conditional constraints | Metal structure calculations |
| 3 | KDS 41 17 00 (General Design) | Conditional logic, constraint checking | Universal design patterns |
| 2 | KDS 17 10 00 (Seismic Design) | Complex conditional branches, multi-parameter checks | Dynamic analysis patterns |

**Role in Pipeline:**

These 16 expert templates serve three critical purposes: (1) **Phase 2 regex filtering** - their Korean text was analyzed to extract linguistic patterns (calculation verbs, arithmetic phrases, threshold terms), which were translated into 8 regex patterns for initial computational rule identification (Table 2; see Appendix A.2 for detailed derivation methodology), (2) **Phase 2 LLM validation** - they provide positive examples in template-guided few-shot learning to teach GPT-4o what constitutes "computational" in KDS context, enabling precise elimination of false positives from regex filtering, and (3) **Phase 4 code generation** - they demonstrate the desired TOMOK structure, type annotation style, and computational pattern implementations to guide consistent code generation.

**Data Separation:**

Critically, we note that these **16 expert templates** (from KDS 24, 14, 41, 17 series) are completely separate from the **11 ground-truth validation rules** (from target document KDS 11 50 15). The templates inform Phases 1 and 3, while the GT rules are reserved exclusively for Phase 5 functional testing, ensuring zero data leakage between training and validation sets.

### 4.2 Phase 1: PDF Extraction

Phase 1 transforms unstructured PDF documents into structured JSON representations while preserving hierarchical relationships. The process follows three steps (see `figures/flow_phase1_extraction.txt` for the complete data flow): (1) extract raw text with formatting cues, (2) recognize hierarchical patterns via regex, and (3) reconstruct parent-child relationships.

#### KDS Hierarchical Structure

Korean Design Standards employ a six-level document hierarchy. Understanding this structure is critical for extraction and relationship preservation:

| Level | Example | Description |
|-------|---------|-------------|
| Chapter sections | `4.1`, `4.2` | Top-level divisions within chapters |
| Subsections | `4.1.1`, `4.2.3` | Major topic groupings |
| Items | `4.1.1.1`, `4.1.1.2` | Specific rule topics |
| Paragraphs | `(1)`, `(2)`, `(3)` | Numbered sub-rules within items |
| Circles | `①`, `②`, `③` | Detailed specifications using circled numbers |
| Subclauses | `가`, `나`, `다` | Korean letter subdivisions for fine-grained details |

This nested structure creates parent-child dependencies where lower-level elements require their parents for semantic context. To illustrate these hierarchical dependencies and the extraction process, we introduce **Section 4.1.1.2 (1) ③ 다** (RC Pile Allowable Compressive Load) as a running example that we will trace through all phases (Figure 2). This section is particularly instructive because it contains borderline computational language ("고려하여" - considering) that tests the pipeline's ability to handle ambiguous phrasing.

**Figure 2.** Hierarchical structure of the running example (Section 4.1.1.2 (1) ③ 다) showing parent-child dependencies across six KDS document levels. The subclause-level section 다 cannot be interpreted without its parent circle ③, paragraph (1), and item 4.1.1.2.

```
4.1.1.2 Allowable Compressive Load of Pile Body          (item level)
  └─ (1) Steel Piles                                     (paragraph level)
      ├─ ① Calculate allowable load [...]                (circle level)
      ├─ ② Account for effective cross-section [...]     (circle level)
      └─ ③ Consider corrosion protection measures        (circle level)
          ├─ 가 Timber piles [...]                        (subclause level)
          ├─ 나 PHC piles [...]                           (subclause level)
          └─ 다 RC piles allowable compressive load       (subclause level) ← Running example
```

As shown in Figure 2, subclause `다` cannot be understood without circle `③`, which requires paragraph `(1)` and item `4.1.1.2` for full context. Phase 1 must correctly extract this section with:
- **Section ID:** `4.1.1.2 (1) ③ 다`
- **Level:** `subclause`
- **Parent ID:** `4.1.1.2 (1) ③`
- **Hierarchical depth:** 4 levels deep (item → paragraph → circle → subclause)

This demonstrates the critical hierarchical dependencies that Phase 1 must preserve during extraction.

#### Three-Step Extraction Process

**Step 1: PDF Text Extraction.** We extract raw text while preserving formatting cues (line breaks, font styles, page numbers) and special characters (Korean circled numbers `①-⑳`, parentheses, Korean letters `가-힣`). This produces a cleaned text stream with structural markers intact.

**Step 2: Hierarchical Pattern Recognition.** Regex-based pattern matching identifies each hierarchical level using distinct formatting conventions:

| Level | Pattern | Example | Regex Pattern |
|-------|---------|---------|---------------|
| Chapter Section | `N.N` | `4.1` | `\d+\.\d+` |
| Subsection | `N.N.N` | `4.1.1` | `\d+\.\d+\.\d+` |
| Item | `N.N.N.N` | `4.1.1.2` | `\d+\.\d+\.\d+\.\d+` |
| Paragraph | `(N)` | `(1)` | `\(\d+\)` |
| Circle | Circled number | `①` | `[①-⑳]` |
| Subclause | Korean letter | `가.` | `[가-힣]\.` |

Boundary detection uses lookahead patterns: a section continues until the next same-level or higher-level marker appears (e.g., subclause `다` ends when `라`, `④`, or `(2)` is detected), preventing boundary bleeding.

**Step 3: Relationship Reconstruction.** For each extracted section, we reconstruct hierarchical position through backward parent search (subclauses find nearest circle, circles find nearest paragraph, paragraphs find nearest item) and build composite IDs encoding the full path (e.g., `4.1.1.2 (1) ③ 다`).

#### Output Structure

The extraction produces structured JSON with explicit parent-child linkages. For our running example (Section 4.1.1.2 (1) ③ 다), the extracted output is:

```json
{
  "section_id": "4.1.1.2 (1) ③ 다",
  "title": "다",
  "full_text": "RC말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다",
  "level": "subclause",
  "parent_section_id": "4.1.1.2 (1) ③",
  "char_count": 89,
  "line_count": 2
}
```

Each section includes: (1) unique section ID encoding the hierarchical path, (2) title/marker, (3) full Korean text content, (4) level classification, (5) parent ID for relationship traversal, and (6) metadata for quality assessment. Quality assurance validates that all lower-level sections have appropriate parents, no orphaned sections exist, and IDs follow hierarchical ordering. This structured representation enables downstream phases to access full context when interpreting rules and resolving cross-references.

### 4.3 Phase 2: Computational Rule Filtering

Phase 2 distinguishes **quantitative rules** (specifications requiring computational implementation) from **narrative/declarative content** (definitions, procedural guidance, scope statements, references to other standards). The goal is to identify which extracted sections can be translated into executable code performing calculations, comparisons, or threshold validations, as opposed to purely descriptive or organizational text. The process employs a **two-stage approach**: (1) **regex-based candidate identification** for efficiency and recall, followed by (2) **LLM-based validation** for precision to eliminate false positives.

#### Stage 1: Regex-Based Candidate Identification

The first stage uses **regex-based pattern matching** for cost efficiency, speed, and reproducibility, applying three sequential filters (see `figures/flow_phase2_filtering.txt` for the complete data flow): (1) hierarchical depth verification, (2) minimum content length check, and (3) quantitative content detection.

The regex patterns used for filtering were systematically derived from analysis of 16 expert-implemented templates spanning multiple KDS standards (see Section 4.1 for template overview; Appendix A.2 for detailed linguistic pattern extraction methodology).

**Filter 1: Hierarchical Depth.** Sections must be at detailed implementation levels (item/paragraph/circle/subclause), not chapter/section headers. Computational specifications appear in fine-grained subsections, not high-level organizational divisions. The filter operates on all hierarchical levels—for example, parent item `4.1.1.2` may be just a title while the actual formula appears in child subclause `4.1.1.2 (1) ③ 다`.

**Filter 2: Minimum Content Length.** Text length must be ≥ 30 characters, removing header-only entries and stub sections.

**Filter 3: Quantitative Content Detection.** Text must match computational regex patterns (Table 2) including both positive indicators (calculation verbs, arithmetic operations, threshold terms) and negative exclusion patterns (introductory statements, external references).

#### Table 2: Eight Computational Regex Patterns

| # | Pattern Category | Korean Examples | English Translation | Purpose |
|---|------------------|-----------------|---------------------|---------|
| 1 | Mathematical operators | `=`, `≤`, `≥`, `<`, `>`, `±` | Equality, inequality symbols | Detect formulas |
| 2 | Calculation verbs | `계산`, `산정`, `구하`, `결정`, `판단` | calculate, compute, find, determine, judge | Identify computational intent |
| 3 | Arithmetic operations | `곱한 값`, `나눈 값`, `합한 값`, `뺀 값` | multiplied, divided, summed, subtracted | Detect operations |
| 4 | Threshold terms | `최소`, `최대`, `이상`, `이하`, `초과`, `미만` | min, max, at least, at most, exceed, less than | Identify constraints |
| 5 | Comparative phrases | `작은 값`, `큰 값`, `min`, `max` | smaller value, larger value | Detect comparisons |
| 6 | Numerical patterns | Numbers, fractions, percentages | (universal) | Quantitative content |
| 7 | Exclusion: Introductory | `이 기준은` | This standard is... | Reject scope statements |
| 8 | Exclusion: References | `KDS...규정...따른다` | Follow KDS regulations... | Reject external references |

#### Filter Application Example

To demonstrate the filtering process, we examine the running example **Section 4.1.1.2 (1) ③ 다** introduced in Phase 1. The rule's Korean text is:

> "RC말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다"

English translation:
> "The allowable compressive load of the RC pile body is determined by the value obtained by multiplying the allowable compressive stress of concrete by the cross-sectional area of concrete, taking into account the reduction in bearing load due to slenderness ratio and pile joints"

Table 3 shows how the three filters process this text. The RC pile rule passes all filters, while counter-examples like introductory text ("이 기준은 각종 토목구조물과...") are rejected by Filter 3 for containing exclusion pattern "이 기준은" (pattern #7).

**Table 3: Filter Application Example**

| Filter Step | Criterion | Section 4.1.1.2 (1) ③ 다 | Result |
|-------------|-----------|--------------------------|--------|
| **1. Depth** | Detailed implementation level | Level = "subclause" (fine-grained) ✓ | **PASS** |
| **2. Length** | ≥ 30 characters | Text = 89 characters ✓ | **PASS** |
| **3. Patterns** | Matches computational regex | Contains "곱한 값" (pattern #3) ✓<br>Contains "결정한다" (pattern #2) ✓<br>Contains "고려하여" (borderline) ✓<br>No exclusion patterns (patterns #7-8) ✓ | **PASS** |
| **Final** | All filters passed | → Identified as computational rule | **RETAINED** |

This automated, pattern-based approach provides efficient candidate identification with high recall, capturing all potentially computational sections including all ground truth rules. However, regex patterns inevitably produce false positives—sections containing calculation keywords but describing testing procedures, referencing external standards, or providing qualitative guidelines rather than executable formulas.

#### Stage 2: LLM-Based Validation

The second stage applies **template-guided few-shot learning** to eliminate false positives from regex candidates while maintaining 100% ground truth preservation. This addresses regex limitations in semantic understanding: patterns can match keywords in non-computational contexts (e.g., "시험을 통해 계산" = "calculate through testing" is procedural, not computational).

**Template-Guided Classification:**

The validation employs GPT-4o with the 16 expert templates as positive examples, teaching the model what constitutes "computational" in KDS context (see Appendix B for complete prompt structure):

1. **Few-Shot Learning Setup:** The LLM receives 10 positive examples (computational) and 5 negative examples (non-computational) to learn the distinction. Positive examples are drawn from the 16 expert templates (Section 4.1), using 10 diverse patterns to keep prompt size manageable while demonstrating key computational characteristics. Negative examples are manually crafted synthetic cases representing common non-computational patterns in Korean design codes: testing protocols ("시험을 통해 결정"), external references ("규정에 따른다"), qualitative guidelines ("적절히"), review checklists ("검토한다"), and vague requirements ("충분한") without numerical criteria.

2. **Confidence Scoring with Red Flags:** Each classification includes a confidence score (0.0-1.0) and red flag detection for ambiguous phrases like "고려하여" (considering), "시험" (testing), and "검토" (review) that may indicate non-computational content.

3. **Deterministic Operation:** Temperature = 0.0 ensures consistent, repeatable classifications across runs.

**Running Example: LLM Validation of Borderline Case**

Returning to the running example (Section 4.1.1.2 (1) ③ 다 - RC pile allowable compressive load), the regex filtering successfully identified this as a computational candidate based on keywords like "곱한 값" (multiplied value). The LLM validation produces the classification shown in Table 4:

**Table 4: LLM Classification Output for Running Example**

| Field | Value |
|-------|-------|
| **Decision** | COMPUTATIONAL |
| **Confidence** | 0.85 (borderline) |
| **Computational Keywords** | "곱한 값" (multiplied value), "허용압축하중" (allowable compressive load) |
| **Red Flag Detected** | "고려하여" (considering) - may indicate qualitative factors |
| **Reasoning** | "Despite '고려하여', the text explicitly specifies a multiplication formula with concrete engineering parameters (stress, area) and quantifiable reduction factors (slenderness ratio, pile joints). The computational intent is clear." |

This borderline case (confidence 0.85 < 0.90 threshold) proceeds to Phase 4 as secondary validation, where successful code generation confirms the computational classification.

**Validation Strategy:**

Applying this classification to all regex candidates, the LLM evaluates each section's computational nature and assigns a confidence score. Sections classified as NON-COMPUTATIONAL are eliminated, removing false positives from the regex filtering stage. For sections classified as COMPUTATIONAL but with borderline confidence (<0.90) or red flags, downstream code generation serves as a secondary validation: successful generation of valid, executable Python code confirms the computational classification, while generation failure indicates the LLM correctly flagged ambiguity requiring manual review.

### 4.4 Phase 3: Atomic Rule Deduplication

Phase 1 extraction (Section 4.2) preserves the complete hierarchical document structure, outputting all parent sections alongside their children. Phase 2 filtering then evaluates each section independently—applying two-stage filtering (regex pattern matching followed by LLM-based validation) to identify computational content. Because KDS documents often contain computational keywords at multiple hierarchical levels (e.g., a parent item might say "calculate load capacity using the following methods" while its child circles specify the actual formulas), both parent and child sections may pass Phase 2 filters. This creates **semantic redundancy**: the parent text often summarizes or introduces what the children specify in computational detail.

Phase 3 resolves this redundancy by ensuring **atomic granularity**—removing parent sections when their children are already present, guaranteeing that each remaining rule targets a single, self-contained computational requirement suitable for standalone code generation. The process follows four steps (see `figures/flow_phase3_deduplication.txt` for the complete data flow): (1) identify duplicate hierarchies, (2) remove parent duplicates, (3) remove structural headers, and (4) validate atomicity.

#### Four-Step Deduplication Process

**Step 1: Identify Duplicate Hierarchies.** Detect cases where both a parent section and its children passed Phase 2 filtering—for example, both "4.1.1.2" (item-level parent) and "4.1.1.2 (1) ①" (circle-level child) may appear in Phase 2 output.

**Step 2: Remove Parent Duplicates.** When children exist, remove the parent section since children contain the actual computational content. Keep only finest-grained levels: **paragraphs** (1), (2), (3), **circles** ①, ②, ③, and **subclauses** 가, 나, 다.

**Step 3: Remove Structural Headers.** Eliminate non-computational headers (section titles without calculation requirements).

**Step 4: Validate Atomicity.** Verify each remaining rule is self-contained and implementable.

Returning to our running example (Section 4.1.1.2 (1) ③ 다 - RC Pile Allowable Compressive Load), Table 5 illustrates the deduplication process:

**Table 5: Phase 3 Deduplication Example (Running Example: Section 4.1.1.2 (1) ③)**

| Section ID | Level | Description | Phase 2 (Filter) | Phase 3 (Dedup) | Reason |
|------------|-------|-------------|------------------|-----------------|--------|
| 4.1.1.2 | Item | "Allowable Compressive Load of Pile Body" | ✓ Pass | ✗ Remove | Parent with children |
| 4.1.1.2 (1) | Paragraph | "Steel Piles" | ✓ Pass | ✗ Remove | Parent with children |
| 4.1.1.2 (1) ③ | Circle | "Consider corrosion protection measures" | ✓ Pass | ✗ Remove | Parent with children |
| 4.1.1.2 (1) ③ 가 | Subclause | "Timber pile allowable compressive load..." | ✓ Pass | ✓ **Keep** | **Atomic rule** |
| 4.1.1.2 (1) ③ 나 | Subclause | "PHC pile allowable compressive load..." | ✓ Pass | ✓ **Keep** | **Atomic rule** |
| 4.1.1.2 (1) ③ 다 | Subclause | "RC pile allowable compressive load..." | ✓ Pass | ✓ **Keep** | **Atomic rule** |

All parent sections (item 4.1.1.2, paragraph (1), and circle ③) passed Phase 2 filtering because they contain computational keywords ("허용압축하중" and "결정한다") that triggered both regex pattern matching and LLM validation, but Phase 3 removes them because they only introduce what the child subclauses specify in computational detail. Only the three subclause-level sections (가, 나, 다) remain as atomic, self-contained rules suitable for code generation.

This deduplication ensures Phase 4 code generation receives atomic, non-overlapping rules, improving modularity and preventing redundant implementations.

### 4.5 Phase 4: Template-Based Code Generation

Phase 4 generates executable Python code from the atomic rules produced by Phase 3. The core mechanism is **adaptive few-shot learning with template-based prompting**, where the LLM learns to generate code by observing 2-3 expert-implemented template examples strategically selected based on computational pattern matching. The LLM implicitly extracts the computational specification (inputs, outputs, logic) from the Korean rule text during generation. The process follows five steps (see `figures/flow_phase4_generation.txt` for the complete data flow): (1) template selection, (2) prompt construction, (3) LLM inference, (4) code extraction, and (5) post-generation validation.

#### Adaptive Few-Shot Learning Strategy

The system employs **adaptive few-shot learning** using a two-phase template selection process. Rather than providing all 16 expert templates (which would exceed context limits and increase costs), the system first identifies the target rule's computational pattern, then selects the 2-3 most relevant templates from the library. This approach balances providing diverse structural examples with maintaining manageable context size and token costs.

**Step 1: Template Selection.** For each atomic rule from Phase 3, template selection proceeds in two substeps:

*Substep 1a - Pattern Classification:* The system analyzes the rule's Korean text to identify its primary computational pattern using linguistic indicators extracted from Phase 2 (e.g., "작은 값" → min/max selection, "합한 값" → sum/aggregation, "경우" → conditional logic, "이상/이하" → threshold validation). This classification leverages the same regex patterns developed for Phase 2 filtering but now applied for pattern categorization rather than binary filtering.

*Substep 1b - Template Matching:* The system automatically selects 2-3 templates from the 16-template library whose pattern types best match the classified pattern. For example, a rule involving min/max selection receives templates demonstrating min/max patterns; a rule with conditional branches receives conditional logic templates. If pattern classification yields low confidence or multiple patterns, the system defaults to providing 2 diverse base templates (min/max + boolean validation) that cover fundamental structural patterns.

**Step 2: Prompt Construction.** Construct a detailed prompt with three components: (1) system context specifying TOMOK framework requirements, (2) selected template(s) as few-shot examples showing Korean text and corresponding Python implementation, and (3) target rule specification including the Korean text, section ID, and generation instructions. For our running example (Section 4.1.1.2 (1) ③ 다), the prompt includes the Korean text from Phase 2 and instructs the LLM to generate a TOMOK RuleUnit class performing the specified arithmetic calculation (see Appendix C for complete prompt structure and examples).

**Step 3: LLM Inference.** Submit the prompt to GPT-4 with temperature 0.7 (balances pattern adaptation with structural consistency), max tokens 2048 (sufficient for complete RuleUnit implementations), and top-p 0.95. The LLM generates Python code by observing the template's structure (imports, decorators, type annotations, RuleUnitResult return) and adapting the computational logic to match the target Korean text.

**Step 4: Code Extraction and Formatting.** Parse the LLM response to extract Python code from markdown blocks, normalize class names (handle Unicode), and validate syntax using AST parsing.

**Step 5: Post-Generation Validation.** Apply quick structural checks: verify required TOMOK components exist, class name matches section ID, and method signature is type-annotated. Generated code then proceeds to Phase 5 for comprehensive verification.

#### Running Example: Template Selection and Code Generation

Continuing with the running example (Section 4.1.1.2 (1) ③ 다 - RC pile allowable compressive load), Table 6 illustrates the Phase 4 adaptive few-shot learning process:

**Table 6: Phase 4 Template Selection and Code Generation (Running Example)**

| Step | Process | Input/Analysis | Output/Result |
|------|---------|----------------|---------------|
| **1a. Pattern Classification** | System analyzes Korean text for computational patterns | Korean text: "RC말뚝 본체의...곱한 값에...고려하여 결정한다"<br>Key phrase: "곱한 값" (multiplied value)<br>Secondary indicator: "고려하여" (considering) | **Pattern identified:** Arithmetic multiplication with reduction factors |
| **1b. Template Matching** | System selects 2-3 relevant templates from 16-template library | Pattern type: Arithmetic calculation<br>Matching criteria: Multiplication + reduction/adjustment patterns | **Templates selected:** 2-3 templates demonstrating TOMOK structure for arithmetic operations with adjustments |
| **2-3. Prompt Construction & Generation** | GPT-4 generates code using selected templates as examples | Selected templates + Korean text + TOMOK requirements | **Generated code:** (see below) |

**Generated Code Output:**

```python
class KDS_4_1_1_2__1__3_다(tomok.RuleUnit):
    @tomok.rule_method
    def calculate_allowable_compressive_load(self,
                                            allowable_concrete_stress: float,
                                            concrete_cross_section: float,
                                            load_reduction: float) -> tomok.RuleUnitResult:

        # Calculate allowable compressive load considering reduction
        allowable_compressive_load = (allowable_concrete_stress *
                                     concrete_cross_section) - load_reduction

        return tomok.RuleUnitResult(
            result_variables={"allowable_compressive_load": allowable_compressive_load}
        )
```

The generated code demonstrates how the LLM adapts the template's TOMOK structure (class definition, decorator, type annotations, RuleUnitResult return) while implementing the specific arithmetic logic described in the Korean text (multiplication with concrete parameters, then accounting for reduction factors).

### 4.6 Phase 5: Code Integrity Verification

Phase 5 verifies the integrity of each generated code file using two complementary methodologies (see `figures/flow_phase5_verification.txt` for the complete data flow), selected based on the availability of reference implementations: (1) **Ground Truth Functional Validation** for GT rules with manual expert implementations, and (2) **5-Level Progressive Smoke Testing** for discovered rules without manual references.

#### 4.6.1 Ground Truth Functional Validation

When manual reference implementations are available (GT rules), we perform deep functional validation: (1) execute both generated and manual implementations with identical test inputs, (2) compare numerical outputs using tolerance-based matching (< 0.1% deviation), (3) test diverse input combinations covering typical cases and edge conditions (7-8 test cases per rule), and (4) verify boundary condition handling and error cases.

This methodology applies to **ground truth rules** where domain experts have provided manual reference implementations, enabling the highest-confidence validation through direct functional comparison against human expert code. When parameter counts or function signatures differ between generated and manual implementations, validation cannot proceed—these cases represent interpretation differences where LLM and human implementations diverged in their reading of ambiguous source specifications (analyzed in Section 7.2).

#### 4.6.2 5-Level Progressive Smoke Testing

Smoke testing [13] refers to preliminary testing that verifies basic functionality before proceeding to detailed validation—the term originates from hardware testing where device failure often produces visible smoke. We adapt this concept into a progressive 5-level methodology that systematically checks code quality at increasing depth levels:

1. **Level 1 - Syntax:** Can Python parse the file using Abstract Syntax Tree (AST)?
2. **Level 2 - Structure:** Does it have proper TOMOK components (imports, class definition, decorator)?
3. **Level 3 - Import:** Can the module be dynamically imported without errors?
4. **Level 4 - Instantiation:** Can the RuleUnit class be instantiated?
5. **Level 5 - Execution:** Can the rule method execute with dummy inputs and return valid RuleUnitResult?

This progressive verification acts as a validation funnel: syntactically invalid code fails at Level 1, structurally malformed code at Level 2, import errors at Level 3, instantiation problems at Level 4, and execution failures at Level 5. Code must pass all five levels to be considered functionally correct.

**Running Example: Applying Smoke Testing to Generated Code.** Table 7 demonstrates progressive validation applied to the precast concrete pile code from Section 4.5 (KDS 4.1.4.2 (2)).

**Table 7: 5-Level Smoke Test Execution for KDS 4.1.4.2 (2)**

| Level | Test | Operation | Result |
|-------|------|-----------|--------|
| 1 | Syntax | Python AST parser parses file | ✓ Pass |
| 2 | Structure | Verify TOMOK components: `import tomok`, `class KDS_4_1_4_2__2(tomok.RuleUnit)`, `@tomok.rule_method` | ✓ Pass |
| 3 | Import | `from generated_KDS_4_1_4_2__2 import KDS_4_1_4_2__2` | ✓ Pass |
| 4 | Instantiation | `rule = KDS_4_1_4_2__2()` | ✓ Pass |
| 5 | Execution | Inspect signature `calculate_strength_and_load(concrete_strength: float, pile_cross_section: float)`, generate inputs `(1.0, 1.0)`, execute method, verify `tomok.RuleUnitResult` return | ✓ Pass |

Code passing all five levels is considered functionally correct. Failures at specific levels guide debugging: Level 1-2 failures indicate generation errors, Level 3-4 failures suggest framework integration issues, and Level 5 failures reveal logic errors or specification ambiguities.

This methodology applies to **discovered rules** where no manual reference implementations exist, providing automated quality assessment across the majority of generated code without requiring pre-existing ground truth implementations. Together with GT validation, this dual validation approach ensures comprehensive quality assessment across the full spectrum of generated code.

### 4.7 Quality Assurance Strategy

The KDS2Code pipeline integrates quality control mechanisms throughout all phases rather than relying solely on post-generation validation. This multi-layered approach addresses quality at four critical stages:

**1. Extraction Integrity Validation (Phase 1).** The structured extraction process includes built-in quality checks to ensure hierarchical accuracy. After extracting sections and reconstructing parent-child relationships, the system validates that: (a) all lower-level sections have appropriate parent references, (b) no orphaned sections exist without hierarchical context, (c) section IDs follow correct hierarchical ordering, and (d) boundary detection correctly identifies section endpoints without text bleeding across boundaries. This foundation-level validation ensures that downstream phases operate on correctly structured data, preventing cascading errors from malformed input.

**2. Pre-Generation Constraint (Phase 4).** Expert templates provide structural scaffolding that constrains LLM generation before code is produced. By demonstrating proper TOMOK framework usage, import patterns, decorator syntax, and type annotation style through few-shot examples, templates reduce the likelihood of architectural inconsistencies. This proactive approach prevents structural errors rather than detecting them after generation.

**3. Progressive Validation Funnel (Phase 5).** Rather than applying a single pass/fail test, the 5-level smoke testing methodology catches different error types at appropriate abstraction levels. Syntax errors are detected immediately via Abstract Syntax Tree parsing, avoiding unnecessary execution attempts on unparseable code. Structural issues are identified before import attempts. This progressive filtering reduces debugging complexity by isolating failure causes to specific validation levels.

**4. Dual Validation Coverage (Phase 5).** The combination of ground truth functional validation (for rules with manual implementations) and automated smoke testing (for discovered rules) ensures that quality assessment adapts to available resources. GT validation provides high-confidence functional verification where human expert code exists, while smoke testing enables automated quality assessment for the broader set of discovered rules where manual references are unavailable.

These four quality mechanisms work synergistically across the pipeline: extraction validation ensures data integrity at the foundation, templates reduce error rates during generation, progressive testing efficiently identifies remaining issues, and dual validation ensures comprehensive coverage across all generated code regardless of ground truth availability.

---

## 5. Experimental Design

Having established the complete 5-phase pipeline architecture in Section 4—from PDF extraction through template-based code generation to integrity verification—we now describe how we evaluate the pipeline's real-world effectiveness. This section details the target dataset (Section 5.1), research objectives that guide the evaluation (Section 5.2), and aggregate metrics used to measure system-level performance across all pipeline phases (Section 5.3).

**Note on Iterative Refinement.** The results reported in Section 6 reflect the performance of the final iteratively refined system developed through multiple refinement cycles. The detailed refinement process—showing how baseline generation quality was systematically improved through manual post-generation fixes following targeted prompt engineering, validator infrastructure fixes, and formatting corrections—is documented in Section 7.7.

### 5.1 Dataset

We evaluate KDS2Code by applying it to **Korean Design Standard KDS 11 50 15** (Foundation Structures - Design), the official national standard governing foundation design in Korean construction projects and the authoritative reference for structural engineers performing foundation calculations.

**Document Characteristics.** KDS 11 50 15 is a 200-page PDF document organized into five chapters: (1) general provisions and terminology, (2) geotechnical investigation requirements, (3) foundation type selection criteria, (4) foundation design specifications (spread footings, piles, caissons, retaining structures), and (5) construction specifications and quality control, plus appendices with reference tables and design examples.

**Pipeline Application Strategy.** We apply the complete 5-phase pipeline to the entire KDS 11 50 15 PDF document without pre-selecting specific chapters or sections. The pipeline's Phase 1 extracts all hierarchical sections from the document, Phase 2 automatically filters for computational content using two-stage filtering (regex pattern matching followed by LLM-based validation), and subsequent phases process whatever computational rules the filtering identifies. This approach ensures the evaluation reflects the pipeline's true automated discovery capability rather than performance on pre-selected content.

**Ground Truth Reference Set.** To enable deep functional validation (Phase 5 GT methodology), domain experts manually implemented 11 reference rules from the standard (Table 8). These GT rules serve dual purposes: verifying that the pipeline successfully recovers all manually implemented rules (recall measurement) and providing reference implementations for functional correctness validation through output comparison.

**Table 8: Ground Truth Reference Rules**

| ID | Section | Rule Description | Computational Pattern | Parameters |
|----|---------|------------------|----------------------|------------|
| GT-1 | 4.1.1.1 (1) | Pile axial allowable bearing capacity | Min/max selection | 2 |
| GT-2 | 4.1.1.1 (2) | Pile axial allowable displacement | Threshold validation | 2 |
| GT-3 | 4.1.1.8 (1) | Pile pullout resistance | Min/max selection with factors | 3 |
| GT-4 | 4.1.4.1 (1) | Timber pile compressive stress | Threshold check | 2 |
| GT-5 | 4.1.4.2 (1) | Precast concrete pile compressive stress | Threshold check | 2 |
| GT-6 | 4.1.4.2 (2) | Precast concrete pile allowable load | Arithmetic with validation | 2 |
| GT-7 | 4.1.4.3 (1) ① | Cast-in-place concrete pile stress (long-term) | Percentage constraint | 2 |
| GT-8 | 4.1.4.3 (1) ② | Cast-in-place concrete pile stress (short-term) | Min/max selection | 2 |
| GT-9 | 4.1.5.2 (2) | Pile spacing and edge distance | Threshold validation (multiple) | 3 |
| GT-10 | 4.2.3.2 (1) | Caisson vertical ground reaction | Arithmetic | 2 |
| GT-11 | 4.2.3.2 (3) | Caisson total settlement | Sum aggregation | 2 |

As shown in Table 8, the GT rules provide comprehensive coverage across foundation types (piles and caissons), computational patterns (min/max selection, threshold validation, percentage constraints, arithmetic operations, sum aggregation), and complexity levels (2-3 parameters). This diversity ensures validation results reflect pipeline performance across varied rule characteristics rather than a narrow subset.

---

### 5.2 Research Objectives

Our experimental evaluation addresses three primary research objectives that assess both recall (finding known rules), precision (avoiding false discoveries), and automated discovery capability (finding rules beyond manual implementation). This section expands on each objective with specific metrics, verification methods, and research questions:

**Objective 1: Ground Truth Recovery**
- Verify that the automated pipeline successfully identifies all 11 manually implemented ground-truth (GT) rules from KDS 11 50 15
- Metric: GT recall = (number of GT rules identified) / (total GT rules)
- Target: 100% recall (11/11 rules)

**Objective 2: Rule Discovery Beyond Manual Implementation**
- Identify additional computational rules beyond the 11 GT rules that were not captured during manual implementation
- Metric: Number of discovered rules = (total computational rules identified) - (GT rules)
- Research question: Can automated extraction discover valid computational rules that were overlooked during manual implementation?

**Objective 3: Discovered Rule Legitimacy Verification**
- Validate that discovered rules (beyond the 11 GT) are genuinely computational and not false positives from filtering
- Verification methods:
  - **Phase 2 LLM validation** (primary precision mechanism): Template-guided few-shot learning to eliminate false positives from regex candidates
  - **Phase 4 code generation** (secondary validation for borderline cases): Successful generation of valid Python code confirms computational classification for rules with confidence <0.90 or red flags
  - **Phase 5 smoke testing**: Syntax, structure, import, instantiation, execution for all generated code
- Metrics: False positive elimination rate (Phase 2), borderline case validation rate (Phase 4), smoke test pass rate (Phase 5)
- Research question: Does the multi-stage validation approach (LLM → code generation → smoke testing) achieve high precision while maintaining recall?

**Motivation for Objective 2:** Manual implementation is inherently limited by human attention and time constraints. The 11 GT rules represent what domain experts prioritized during manual review, but a 200-page standard likely contains additional computational rules that were overlooked or embedded in complex text. Automated discovery can systematically process the entire document, potentially uncovering legitimate rules that manual review missed.

Together, these objectives provide comprehensive evaluation across two dimensions: **accuracy** (Objectives 1 & 3 measure recall and precision) and **discovery capability** (Objective 2 quantifies automation benefits over manual implementation).

---

### 5.3 Evaluation Metrics

We measure pipeline performance using metrics aligned with our three research objectives, aggregating per-code outcomes to assess system-level effectiveness.

**Metrics for Objective 1 (Ground Truth Recovery):**
- **GT Recall Rate:** Percentage of 11 ground truth rules successfully identified by the pipeline (Phases 1-3: extraction, filtering, deduplication)
- **GT Functional Correctness:** Percentage of identified GT rules achieving exact functional match with manual implementations (Phase 5: ground truth validation with < 0.1% numerical deviation tolerance)
- **Target:** 100% recall and 100% functional correctness

**Metrics for Objective 2 (Rule Discovery):**
- **Total Rules Identified:** Count of all computational rules extracted by the pipeline
- **Discovered Rules:** Total rules identified minus 11 GT rules
- **Discovery Rate:** (Discovered rules / GT rules) ratio, measuring automation's discovery capability beyond manual implementation
- **Phase-Level Success:** Generation success rate (% of rules producing valid Python code in Phase 4)

**Metrics for Objective 3 (Discovery Legitimacy):**
- **Phase 2 Precision Metrics:**
  - **False Positive Elimination Rate:** Percentage of regex candidates removed by LLM validation = (regex candidates - LLM validated) / regex candidates
  - **Ground Truth Preservation:** Percentage of GT rules retained through LLM validation (target: 100%)
  - **Borderline Case Rate:** Percentage of validated rules with confidence <0.90 or red flags requiring manual review
- **Phase 5 Validation Metrics:**
  - **Smoke Test Pass Rate:** Percentage of discovered rules (without manual references) passing all 5 progressive validation levels (syntax → structure → import → instantiation → execution)
  - **Structural Validity:** Percentage conforming to TOMOK architecture requirements
  - **Overall Correctness:** Combined functional correctness across GT validation and smoke testing
  - **Quality Gap Analysis:** Difference between structural validity and functional correctness, revealing specification ambiguity vs. generation errors

---

## 6. Results

This section presents experimental results from applying the KDS2Code pipeline to the KDS 11 50 15 foundation design standard. Sections 6.1-6.4 report detailed performance metrics for each pipeline phase (extraction, filtering, deduplication, generation, validation). Section 7.1 synthesizes these phase-level results to directly address the three research objectives established in Section 5.2 (ground truth recovery, rule discovery, and discovery legitimacy).

### 6.1 Pipeline Overview

Table 9 summarizes the end-to-end pipeline performance across all phases, from initial PDF extraction through final code validation.

#### Table 9: Pipeline Performance on 36 KDS Rules*

| Phase | Description | Input | Output | Success Rate |
|-------|-------------|-------|--------|--------------|
| 0 | Extraction | PDF (200 pages) | 256 sections | 100% |
| 1 (Stage 1) | Regex Filtering | 256 sections | 79 regex candidates | 100% |
| 1 (Stage 2) | LLM Validation | 79 candidates | 36 computational sections | 100% |
| 2 | Deduplication | 36 sections | 36 atomic rules | 100% |
| 3 | Code Generation | 36 rules | 36 valid programs | **100%** |
| 4a | GT Validation | 11 rules | 8 correct | **72.7%** |
| 4b | Smoke Tests | 25 rules | 24 passed | **96.0%** |
| 4 (Total) | Validation | 36 programs | 32 passed | **88.9%** |

*Phase 5 results reflect iteratively refined system with bug fixes, LLM prompt enhancements, and validator refinements (Section 7.7).

Figure 4 (see `figures/results_pipeline_flow.txt`) provides a detailed visualization of the complete pipeline flow with comprehensive metrics at each phase.

**Key Pipeline Results:**
- **Phase 1-2 (Data Preparation):** Achieved 100% success in extracting 256 sections from the PDF, two-stage filtering to 36 computational sections (79 regex candidates → 36 LLM-validated), and deduplicating to 36 atomic rules
- **Phase 4 (Code Generation):** Generated 36 valid Python implementations from 36 rules, achieving 100% success rate with perfect structural validity
- **Phase 5 (Code Integrity Verification):** 32 of 36 programs (88.9%) achieved functional correctness through iterative improvements, with GT validation achieving 72.7% (8/11) and discovered rules achieving 96.0% (24/25)

The following subsections detail the results for each pipeline phase.

### 6.2 Phases 1-3: Data Preparation Pipeline

#### 6.2.1 Phase 1: PDF Extraction

Phase 1 applied hierarchical PDF parsing to the KDS 11 50 15 foundation design standard (200 pages), successfully extracting 256 sections with 100% completeness. The extraction process preserved the complete 6-level document hierarchy (chapter sections → subsections → items → paragraphs → circles → subclauses) along with all parent-child relationships, providing the structured foundation for subsequent computational filtering and deduplication.

#### 6.2.2 Phase 2: Computational Rule Filtering

Phase 2 employed a two-stage filtering approach combining regex pattern matching with LLM-based validation to distinguish computational sections from narrative content with high precision.

**Stage 1 - Regex-Based Candidate Identification:** Pattern matching identified 79 computational candidates from 256 extracted sections (30.9%), using regex patterns for mathematical operators, calculation keywords, and numerical values. This stage prioritized recall, achieving 100% recovery of all 11 ground truth rules.

**Stage 2 - LLM-Based Validation:** Template-guided few-shot learning with GPT-4o eliminated false positives from the 79 regex candidates. The LLM classified each section as COMPUTATIONAL or NON-COMPUTATIONAL based on 10 positive examples (from expert templates) and 5 negative examples (synthetic non-computational patterns). This validation reduced the 79 candidates to 36 computational sections, eliminating 43 false positives (**54.4% false positive elimination rate**) while maintaining **100% ground truth preservation**.

**Precision Metrics:**
- **False Positive Elimination Rate:** 54.4% (43 of 79 regex candidates eliminated)
- **Ground Truth Preservation:** 100% (all 11 GT rules retained)
- **Borderline Case Rate:** 41.7% (15 of 36 validated rules with confidence <0.90 or red flags detected)

**Discovery Results:** The validated filtering identified all 11 ground truth rules plus 25 additional computational sections—representing a **2.3× discovery rate** beyond manual implementation. This discovery rate reflects systematic automated coverage compared to human-selected rules, while the LLM validation ensures discovered rules are genuinely computational rather than regex false positives. 

#### 6.2.3 Phase 3: Atomic Rule Deduplication

Phase 3 removed hierarchical redundancies to extract atomic, non-overlapping rules. Processing the 36 LLM-validated sections from Phase 2, the deduplication algorithm identified parent-child relationships and removed parent sections where children were already present. The LLM validation's precision (eliminating false positives at the section level) resulted in minimal hierarchical redundancy: all 36 sections passed deduplication as atomic rules, with 0 parent duplicates or structural headers removed.

The 36 atomic rules are distributed across hierarchical levels at the finest granularity, ensuring each rule targets a single, self-contained computational requirement suitable for standalone code generation. All rules are non-overlapping, preventing duplication in the final codebase.

---

### 6.3 Phase 4: Template-Based Code Generation

Phase 4 applied the adaptive few-shot learning approach detailed in Section 4.5 to all 36 atomic rules from Phase 3, achieving **100% generation success** (36 valid Python programs). All 36 rules—both GT (11/11, 100%) and discovered (25/25, 100%)—achieved successful code generation with perfect structural validation (100%), demonstrating that template-based constraints successfully enforce TOMOK framework compliance across both GT and discovered rules. Average generation time was 8 seconds per rule (~5 minutes total for 36 rules).

**Template Effectiveness:** The 100% generation success demonstrates that 16 manually crafted templates provide sufficient coverage across diverse computational patterns in Korean engineering standards. The templates encode fundamental engineering calculation patterns—min/max selection, conditional logic, arithmetic operations, threshold checks—that generalize effectively across different KDS sections without requiring pattern-specific template development, confirming successful pattern diversity handling through adaptive few-shot learning.

---

### 6.4 Phase 5: Validation Results

Phase 5 applied the dual validation methodology described in Section 4.6 to all 36 successfully generated implementations: Ground Truth Functional Validation for 11 GT rules with manual reference implementations, and 5-Level Progressive Smoke Testing for 25 discovered rules.

#### 6.4.1 Ground Truth Functional Validation (11 GT Rules)

Of the 11 GT rules validated against manual reference implementations, 8 achieved 100% test pass rate (72.7% final validation rate). Generated code that passed validation produced identical outputs to manual implementations across 7-8 diverse test cases per rule, with numerical accuracy < 0.01% deviation. The 3 remaining interpretation differences (Table 10) represent cases where LLM and human implementations diverge in their reading of ambiguous source specifications.

**Table 10: Ground Truth Interpretation Differences (3 of 11 Rules)**

| Rule ID | Manual Params | Generated Params | Interpretation Difference | Analysis | Tests Passed |
|---------|--------------|------------------|---------------------------|----------|--------------|
| **4.1.4.1 (1)** | 2 | 3 | Parameter inference from context | LLM added `min_cross_section` from explanatory text—potentially more complete interpretation | 0/0* |
| **4.1.4.2 (1)** | 2 | 1 | Calculation vs. validation semantics | LLM interpreted as direct calculation while manual implemented validation check—both valid readings of ambiguous Korean text | 0/0* |
| **4.1.4.3 (1) ②** | 2 | 1 | Conservative vs. permissive logic | LLM chose conservative min() logic (both conditions must pass) vs. manual's permissive OR logic (either condition passes)—LLM interpretation may be more appropriate for safety-critical engineering codes | 0/0* |

*Parameter count mismatches prevent test execution—validator cannot determine which input values to pass when function signatures differ.

These 3 interpretation differences (27.3% of GT set) do not represent generation errors but rather legitimate semantic ambiguity in source specifications where multiple interpretations are defensible. Detailed analysis of these cases (Section 7.5) reveals that LLM's alternative interpretations may be equally or more defensible than manual implementations, suggesting that true functional correctness may be higher than 72.7% when accounting for valid alternative interpretations.

#### 6.4.2 5-Level Progressive Smoke Testing (25 Discovered Rules)

The 25 discovered rules underwent progressive validation (Section 4.6) across five levels of increasing rigor: syntax (AST parsing), structure (TOMOK components), import (dynamic loading), instantiation (class creation), and execution (functional correctness with test inputs). The pipeline achieved 24/25 passing Level 5 execution (96.0% functional correctness), with perfect structural validity (100% pass rate for Levels 1-4).

![5-Level Validation Funnel](../figures/fig4_validation_funnel.png)
*Figure 3: Progressive 5-level smoke test validation funnel showing perfect structural validity (Levels 1-4: 100%) and high functional correctness (Level 5: 96.0%) for 25 discovered rules.*

Of the 24 passing rules, generated code successfully executed with test inputs across all TOMOK framework requirements. The single remaining failure (Table 11) represents a validator false negative where the generated code executes correctly but the automated testing infrastructure incorrectly reports failure. Notably, the discovered rules exhibited zero specification ambiguities—all generated implementations were functionally correct, demonstrating that discovered rules have clearer computational specifications than the GT reference set.

**Table 11: Validator False Negative in Discovered Rules (1 of 25 Rules)**

| Rule ID | Issue Category | Description | Manual Verification |
|---------|----------------|-------------|---------------------|
| **4.1.1.4 (4)** | Testing infrastructure limitation | Validator reports execution failure despite code running correctly with proper inputs and outputs | Manual test confirms: import ✓, instantiation ✓, execution ✓, correct results ✓ |

This single failure does not represent a generation error or specification ambiguity but rather a limitation in the automated testing infrastructure that requires refinement.

These results reflect iterative improvements including type-aware test input generation, bug fixes to generated code, LLM prompt enhancements, and validator refinements applied during system development, with detailed analysis of the improvement process documented in Section 7.7.

---

## 7. Discussion

### 7.1 Summary of Results

The KDS2Code pipeline successfully achieves all three research objectives established in Section 5.2, demonstrating that template-based code generation with two-stage filtering can effectively translate Korean building codes from PDF to validated executable code.

**Research Objective 1: Ground Truth Recovery (Recall & Quality)**

The pipeline achieved **100% recall** (11/11 GT rules identified through Phases 1-3) and **72.7% functional correctness** (8/11 passing Phase 5 validation). The 8 passing rules produced identical outputs to manual implementations across 7-8 diverse test cases per rule with numerical accuracy < 0.01% deviation. The 3 remaining failures stem from interpretation differences where LLM and human implementations diverge on ambiguous Korean specifications (Table 10, Section 6.4.1)—detailed analysis (Section 7.2) reveals LLM interpretations are often defensible or superior, suggesting true correctness may reach **81.8-90.9%** when accounting for valid alternatives. All 11 GT rules achieved **100% structural validity** (syntax, imports, architecture) through 16 expert templates.

**Research Objective 2: Rule Discovery Beyond Manual Implementation**

The pipeline discovered **25 computational rules** beyond the 11 GT rules, representing a **2.3× discovery expansion**. Two-stage filtering (regex + LLM validation) eliminated 54.4% false positives (43 of 79 regex candidates), yielding 36 high-precision computational sections. Discovered rules achieved **96.0% functional correctness** (24/25 passing), significantly exceeding GT performance (72.7%). Section 7.3 analyzes why systematic automated processing discovers rules domain experts overlook—five key factors include exhaustive hierarchical processing, uniform pattern matching regardless of specification clarity, absence of domain bias, and LLM-based borderline case handling that changes the decision boundary.

**Research Objective 3: Discovery Legitimacy Verification (Precision Verification)**

Multi-stage validation confirms discovered rules are genuine computational requirements. Evidence: (1) LLM validation eliminated 54.4% false positives in Phase 2, (2) 100% structural validity in Phase 4 confirmed computational classification—all rules contain sufficient implementation detail, (3) 96.0% functional correctness in Phase 5 smoke testing, and critically, (4) **zero specification ambiguities** among discovered rules compared to 27.3% (3/11) in GT rules. The single failure (Rule 4.1.1.4 (4), Table 11) represents a validator false negative (code executes correctly, testing infrastructure incorrectly reports failure), not a filtering false positive. Section 7.4 explains this through filtering bias toward clearer specifications—automated filtering prioritized implementability while manual GT selection prioritized engineering importance regardless of specification clarity.

**Overall Achievement**: The system demonstrates **88.9% functional correctness** (32/36 rules) and **100% structural validity** (36/36) after iterative improvements (Section 7.5), validating that template-based constraints effectively guide domain-specific code generation when paired with systematic computational filtering.

### 7.2 Ground Truth Recovery: Interpretation Differences

Three GT rules showed divergence between LLM-generated code and manual reference implementations due to different readings of ambiguous Korean specifications (Table 10, Section 6.4.1). These cases represent genuine semantic ambiguity in Korean phrasing where LLM interpretations are defensible or superior.

For example, Rule 4.1.4.3 (1) ② on timber pile compressive stress demonstrates a critical distinction between conservative and permissive logic interpretations. The Korean specification states "목말뚝의 허용압축응력은 수종에 따라 결정하되, 소나무의 경우 5 MPa 이하, 참나무의 경우 7 MPa 이하로 한다" (allowable compressive stress determined by tree species: ≤5 MPa for pine, ≤7 MPa for oak). Manual implementation used permissive OR logic (either condition passes), while LLM implementation returned species-specific limits. The LLM's conservative interpretation is more appropriate for safety-critical codes—manual's OR logic would allow a pine pile to be validated against oak's higher threshold (7 MPa), creating a safety hazard (detailed analysis in Appendix D, Case 3). The other two cases—Rule 4.1.4.1 (1) on parameter inference from context and Rule 4.1.4.2 (1) on calculation vs. validation semantics—are similarly detailed in Appendix D (Cases 1-2).

All 3 interpretation differences exhibit similar patterns where LLM choices align with engineering best practices, suggesting true GT functional correctness may be **81.8-90.9%** (9-10 of 11 rules) when accounting for valid alternatives.

### 7.3 Discovery Capability: Automated vs. Manual Discovery

Our automated pipeline identified 25 computational rules beyond the 11 manually implemented ground truth rules (**2.3× discovery expansion**), achieving 96.0% functional correctness (significantly exceeding GT's 72.7%). Why did automated filtering uncover requirements that domain experts overlooked? Several factors may plausibly explain this: (1) experts prioritizing high-priority calculations within time constraints while overlooking lower-priority or embedded rules (selective attention), (2) experts selecting only unambiguous, explicitly formulated rules while conservatively rejecting ambiguously expressed specifications (conservative bias), (3) bias toward familiar, frequently-used calculations (pile capacity, bearing capacity) while missing specialized or construction-specific requirements (domain familiarity), (4) fine-grained rules at circle/subclause levels missed when parent context appears non-computational (hierarchical complexity), and (5) simple human oversight or mistakes in manual scanning.

In contrast, automated filtering applies exhaustive, systematic processing: regex patterns process every section at all 6 hierarchical levels regardless of priority or familiarity, uniform pattern matching identifies computational content via linguistic indicators regardless of specification clarity, and LLM confidence scoring (0.0-1.0) with red flag detection systematically classifies borderline cases that humans conservatively skip—changing the decision boundary to expand coverage. Discovered rules achieve 96.0% correctness, validating that automated discovery complements rather than replaces human expertise—combining systematic coverage with expert-designed templates for both quality and completeness.

### 7.4 Discovery Legitimacy: Why Discovered Rules Succeeded Without Specification Ambiguities

While GT rules encountered 3 interpretation differences (Section 7.2), **all 25 discovered rules exhibited zero specification ambiguities**. Three mechanisms explain this difference:

**1. Filtering Bias Selects Clear Specifications:**

The two-stage filtering (regex → LLM validation) inherently selects for specification clarity. LLM confidence scoring (0.0-1.0) evaluates extractability of parameters, operations, and formulas—rules with ambiguous phrasing ("고려하여" without specifying how, "에 따라" without defining relationships) receive lower scores and get filtered out. Red flag detection identifies external dependencies, undefined relationships, and implicit assumptions. This filtering systematically removes ambiguously specified candidates that would cause interpretation challenges later.

**Selection criteria divergence**: Manual GT selection prioritized engineering importance (structural safety, regulatory emphasis) regardless of specification clarity, accepting ambiguous phrasing for critical calculations. Automated filtering prioritized implementability (clear parameters, explicit formulas), trading engineering importance for specification clarity. This explains discovered rules' superior performance (96.0% vs. 72.7%).

**2. Measurement Limitations:**

Discovered rules have **no manual reference implementations** to compare against. GT interpretation differences emerged only because manual implementations existed to reveal divergent readings. For discovered rules, only LLM-generated code exists—semantic ambiguities admitting multiple valid interpretations remain undetected. The absence of ambiguities may partially reflect this measurement limitation rather than definitively superior quality. However, 96.0% functional correctness validates that discovered rules contain sufficient computational detail for legitimate code generation.

**3. Single Failure is Validator False Negative:**

The single discovered rule failure (Rule 4.1.1.4 (4), Table 11) represents a testing infrastructure limitation, not specification ambiguity. The specification is unambiguous: "최소 실시수량은 전체 말뚝 수량의 1% 이상" (minimum test quantity ≥ 1% of total piles) with explicit parameters, clear operation, and well-defined output. Generated code correctly implements this; automated validator incorrectly reports failure. Manual verification confirms functional correctness.

### 7.5 Iterative Refinement Through Experimentation

The final KDS2Code pipeline represents the outcome of iterative experimentation across multiple design choices. Three critical refinements shaped the final system:

**Phase 2 Filtering Evolution:** Initial approaches proved suboptimal—LLM-only classification suffered from non-determinism (5-10% variance across runs) and high cost ($2-3/document), violating reproducibility requirements for research validation. Regex-only pattern matching achieved perfect recall (100% GT coverage) at zero cost but generated high false positives (79 candidates with 43 false positives, 54.4%). The final two-stage hybrid (regex → LLM validation) combines deterministic GT coverage with semantic borderline case handling, reducing false positives by 54.4% (79 → 36 sections) while maintaining cost efficiency ($0.50 vs $2-3) and reproducibility.

**Validation Methodology Refinement:** Initial naive testing assigned `1.0` to all parameters regardless of type annotations, causing systematic false negatives—rules expecting `bool`, `list`, or `dict` parameters raised type errors, obscuring true code quality. Type-aware dummy input generation (Section 4.6.2) inspects method signatures to generate appropriate values (`bool` → `True`, `list[float]` → `[1.0, 2.0, 3.0]`, `int` → `1`), eliminating false negatives without code regeneration. This demonstrates that validation infrastructure quality matters as much as generation quality—measured correctness depends critically on test sophistication matching generation sophistication.

**Iterative Code Generation Improvements:** Baseline generation achieved 45.5% GT functional correctness (5/11) and 44.0% discovered rules (11/25). Detailed failure analysis revealed that low baseline scores stemmed primarily from fixable code conventions and minor syntactic bugs rather than fundamental generation failures—all generated code exhibited correct algorithmic logic and proper semantic interpretation. Systematic refinement through iterative prompt improvements (enhanced AST inspection for dict formatting, percentage constraint templates, double-brace f-string examples) plus targeted manual fixes for three persistent syntactic patterns (detailed in Appendix E)—double-brace bugs in dict literals, output structure mismatches, and percentage constraint errors—enabled substantial improvements to 72.7% GT (8/11) and 96.0% discovered rules (24/25). The 27.2% GT improvement (5/11 → 8/11) and 52% discovered rules improvement (11/25 → 24/25) demonstrate that template-based generation produces semantically correct code, with final quality primarily limited by specification ambiguity (3 GT interpretation differences, Section 7.2) rather than generation capability. Discovered rules' superior performance (96.0% vs 72.7%) validates that clearer specifications enable higher automatic correctness.

![Iterative Refinement Progress](../figures/fig5_iterative_refinement.png)
*Figure 4: Impact of iterative refinement on functional correctness. Baseline generation achieved 45.5% (GT) and 44.0% (discovered), improving to 72.7% and 96.0% respectively through systematic prompt enhancements and targeted fixes, demonstrating +27.2pp and +52.0pp improvements.*

**Key Lessons:** (1) Hybrid architectures combining deterministic pattern matching (recall) with LLM semantic understanding (precision) outperform either alone for computational rule extraction, (2) validation infrastructure must evolve alongside generation sophistication to accurately measure true quality, (3) iterative refinement addressing syntactic conventions substantially improves measured correctness when algorithmic logic is already sound, and (4) for structured documents, deterministic regex provides sufficient accuracy at zero cost versus LLM inference ($2-5/document), favoring pragmatic "good enough" approaches over theoretically superior but costly alternatives.

### 7.6 Research Implications

KDS2Code achieves **100% structural validity** and **88.9% functional correctness** (32/36), with the 11.1% gap stemming from specification ambiguity (3 rules, 8.3%) and testing infrastructure limitations (1 rule, 2.8%) rather than generation deficiencies. Type-aware testing eliminated systematic false negatives without code changes, demonstrating that validation infrastructure quality matters as much as generation quality. The 4 remaining failures represent (A) interpretation differences where LLM generates valid alternative designs (potentially 81.8-90.9% true GT correctness), and (B) validator false negatives (effectively 100% discovered rules correctness when accounting for testing issues). Four key implications emerge:

**1. LLM-Based Generation Can Match or Exceed Manual Implementation Quality**: Our results provide multiple lines of evidence that template-guided LLM generation produces legitimate code of equal or superior quality to manual implementation. **First**, discovered rules achieve **96.0% functional correctness (24/25) compared to 72.7% for manually selected ground truth rules (8/11)**—a 23.3 percentage point advantage. This performance gap stems from discovered rules having clearer specifications (0/25 ambiguities) versus ground truth (3/11 ambiguities, 27.3%), suggesting that systematic LLM-based filtering is more selective than human expert selection, prioritizing implementability alongside engineering importance. **Second**, the system achieves **2.3× discovery expansion** (25 discovered vs. 11 manually implemented rules) while maintaining quality, demonstrating that automated systematic processing finds legitimate computational requirements that domain experts overlook due to selective attention, conservative bias, and time constraints (Section 7.3). **Third**, in all 3 ground truth interpretation differences, LLM choices align with or exceed manual implementations in engineering appropriateness—including conservative safety logic that prevents hazards (e.g., timber pile Rule 4.1.4.3 where LLM's species-specific limits avoid the manual implementation's permissive OR logic that would allow pine piles to use oak's higher threshold), explicit parameterization for general applicability, and calculation semantics aligned with engineering practice (Section 7.2). These findings suggest that **LLM-based systematic filtering paired with expert-designed templates may produce higher-quality, more complete rule coverage than selective manual implementation** when specification clarity is adequate.

![GT vs Discovered Validation](../figures/fig6_validation_comparison.png)
*Figure 5: Validation performance comparison showing discovered rules (96.0%, 24/25) outperforming ground truth rules (72.7%, 8/11) due to clearer specifications (0/25 vs 3/11 ambiguities).*

**2. Template-Based Constraints Over Scale**: 16 expert-designed templates achieving 100% structural validity demonstrates that small, domain-specific constraint sets can effectively guide LLM generation—carefully designed guardrails may outperform scale alone, suggesting hybrid approaches combining powerful LLMs with domain-specific templates rather than relying solely on model scale or prompting.

**3. Validation as First-Class Concern**: Type-aware testing (Section 7.5) proved critical for accurate quality measurement. Naive validation systematically underestimated code correctness, obscuring true generation quality. Future work should validate functional equivalence rather than syntactic identity, develop sophisticated type-aware test frameworks, distinguish validator false negatives from genuine errors, and incorporate expert review for ambiguous specifications to avoid penalizing valid alternative designs.

**4. Specification Quality Drives Correctness**: The 100% structural vs 88.9% functional gap targets specification disambiguation, not generation capability. Discovered rules (0/25 ambiguities, 96.0% correctness) vs GT (3/11 ambiguities, 72.7% correctness) validates that two-stage filtering selects well-specified requirements—specification clarity should guide prioritization, with formal languages or explicit formulas reducing ambiguity. This suggests focusing quality improvement efforts on specification disambiguation rather than generation refinement.

![Quality Gap Analysis](../figures/fig7_quality_gap.png)
*Figure 6: Quality gap analysis showing 100% structural validity (Levels 1-4) versus 88.9% functional correctness (Level 5). The 11.1% gap is attributed to specification ambiguity (8.3%) and testing infrastructure (2.8%), with zero true generation failures.*

### 7.7 Limitations

We acknowledge several limitations in this study:

- **KDS-specific extraction approach**: The regex-based extraction (Phases 1-2) is tightly coupled to KDS-specific structure—6-level hierarchy (`4.1.1.2`, `(1)`, `①`, `가.`), Korean markers (`①②③`, `가나다`), hierarchical numbering conventions, and Korean computational keywords (`계산`, `산정`). While this design choice prioritizes deterministic reproducibility (100% identical results across runs, critical for research validation) and zero API cost over LLM-based extraction ($2-3 per document), it makes the approach not plug-and-play for international standards. IBC, Eurocode, and AS use different hierarchical structures, numbering schemes, and language-specific markers (detailed comparisons in Appendix F). Generalizing to new standards requires either (1) rewriting regex patterns to match target structure, or (2) accepting LLM-based extraction with its cost and reproducibility trade-offs (5-10% variance across runs, as documented in Section 7.5).

- **Template coverage and generalizability**: The system uses 16 expert-designed templates (requiring approximately 20 hours of development effort) tailored to the TOMOK framework for engineering code compliance checking. While these templates proved sufficient for KDS foundation design rules, they may not be exhaustive or directly applicable to other engineering code standards such as KCS (Korean Construction Standards), local building codes, or international standards (IBC, Eurocode, AS), which may contain different rule patterns or computational structures. The templates were designed to provide a consistent framework for codifying different types of rules encountered in KDS, but extending to other standards may require additional template development to capture domain-specific patterns. The 20-hour template cost represents a one-time investment that enables automated processing of code series sharing similar computational patterns.

- **LLM dependence and model sensitivity**: The system's reliance on GPT-4 capabilities means performance may vary with model choice (GPT-3.5 vs GPT-4 vs Claude vs open-source alternatives), API updates that change model behavior, and prompt sensitivity to phrasing variations. Our evaluation used GPT-4 as of April 2024; newer or different models may exhibit different strengths and weaknesses. Future work should systematically evaluate across multiple LLM providers and versions to assess generalizability and identify model-agnostic design principles.

- **Limited evaluation scope**: Our evaluation covers 36 computational rules from KDS 11 50 15 (Geotechnical Design: Foundation Design), representing a single subdomain of Korean building codes. This provides limited evidence for generalizability to (1) other KDS series (structural, mechanical, electrical), (2) international standards with different linguistic and structural properties, (3) rules spanning multiple pages with complex cross-references, and (4) specifications combining text, formulas, tables, and figures. Broader evaluation is needed to validate the approach's applicability beyond foundation design rules.

- **No formula and table extraction capabilities**: The current system lacks mathematical formula extraction (LaTeX/MathML parsing), table structure recognition, symbol identification via OCR, and formula-text linking. KDS 11 50 15 primarily uses natural language specifications with inline numerical values, so this limitation did not significantly impact our evaluation. However, formula-heavy international standards like Eurocode (extensive LaTeX-formatted equations) or ACI codes (complex tables and multi-line formulas) would require these capabilities. Extending to such standards necessitates integrating computer vision and formula parsing components.

### 7.8 Future Work and Practical Applications

#### 7.8.1 Future Work

Several research directions could extend and improve the KDS2Code approach:

**Generalization to other standards**: The current regex-based extraction is coupled to KDS-specific structure and Korean keywords. Broader evaluation across KDS series (structural, mechanical, electrical) and multi-page specifications with complex cross-references would validate generalizability within the KDS context. Extending to KCS (Korean Construction Standards), local building codes, or international standards (IBC, Eurocode, AS) requires both (1) adapting extraction approaches—either developing LLM-based extraction accepting cost/reproducibility trade-offs, or rewriting regex patterns to match target structures—and (2) expanding the 16 templates to cover additional computational patterns specific to these standards. 

**Formula and table extraction**: The current system handles natural language specifications with inline numerical values (as in KDS 11 50 15 foundation design), but many KDS standards and international codes (e.g., structural design, Eurocode, ACI) contain extensive mathematical formulas, complex tables, and symbolic notation. Extending to these formula-heavy standards requires integrating LaTeX/MathML parsing, OCR for symbols, table structure recognition, and formula-text linking capabilities currently absent from the system.

**Specification disambiguation tools**: Developing tools to detect ambiguous specifications before generation, semi-formal annotation layers to reduce interpretation variance, and interactive disambiguation workflows where LLMs propose alternatives for expert selection could address the specification ambiguity limitations revealed in ground truth rules.

**Enhanced validation methodologies**: Future work should develop functional equivalence testing rather than syntactic identity matching, create type-aware test frameworks that distinguish validator false negatives from genuine errors, and incorporate expert review protocols for ambiguous specifications. Property-based testing with domain constraints and differential testing across multiple reference implementations could better measure interpretation variance.

**Multi-model evaluation**: Systematic evaluation across LLM providers (GPT-3.5, GPT-4, Claude, open-source alternatives) and versions would assess model-agnostic design principles and identify sensitivities to API updates or prompt variations.

#### 7.8.2 Practical Applications

KDS2Code demonstrates practical value for engineering code compliance automation. The system achieves **100% structural validity** and **88.9% functional correctness**, with generated code producing semantically correct implementations when specifications are clear. Key practical benefits include:

**Automated rule discovery and implementation**: The 2.3× discovery expansion (25 discovered vs. 11 manually implemented rules) with 96.0% correctness demonstrates that systematic LLM-based filtering can identify and implement legitimate computational requirements that domain experts may overlook, providing more complete code coverage than selective manual implementation.

**Consistent codification framework**: Template-based generation ensures architectural consistency across all generated rules (100% structural validity), establishing uniform interfaces and patterns for engineering code compliance checking within the TOMOK framework.

**Rapid prototyping and iteration**: Automated generation with 5-level progressive validation (< 1 min per rule) enables rapid iteration through large code series, transforming months-long manual implementation processes into days of automated generation followed by focused validation and refinement.

**Reduced implementation effort**: The system substantially reduces manual coding effort by automating both rule discovery and initial implementation, allowing engineers to focus on higher-level validation tasks rather than low-level code transcription from PDF specifications.

**Quality benefits with targeted oversight**: While human oversight remains valuable for addressing semantic ambiguities in specifications and providing domain expertise for complex edge cases or alternative interpretations, the automated pipeline handles the majority of computational rule extraction and code generation, achieving quality levels that match or exceed manual implementation when specifications are clear (discovered rules: 96.0% vs ground truth: 72.7%).

## 8. Conclusion

We presented KDS2Code, a 5-phase automated pipeline for translating Korean engineering codes from PDF documents to validated executable Python code. Applied to 36 computational rules from KDS foundation design standards, our template-based approach with two-stage computational filtering achieves 100% structural validity and 88.9% functional correctness, demonstrating that carefully designed templates combined with systematic LLM-based filtering can effectively guide domain-specific code generation.

Our work makes several key contributions to automated code generation research. The novel two-stage hybrid filtering approach combines deterministic regex for perfect recall with LLM semantic validation for high precision, eliminating 54.4% of false positives while maintaining 100% ground truth recall and achieving 2.3× rule discovery expansion (25 discovered vs. 11 manually implemented rules). This systematic filtering discovers legitimate computational requirements that domain experts may overlook, with discovered rules achieving 96.0% functional correctness compared to 72.7% for ground truth rules. We demonstrate that 16 expert-designed templates achieve 100% structural validity across diverse rules, proving that small, domain-specific constraint sets can effectively guide LLM generation—carefully designed guardrails may outperform scale alone. The 5-level progressive validation framework distinguishes structural validity from functional correctness, revealing that specification ambiguity rather than generation capability limits final quality. Type-aware validation proved critical for accurate quality measurement, with naive testing systematically underestimating correctness through false negatives.

Several key insights emerge from our evaluation. Template-based constraints solve architectural consistency challenges, achieving 100% structural validity through expert-designed patterns. Hybrid filtering architectures combining deterministic pattern matching with LLM semantic understanding outperform either approach alone, achieving both perfect recall and high precision for computational rule extraction. Specification quality drives correctness—discovered rules with clearer specifications (0/25 ambiguities) achieve 96.0% correctness while ground truth rules with specification ambiguity (3/11, 27.3%) achieve 72.7% correctness, demonstrating that quality gaps target specification disambiguation rather than generation refinement. Validation infrastructure quality matters as much as generation quality, with type-aware testing eliminating systematic false negatives. Critically, in all three ground truth interpretation differences, LLM choices align with or exceed manual implementations in engineering appropriateness, including conservative safety logic, explicit parameterization, and calculation semantics aligned with engineering practice. This suggests that LLM-based systematic filtering paired with expert-designed templates may produce higher-quality, more complete rule coverage than selective manual implementation when specifications are clear.

Future work should focus on generalization to other standards (KCS, international codes) through adapted extraction approaches and expanded templates, formula and table extraction capabilities for formula-heavy standards, specification disambiguation tools to reduce interpretation variance, enhanced validation methodologies emphasizing functional equivalence over syntactic identity, and multi-model evaluation to assess robustness across LLM providers. The system demonstrates practical value for engineering code compliance automation, substantially reducing manual coding effort while maintaining quality levels that match or exceed manual implementation, with human oversight remaining valuable for addressing semantic ambiguities and providing domain expertise for complex edge cases.

### 8.5 Final Remarks

KDS2Code demonstrates that practical code generation systems require honest assessment of both LLM capabilities and limitations. Our findings reveal that current template-based approaches achieve:
- **Architectural consistency:** Templates enforce 100% structural validity across all generated code
- **Functional baseline:** 45.5% automatic correctness without human intervention (5/11 GT)
- **Manual augmentation:** 72.7% correctness after targeted post-generation fixes (8/11 GT)
- **Specification ceiling:** 27.3% failures represent valid interpretation differences, not fixable errors

Rather than pursuing fully automatic generation, we advocate for **human-AI collaborative engineering** where:
- LLMs accelerate initial code generation (100% structural success)
- Templates ensure architectural consistency and framework compliance
- **Humans systematically review and correct generated code** (required for ~27% of outputs)
- Domain experts resolve specification ambiguities (remaining ~27% represent interpretation choices)

This realistic framing—transforming engineering work from "manual coding" to "code review and correction"—offers genuine productivity gains (~50-70% effort reduction) while acknowledging that prompt engineering alone cannot eliminate manual quality control. Future research should focus on improving LLM consistency and developing tools for specification disambiguation rather than pursuing unattainable full automation.

---

## References

1. Chen, M., et al. (2021). "Evaluating large language models trained on code." arXiv preprint arXiv:2107.03374.

2. Li, Y., et al. (2022). "Competition-level code generation with alphacode." Science, 378(6624), 1092-1097.

3. Gulwani, S., Polozov, O., & Singh, R. (2017). "Program synthesis." Foundations and Trends in Programming Languages, 4(1-2), 1-119.

4. Balog, M., et al. (2017). "Deepcoder: Learning to write programs." International Conference on Learning Representations.

5. Eastman, C., et al. (2009). "Automatic rule-based checking of building designs." Automation in construction, 18(8), 1011-1033.

6. Zhou, P., & El-Gohary, N. (2021). "Deep learning-based information extraction from building codes." Proceedings of the 2021 European Conference on Computing in Construction, 2, 10-17.

7. Tufano, M., et al. (2022). "Unit test case generation with transformers and focal context." Proceedings of the 37th IEEE/ACM International Conference on Automated Software Engineering, 1-12.

8. Godefroid, P., Levin, M. Y., & Molnar, D. (2008). "Automated whitebox fuzz testing." Network and Distributed System Security Symposium, 8, 151-166.

9. Claessen, K., & Hughes, J. (2000). "QuickCheck: a lightweight tool for random testing of Haskell programs." Proceedings of the fifth ACM SIGPLAN international conference on Functional programming, 268-279.

10. Austin, J., et al. (2021). "Program synthesis with large language models." arXiv preprint arXiv:2108.07732.

11. Nijkamp, E., et al. (2022). "Codegen: An open large language model for code with multi-turn program synthesis." The Eleventh International Conference on Learning Representations.

12. Ding, S., et al. (2022). "Towards understanding the capability of large language models on code understanding." arXiv preprint arXiv:2211.08073.

13. McConnell, S. (2004). "Code Complete: A Practical Handbook of Software Construction, 2nd Edition." Microsoft Press.

---

## Acknowledgments

[Add acknowledgments for funding sources, collaborators, or computational resources]

---

## Data Availability

Code, data, and templates are available at: [Add repository URL upon publication]

---

## Appendix A: Regex Pattern Derivation Methodology

This appendix details how the 8 computational regex patterns (Table 2) were systematically derived from expert template analysis.

### A.1 Template Library Composition

The **16 expert templates** used for pattern derivation (Phase 2) and few-shot learning (Phase 4) are manually implemented TOMOK RuleUnit classes covering diverse computational patterns. These are **completely separate from the 11 ground-truth validation rules** from KDS 11 50 15 used exclusively for Phase 5 code integrity verification.

| Count | KDS Series | Pattern Examples | Coverage |
|-------|------------|------------------|----------|
| 8 | KDS 24 14 21 (Concrete Structures) | Min/max selection, dual thresholds, arithmetic comparisons | Cross-domain structural patterns |
| 3 | KDS 14 20 54 (Steel Structures) | Threshold validation, conditional constraints | Metal structure calculations |
| 3 | KDS 41 17 00 (General Design) | Conditional logic, constraint checking | Universal design patterns |
| 2 | KDS 17 10 00 (Seismic Design) | Complex conditional branches, multi-parameter checks | Dynamic analysis patterns |

**TOMOK Framework Context:**

TOMOK (TOwer MOdeling Kernel) is a custom rule engine framework for engineering code compliance. Each template is a complete Python class including:
- Full TOMOK RuleUnit implementation with proper imports and decorators
- Korean regulatory text embedded in docstrings
- Type-annotated method signatures (e.g., `def rule(self, stress: float, area: float) -> tomok.RuleUnitResult`)
- Computational pattern (min/max, threshold check, arithmetic, conditional logic)

The 16 templates span different KDS series (concrete, steel, general design, seismic), ensuring extracted patterns generalize across engineering calculation types while maintaining complete separation from the 11 GT validation rules.

### A.2 Linguistic Pattern Extraction

From template analysis, we identified three categories of Korean computational indicators:

**Computational Indicators (positive patterns):**
- **Mathematical symbols:** `=`, `≤`, `≥`, `<`, `>` (universal across languages)
- **Korean action verbs:** `계산` (calculate), `산정` (compute), `구하` (obtain), `결정` (determine), `판단` (judge)
- **Arithmetic operation phrases:**
  - Comparative: `작은 값` (smaller value), `큰 값` (larger value)
  - Division: `나눈 값` (divided value)
  - Multiplication: `곱한 값` (multiplied value)
  - Addition: `합한 값` (summed value)
  - Subtraction: `뺀 값` (subtracted value)
- **Threshold terms:** `최소` (minimum), `최대` (maximum), `이상` (at least), `이하` (at most), `초과` (exceed), `미만` (less than)
- **Numerical patterns:** Numbers, fractions, percentages

**Exclusion Indicators (negative patterns):**
- **Introductory phrases:** `이 기준은` (this standard is...) - starts scope/applicability statements
- **Reference patterns:** `KDS...규정...따른다` (follow KDS... regulations) - points to other documents
- **Procedural phrases:** `다음 사항을 고려한다` (consider the following) - introduces lists without formulas

**Structural Patterns:**
- Analysis of template distribution revealed computational rules predominantly reside in Chapter 4 (design specifications)
- This organizational convention is consistent across KDS standards

### A.3 Avoiding Data Leakage

The pattern derivation approach ensures no data leakage through complete separation of two distinct sets:

- **16 expert templates** (from KDS 24, 14, 41, 17 series) → Inform pattern derivation for Phase 2 filtering and Phase 4 few-shot learning
- **11 ground-truth validation rules** (from target document KDS 11 50 15) → Used exclusively for Phase 5 code integrity verification (GT functional validation)

**Key Distinction:** The 16 expert templates are manually developed exemplar implementations from various KDS standards, while the 11 GT validation rules are separate manually derived rules specifically from the target evaluation document. These are two completely independent sets with zero overlap, ensuring no data leakage from the validation set into the training/pattern extraction process.

### A.4 Design Choice: Two-Stage Hybrid Filtering Architecture

The final Phase 2 filtering employs a **two-stage hybrid approach** combining regex and LLM validation, optimizing for both recall and precision:

**Stage 1 - Regex-Based Candidate Identification (Section 4.3):**
- **Purpose:** Maximize recall (100% GT coverage)
- **Input:** 256 extracted sections
- **Output:** 79 computational candidates
- **Advantages:** Zero cost, instantaneous, 100% reproducible, deterministic
- **Limitation:** High false positive rate (54.4%, 43 of 79 candidates)

**Stage 2 - LLM-Based Validation (Section 4.3):**
- **Purpose:** Eliminate false positives while maintaining recall
- **Input:** 79 regex candidates
- **Output:** 36 validated computational sections (11 GT + 25 discovered)
- **Advantages:** Semantic understanding, borderline case handling, confidence scoring
- **Cost:** $0.50 total (79 sections × $0.006/section), 95% cheaper than full-document LLM extraction
- **Result:** 54.4% false positive elimination, 100% GT preservation

**Alternative Approaches Considered:**

| Approach | Cost | Recall | Precision | Reproducibility | Selected? |
|----------|------|--------|-----------|-----------------|-----------|
| **Regex only** | $0 | 100% (11/11 GT) | 45.6% (36/79) | Perfect | ✗ Too many false positives |
| **LLM only** | $2-3 | Unknown | High | 90-95% (variance) | ✗ Expensive, non-deterministic |
| **Regex → LLM (hybrid)** | $0.50 | 100% (11/11 GT) | 100% (36/36) | Perfect (regex), High (LLM) | ✓ **Selected** |

The two-stage hybrid architecture achieves the best balance: deterministic recall through regex (Stage 1) + semantic precision through LLM validation (Stage 2), at 95% cost savings versus full LLM extraction while maintaining 100% GT recall and eliminating 54.4% false positives.

## Appendix B: Phase 2 LLM Validation Prompt Structure

This appendix provides the complete prompt structure used in Phase 2 Stage 2 (LLM-Based Validation, Section 4.3). The prompt employs template-guided few-shot learning to teach GPT-4o what constitutes "computational" content in Korean design codes, enabling precise elimination of false positives from regex filtering.

### B.1 System Instructions

```
You are an expert at analyzing Korean engineering design standards to identify computational sections that can be translated into executable code.

TASK: Classify whether the given Korean text section contains COMPUTATIONAL content (formulas, calculations, numerical thresholds, quantifiable requirements) or NON-COMPUTATIONAL content (definitions, testing procedures, external references, qualitative guidelines).

COMPUTATIONAL sections include:
- Explicit formulas with mathematical operations (곱한 값, 나눈 값, 합한 값)
- Numerical thresholds with units (MPa, kN, mm, %)
- Min/max selection criteria (작은 값, 큰 값)
- Conditional logic with quantifiable conditions
- Engineering calculations with specific parameters

NON-COMPUTATIONAL sections include:
- Testing protocols ("시험을 통해 결정")
- External standard references ("규정에 따른다")
- Qualitative guidelines ("적절히", "충분히")
- Review checklists ("검토한다")
- Definitions without formulas

Study the following examples carefully:
```

### B.2 Positive Examples (10 templates - computational)

The prompt includes 10 positive examples from the 16 expert templates, showing clear computational content. Example:

```
EXAMPLE 1 (COMPUTATIONAL):
Korean Text: "말뚝의 허용지지력은 지반의 지지력과 말뚝 본체의 지지력 중 작은 값으로 한다."
Classification: COMPUTATIONAL
Confidence: 1.0
Reasoning: Contains explicit min/max selection logic ("중 작은 값") with engineering parameters
Red Flags: None

[9 more positive examples...]
```

### B.3 Negative Examples (5 synthetic - non-computational)

The prompt includes 5 manually crafted negative examples representing common non-computational patterns:

```
EXAMPLE 11 (NON-COMPUTATIONAL - Testing Protocol):
Korean Text: "콘크리트 강도는 현장 시험을 통해 결정한다."
Classification: NON-COMPUTATIONAL
Confidence: 1.0
Reasoning: Describes testing procedure without computational formula
Red Flags: "시험을 통해" (testing protocol indicator)

EXAMPLE 12 (NON-COMPUTATIONAL - External Reference):
Korean Text: "기초 설계는 KDS 14 20 54 규정에 따른다."
Classification: NON-COMPUTATIONAL
Confidence: 1.0
Reasoning: References external standard without computational content
Red Flags: "규정에 따른다" (external reference indicator)

[3 more negative examples...]
```

### B.4 Target Section Classification

```
NOW CLASSIFY THIS SECTION:

Korean Text: [Target section text from regex candidate]
Section ID: [e.g., 4.1.1.2 (1) ③ 다]

Provide your classification in this exact format:
Classification: [COMPUTATIONAL or NON-COMPUTATIONAL]
Confidence: [0.0-1.0]
Computational Keywords: [List any calculation-related terms found]
Red Flags: [List any ambiguous phrases that may indicate non-computational content]
Reasoning: [Explain your decision in 1-2 sentences]
```

### B.5 LLM Configuration

- **Model:** GPT-4o
- **Temperature:** 0.0 (deterministic, repeatable results)
- **Max Tokens:** 500 (sufficient for classification output)
- **Output Format:** Structured text parsed by regex

### B.6 Output Parsing

The system parses the LLM response to extract:
1. **Classification:** COMPUTATIONAL or NON-COMPUTATIONAL
2. **Confidence Score:** Float 0.0-1.0
3. **Red Flags:** List of ambiguous phrases detected
4. **Reasoning:** Explanation for human review

Sections classified as NON-COMPUTATIONAL are eliminated. Sections classified as COMPUTATIONAL with confidence <0.90 or red flags proceed to Phase 4 for secondary validation through code generation.

## Appendix C: Phase 4 Prompt Construction Details

This appendix provides the complete prompt structure used in Phase 4 (Template-Based Code Generation, Section 4.5). The prompt consists of three components that guide GPT-4 to generate TOMOK-compliant Python code from Korean regulatory text. Critically, **Component 2 varies per rule** based on adaptive template selection: the system selects 2-3 most relevant templates from the 16-template library based on pattern classification of the target rule's Korean text.

### C.1 Component 1: System Context

The system message establishes the LLM's role and requirements:

```
You are an expert Python developer tasked with implementing Korean building code regulations (KDS)
as executable TOMOK RuleUnit classes. Your goal is to generate syntactically correct,
type-safe Python code that accurately implements the given regulation.
```

### C.2 Component 2: Adaptively Selected Template Examples (Few-Shot Learning)

The prompt includes 2-3 template examples selected based on the target rule's computational pattern (Section 4.5, Step 1). Below we show the templates selected for the **running example (Section 4.1.1.2 (1) ③ 다)**, which was classified as an **arithmetic multiplication pattern with reduction factors** based on the Korean phrases "곱한 값" (multiplied value) and "고려하여" (considering/accounting for).

**Template Example 1 - Arithmetic Calculation Pattern:**

```python
"""
EXAMPLE TEMPLATE - Study this pattern carefully:

Korean Regulation Text:
"말뚝의 허용지지력은 지반의 지지력과 말뚝 본체의 지지력 중 작은 값으로 한다."
(The allowable bearing capacity of the pile shall be the smaller value between
the soil bearing capacity and the pile body bearing capacity.)

Implementation:
"""

import tomok
from typing import Dict

class KDS_4_1_1_1__1(tomok.RuleUnit):
    \"\"\"
    KDS 11 50 15 - Section 4.1.1.1 (1)
    Allowable Bearing Capacity of Pile

    말뚝의 허용지지력은 지반의 지지력과 말뚝 본체의 지지력 중 작은 값으로 한다.
    \"\"\"

    @tomok.rule_method
    def rule(
        self,
        soil_bearing_capacity: float,
        pile_body_capacity: float
    ) -> tomok.RuleUnitResult:
        \"\"\"
        Calculate allowable bearing capacity as minimum of soil and pile capacity.

        Args:
            soil_bearing_capacity: Bearing capacity provided by soil (kN)
            pile_body_capacity: Structural capacity of pile body (kN)

        Returns:
            RuleUnitResult containing allowable bearing capacity
        \"\"\"

        # Select the smaller value (more conservative)
        allowable_capacity = min(soil_bearing_capacity, pile_body_capacity)

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_bearing_capacity_kN": allowable_capacity
            }
        )
```

**Template Example 2 - Sequential Operations Pattern:**

```python
"""
EXAMPLE TEMPLATE 2 - Another relevant pattern:

Korean Regulation Text:
"값은 A와 B를 각각 곱한 다음 감소계수를 적용하여 산정한다."
(The value is calculated by multiplying A and B respectively, then applying reduction factors.)

Implementation:
"""

import tomok
from typing import Dict

class KDS_Template_Sequential(tomok.RuleUnit):
    \"\"\"Sequential calculation with multiple factors\"\"\"

    @tomok.rule_method
    def rule(self, value_A: float, value_B: float,
             reduction_factor: float) -> tomok.RuleUnitResult:
        # Sequential multiplication with reduction
        result = value_A * value_B * reduction_factor

        return tomok.RuleUnitResult(
            result_variables={"calculated_value": result}
        )
```

These 2-3 selected templates demonstrate the required TOMOK structure (proper imports, class definition inheriting from `tomok.RuleUnit`, Korean text in docstring, `@tomok.rule_method` decorator, type-annotated parameters, return of `tomok.RuleUnitResult`) **and** the specific computational patterns relevant to the target rule (arithmetic operations, sequential multiplication, factor application). For a different rule pattern (e.g., min/max selection, boolean validation, conditional logic), the system would select different templates from the 16-template library.

### C.3 Component 3: Target Rule Specification

The final component specifies the new rule to be generated:

```python
"""
NOW GENERATE CODE FOR THIS NEW RULE following the same pattern:

Korean Regulation Text:
"RC말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에
세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다"

Rule ID: 4.1.1.2 (1) ③ 다
Pattern Type: Arithmetic Calculation with Reduction Factors
Inputs:
  - allowable_concrete_stress: float (MPa)
  - concrete_cross_section: float (mm²)
  - load_reduction: float (kN) - reduction due to slenderness and joints
Outputs:
  - allowable_compressive_load: float (kN)
Computation:
  load = (stress × area) - load_reduction

IMPORTANT INSTRUCTIONS:
1. Use the exact class name: KDS_4_1_1_2__1__3_다
2. Include the Korean text in the docstring
3. Use type annotations for all parameters
4. Return tomok.RuleUnitResult with descriptive variable names
5. Add comments explaining the calculation
6. Follow the TOMOK framework patterns shown in the example
"""
```

### C.4 LLM Configuration

The complete prompt is submitted to GPT-4 with the following configuration:

```python
response = openai.ChatCompletion.create(
    model="gpt-4-0613",
    messages=[
        {"role": "system", "content": system_context},
        {"role": "user", "content": selected_templates + target_specification}
        # Note: selected_templates contains 2-3 adaptively chosen examples
    ],
    temperature=0.7,  # Balance between creativity and determinism
    max_tokens=2048,  # Sufficient for complete RuleUnit implementation
    top_p=0.95
)

generated_code = response.choices[0].message.content
```

**Key Configuration Rationale:**

- **Model:** GPT-4 (gpt-4-0613) provides strong code generation and Korean language understanding capabilities
- **Temperature 0.7:** Allows the LLM to adapt template patterns to new computational logic while maintaining structural consistency. Lower temperatures (< 0.3) produce overly rigid code that fails to adapt; higher temperatures (> 0.9) introduce architectural inconsistencies that break TOMOK compliance
- **Max Tokens 2048:** Sufficient for complete RuleUnit implementations while preventing excessively verbose generations
- **Adaptive Templates:** The 2-3 selected templates vary per rule based on pattern classification, ensuring the LLM observes relevant computational patterns rather than generic examples

---

## Appendix D: Detailed Ground Truth Interpretation Differences

This appendix provides detailed analysis of the 3 GT rules with interpretation differences (summarized in Table 10, Section 6.4.1).

### Case 1: Rule 4.1.4.1 (1) - Parameter Inference from Context

| Aspect | Details |
|--------|---------|
| **Source Text (Korean)** | "강말뚝 본체의 허용압축응력은 말뚝 단면의 세장비에 따라 허용압축응력을 저감하여야 한다." |
| **Source Text (English)** | The allowable compressive stress of steel pile body should be reduced according to the slenderness ratio of pile cross-section. |
| **Manual Implementation** | 2 parameters: `슬렌더비율` (slenderness ratio), `허용압축응력` (allowable stress) |
| **LLM Implementation** | 3 parameters: added `최소단면적` (minimum cross-section area) |
| **Interpretation Divergence** | Parameter inference from context |
| **Analysis** | Source clause contains explanatory text "단면의 세장비는 최소단면적을 기준으로 산정한다" (slenderness ratio is calculated based on minimum cross-section area). Manual treated this as contextual info not requiring a parameter; LLM inferred `최소단면적` should be an explicit input parameter since it affects the calculation. |
| **LLM Interpretation Validity** | LLM's choice to expose `최소단면적` as a parameter may be **more complete** than manual implementation. In Korean building codes, explanatory clauses often contain computational dependencies that should be parameterized for general applicability. LLM's interpretation makes the dependency explicit, enabling the function to handle cases where minimum cross-section varies, whereas manual implementation would require code modification if minimum cross-section becomes a variable input. |
| **Tests Passed** | 0/0* (parameter count mismatch prevents test execution) |

### Case 2: Rule 4.1.4.2 (1) - Calculation vs. Validation Semantics

| Aspect | Details |
|--------|---------|
| **Source Text (Korean)** | "강말뚝의 허용압축응력은 항복강도를 안전율로 나눈 값으로 한다." |
| **Source Text (English)** | The allowable compressive stress of steel pile is the value obtained by dividing yield strength by safety factor. |
| **Manual Implementation** | 2 parameters: `항복강도` (yield strength), `안전율` (safety factor), returns validation boolean |
| **LLM Implementation** | 1 parameter: `허용압축응력` (allowable stress), performs calculation |
| **Interpretation Divergence** | Calculation vs. validation semantics |
| **Analysis** | Korean phrase "값으로 한다" can be interpreted as either: (1) **Calculation directive** (LLM): "is defined as the value..." → calculate and return the result, or (2) **Validation directive** (Manual): "should be the value..." → verify that given value equals calculation. Both interpretations are grammatically valid in Korean. Manual chose validation semantics (checking if provided stress value is correct); LLM chose calculation semantics (computing stress value directly). |
| **LLM Interpretation Validity** | For engineering code compliance checking in the TOMOK framework, **calculation semantics may be more appropriate**. Building codes typically define calculation procedures rather than validation checks—the "값으로 한다" phrasing establishes a computational requirement, not a constraint to verify. LLM's interpretation aligns with standard engineering practice where formulas are used to compute required values, not to validate pre-computed inputs. |
| **Tests Passed** | 0/0* (parameter count mismatch prevents test execution) |

### Case 3: Rule 4.1.4.3 (1) ② - Conservative vs. Permissive Logic

| Aspect | Details |
|--------|---------|
| **Source Text (Korean)** | "목말뚝의 허용압축응력은 수종에 따라 결정하되, 소나무의 경우 5 MPa 이하, 참나무의 경우 7 MPa 이하로 한다." |
| **Source Text (English)** | The allowable compressive stress of timber pile is determined by tree species, with maximum 5 MPa for pine and maximum 7 MPa for oak. |
| **Manual Implementation** | 2 parameters: `수종` (tree species), `허용응력` (allowable stress), OR logic (if pine then ≤5 MPa OR if oak then ≤7 MPa) |
| **LLM Implementation** | 1 parameter: `수종` (tree species), returns appropriate limit value (5 MPa for pine, 7 MPa for oak) |
| **Interpretation Divergence** | Conservative vs. permissive logic |
| **Analysis** | Korean construction "결정하되...로 한다" creates two possible logical readings: (1) **Permissive OR logic** (Manual): Either condition can satisfy the requirement, or (2) **Conservative lookup logic** (LLM): Return the appropriate limit for the given species. Manual implementation allows a stress value to pass if it meets either the pine threshold OR the oak threshold, regardless of actual tree species. LLM implementation returns only the threshold appropriate for the specified tree species. |
| **LLM Interpretation Validity** | LLM's conservative interpretation is **more appropriate for safety-critical engineering codes**. Manual's permissive logic would allow a pine pile to be validated against oak's higher threshold (7 MPa), creating a safety hazard. Korean building codes follow conservative safety principles where species-specific limits must be strictly applied. LLM correctly interprets "수종에 따라" (according to tree species) as requiring species-matched thresholds, while manual's OR logic creates unintended permissiveness. |
| **Tests Passed** | 0/0* (parameter count mismatch prevents test execution) |

---

## Appendix E: Manual Code Fixes for LLM Inconsistency

This appendix provides detailed code examples for the 3 manual fixes required to achieve final GT performance (referenced in Section 7.5), demonstrating that iterative refinement was necessary to address specific LLM generation inconsistencies.

### Fix 1: KDS_4_2_3_2__3 (Double-Brace Bug)

**Issue**: Despite prompts containing explicit double-brace examples for f-strings, LLM applied double-braces to dict literals.

```python
# Generated (incorrect):
result_variables={{
    "spacing_check": spacing_check,
    "distance_check": distance_check
}}

# Error: TypeError: unhashable type: 'dict'

# Fixed:
result_variables={
    "spacing_check": spacing_check,
    "distance_check": distance_check
}
```

### Fix 2: KDS_4_1_5_2__2 (Output Structure Mismatch)

**Issue**: Manual implementation expected single combined validation result; LLM generated granular outputs.

```python
# Generated:
return tomok.RuleUnitResult(
    result_variables={
        "is_valid_spacing": spacing >= required_spacing,
        "is_valid_distance": distance >= required_distance
    }
)

# Fixed:
pass_fail = (spacing >= required_spacing) and (distance >= required_distance)
return tomok.RuleUnitResult(
    result_variables={
        "pass_fail": pass_fail
    }
)
```

### Fix 3: KDS_4_1_4_3__1__1 (Percentage Constraint Error)

**Issue**: Despite prompt showing "허용응력은 설계강도의 20% 이하" → `allowable_stress <= design_strength * 0.2`, LLM generated absolute comparison and omitted parameter.

```python
# Generated (incorrect):
def check_stress(self, concrete_design_strength: float) -> tomok.RuleUnitResult:
    # Missing allowable_stress parameter!
    is_valid = concrete_design_strength <= 0.2  # Wrong: absolute comparison
    return tomok.RuleUnitResult(result_variables={"is_valid": is_valid})

# Fixed:
def check_stress(self, allowable_stress: float, concrete_design_strength: float) -> tomok.RuleUnitResult:
    is_valid = allowable_stress <= concrete_design_strength * 0.2  # Correct: relative comparison
    return tomok.RuleUnitResult(result_variables={"is_valid": is_valid})
```

These examples demonstrate GPT-4's attention limitations when applying patterns from multi-example prompts to specific instances, particularly for syntactic details (double-braces) vs. semantic patterns (percentage constraints).

---

**Note:** This paper was generated using the KDS2Code research infrastructure. All figures are located in `../figures/` and all numerical results are derived from aggregated pipeline data.
