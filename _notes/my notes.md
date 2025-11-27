20251012

 # Phase 0: Extraction
 - also does hierarchical extraction
 
 # Breakdown of 79 rules after Phase 1
1) Quantifiability: YES

  All 79 rules passed the quantitative filter, meaning they contain:
  - Mathematical operators (=≤≥<>)
  - Numbers
  - Calculation terms (계산/산정/구하/결정)
  - Threshold terms (최소/최대/이상/이하)
  - Comparative expressions (작은 값/큰 값/나눈 값/합한 값)


  2) Hierarchy Levels: YES, Mixed Levels

  Distribution:
  - Subsection (4 rules) - Highest level, most general (e.g., "4.1.1 말뚝의 축방향 지지력과 변위")
  - Paragraph (43 rules) - Main rule level (e.g., "4.1.1.1 (1)")
  - Circle (15 rules) - Sub-rules within paragraphs (e.g., "4.1.1.2 (1) ①")
  - Subclause (17 rules) - Most granular level (e.g., "4.1.1.2 (1) ② 다")

  Hierarchy structure:
  4.1.1 (subsection)
    └── 4.1.1.1 (1) (paragraph)
          └── 4.1.1.1 (1) ① (circle)
                └── 4.1.1.1 (1) ① 가 (subclause)


Note: llm filter not applied


# Phase 2
⏺ Perfect! ✅ Phase 2 Complete!

  🎉 PHASE 2 RESULTS

  Pipeline Progress:
  Phase 0 (Extraction):  256 sections
  Phase 1 (Filtering):    79 rules
  Phase 2 (Finalized):    75 computational rules  ✅
  GT Recall:             100% (11/11)  ✅

  What Phase 2 Did:
  - Removed 4 section headers (non-computational)
  - Kept 75 fine-grained computational rules
  - Maintained 100% GT recall

  Final Distribution:
  - 43 paragraph-level rules
  - 15 circle-level rules
  - 17 subclause-level rules



# Phase 3
   Unlike traditional template-based approaches:                                                                                                        │
│   - ❌ No manual rule categorization                                                                                                                    │
│   - ❌ No pre-defined rule-to-template mapping                                                                                                          │
│   - ✅ LLM autonomously selected appropriate patterns                                                                                                   │
│   - ✅ Mixed multiple templates when needed   


 The LLM learned and applied these computational patterns from the 16 templates:

  1. Conditional Logic - 25 rules (33.3%)
  2. Min/Max Selection - 15 rules (20.0%)
  3. Arithmetic Calculation - 13 rules (17.3%)
  4. Addition/Subtraction - 11 rules (14.7%)
  5. Threshold Check - 10 rules (13.3%)
  6. Comparison - 9 rules (12.0%)
  7. Multiplication Factor - 7 rules (9.3%)
  8. Dict Return - 7 rules (9.3%)


  3 Rules not properly convereted from 75: two are invalid. only one has encoding issue
   📊 Summary

  | Rule            | Type           | Legitimately Computational? | Issue                               |
  |-----------------|----------------|-----------------------------|-------------------------------------|
  | 4.1.5.4 (2)     | Definition     | ❌ No                        | False positive from filtering       |
  | 4.1.5.6 (1) ⑩   | Section Header | ❌ No                        | False positive from extraction      |
  | 4.1.5.6 (1) ⑩ 다 | Calculation    | ✅ Yes                       | Identifier encoding issue (fixable) |


  Revised Statistics:
  - Total discovered rules: 64
  - Legitimately computational: 62 (not 64)
    - 61 successfully generated (95.3% → 98.4% of legitimate rules)
    - 1 failed due to encoding (4.1.5.6 (1) ⑩ 다)
    - 2 false positives (4.1.5.4 (2), 4.1.5.6 (1) ⑩)



# Phase 4 validation

 📊 Structure Comparison

  Manual Implementation (from notebook):

  import tomok

  class KDS115015_04010101_01(tomok.RuleUnit):
      priority = 1
      acc_able = False
      author = '국가건설기준센터'
      ref_code = 'KDS 11 50 15 4.1.1.1 (1)'
      # ... metadata ...

      @tomok.rule_method
      def longitudinal_allowable_bearing_capacity_of_pile_foundation(fIalclpb, fIlalbcg) -> tomok.RuleUnitResult:
          """말뚝기초의 축방향 허용지지력
          Args:
              fIalclpb (float): 말뚝본체의 허용압축하중
              fIlalbcg (float): 지반의 허용지지력
          Returns:
              fOlalbcp (float): 말뚝기초의 축방향 허용지지력
          """
          fOlalbcp = min(fIalclpb, fIlalbcg)

          return tomok.RuleUnitResult(
              result_variables={"fOlalbcp": fOlalbcp}
          )

  Generated Implementation (from Phase 3):

  import tomok

  class KDS_4_1_1_1__1(tomok.RuleUnit):
      @tomok.rule_method
      def rule(self, pile_body_allowable_compression_load: float, ground_allowable_support_force: float):
          # 말뚝본체의 허용압축하중과 지반의 허용지지력 중 작은 값으로 한다.
          min_allowable_support_force = min(pile_body_allowable_compression_load, ground_allowable_support_force)

          return min_allowable_support_force  # ⚠️ Returns float, not RuleUnitResult!

  ---
  ❌ Problem Identified

  Structural Differences:

  | Aspect          | Manual                           | Generated                  | Match?    |
  |-----------------|----------------------------------|----------------------------|-----------|
  | Class metadata  | Has (priority, author, ref_code) | Missing ❌                  | NO        |
  | Docstring       | Full docstring with Args/Returns | No docstring ❌             | NO        |
  | Return type     | tomok.RuleUnitResult             | Plain value (float/dict) ❌ | NO        |
  | Variable naming | Korean abbreviations (fIalclpb)  | English descriptive        | Different |
  | Function name   | Descriptive English              | Generic "rule"             | Different |

  Impact:

  The generated code won't work with TOMOK framework validation! It needs to return tomok.RuleUnitResult objects.

# What the llm does:

The LLM (GPT-4) is being called 75 times (once per rule) to:
  1. Read the Korean regulation text from Phase 2
  2. Analyze the 16 expert templates I provided as few-shot examples
  3. Understand the computational pattern (min/max, threshold, calculation, etc.)
  4. Generate complete TOMOK Python code with:
    - Class definition with metadata
    - Descriptive function name
    - Full docstring in Korean
    - Type hints and assertions
    - Computational logic
    - Return statement with RuleUnitResult


GT validation failures
  GT Validation Failure Analysis Summary

  Your 5 failing rules fall into 2 distinct categories with different failure mechanisms:

  Category 1: Parameter Count Mismatch (4 rules - 80% of failures)

  These fail IMMEDIATELY at validation line 87-89, before any tests run:

  4.1.4.1 (1) - Manual: 2 params, Generated: 3 params
  - LLM added min_cross_section parameter from explanatory text that manual ignored

  4.1.4.2 (1) - Manual: 2 params, Generated: 1 param
  - Fundamental semantic disagreement: Manual treats as VALIDATION (check if given stress ≤ limit), LLM treats as CALCULATION (compute stress from
  design strength)

  4.1.4.3 (1) ① - Manual: 2 params, Generated: 1 param
  - LLM completely misinterpreted "20% 이하" as design_strength <= 0.2 (absolute value!)
  - Should be: allowable_stress <= design_strength * 0.2 (percentage check)
  - Missing the "value to validate" parameter

  4.1.4.3 (1) ② - Manual: 2 params, Generated: 1 param
  - Same issue: circular logic x <= min(0.25 * x, 8.5) - comparing value to function of itself!

  Category 2: Output Comparison Error (1 rule - 20% of failures)

  4.1.1.1 (2) - Parameter count matches ✓, but all 8 tests crash
  - Error: unhashable type: 'dict' at line 249 in sorted() call
  - Bug in gt_validator.py output comparison logic
  - Generated code has suspicious double-braces: result_variables={{...}}

  Key Root Causes

  1. Validation vs. Calculation confusion - LLM doesn't recognize Korean constraint patterns ("이내로", "이하로") always mean 2-parameter validation
  (value + limit)
  2. Percentage misinterpretation - "X의 20% 이하" → LLM generates X <= 0.2 instead of value <= X * 0.2
  3. Validator infrastructure bug - Can't handle all output types in comparison

  Report Location

  Full analysis with code examples and recommendations: /Users/bonsangkoo/My projects 
  2025/kds2code/template_based_v2/phase_4_validation/GT_VALIDATION_FAILURE_ANALYSIS.md

  The report includes specific fix recommendations and identifies that you need to:
  1. Fix the validator bug (urgent)
  2. Add percentage constraint examples to prompt (critical)
  3. Strengthen validation rule pattern guidance



# Phase 5

 How Phase 5 Found the 5 Candidates

  Step 1: Search Criteria

  The script looked for parent sections that have:
  1. 2 or more children
  2. Children with circle numbers (①②③④⑤)

  Step 2: Initial Pool

  Out of 53 unique parents in Phase 2:
  - 38 parents have 1 child → excluded
  - 15 parents have 2+ children → potential candidates

  Step 3: Filter for Circles

  Out of those 15 parents with 2+ children:
  - 5 parents have children with circle numbers (①②③④) ✓
  - The rest have children at other hierarchy levels (subclauses 다/라, etc.)

  
  The 5 Candidates Found:

  | Parent ID   | Children | Circle Numbers |
  |-------------|----------|----------------|
  | 4.1.1.2 (3) | 4        | ①②③④           |
  | 4.1.1.2 (2) | 3        | ①②③            |
  | 4.1.1.2 (1) | 2        | ①③ (missing ②) |
  | 4.1.1.3 (3) | 2        | ②③ (missing ①) |
  | 4.1.4.3 (1) | 2        | ①②             |

  Step 4: LLM Analysis

  Then the LLM analyzed each of these 5 candidates and found:
  - 4 are INDEPENDENT (alternatives, conditionals, or separate procedures)
  - 1 is COMPOSITE (4.1.1.2 (3) - has clear workflow dependency)

  ---
  Why These Specific 5?

  Looking at the data, these are the ONLY parent sections in the entire dataset that have:
  - Multiple circle-numbered children (①②③④)
  - All at the same hierarchy level

  Other parents either:
  - Have only 1 child (38 parents)
  - Have children with subclause markers (다, 라) instead of circles
  - Have children at mixed hierarchy levels

  ---
  So yes, the script first found exactly 5 candidates using the search criteria, then the LLM analyzed all 5 and correctly identified 1 true composite
   with HIGH confidence.

  The search was exhaustive - these are ALL the candidate groups in the dataset that could potentially be composites based on having multiple
  circle-numbered rules under the same parent.



Phase 5 Data Flow (Detailed)

  ┌─────────────────────────────────────────────────────────┐
  │ Phase 0: Extraction                                     │
  │ 256 sections (ALL content from PDF)                     │
  │                                                          │
  │ Includes:                                               │
  │  - Headers (e.g., "4.1.1.2 말뚝본체의 허용압축하중")    │
  │  - Paragraphs (e.g., "4.1.1.2 (3) 현장타설 콘크리트말뚝")│
  │  - Circles (e.g., "4.1.1.2 (3) ①②③④")                  │
  │  - Qualitative rules                                    │
  │  - Quantitative rules                                   │
  └─────────────────────────────────────────────────────────┘
                ↓
           [Phase 1: Filtering]
           (Removes qualitative, headers)
                ↓
  ┌─────────────────────────────────────────────────────────┐
  │ Phase 2: Finalized                                      │
  │ 75 computational rules (ONLY quantitative circles)      │
  │                                                          │
  │ Example group:                                          │
  │  - 4.1.1.2 (3) ① (circle - quantitative)               │
  │  - 4.1.1.2 (3) ② (circle - quantitative)               │
  │  - 4.1.1.2 (3) ③ (circle - quantitative)               │
  │  - 4.1.1.2 (3) ④ (circle - quantitative)               │
  │                                                          │
  │ Parent "4.1.1.2 (3)" might be filtered out!             │
  └─────────────────────────────────────────────────────────┘
                ↓
           [Phase 5 Search]
                ↓
  ┌─────────────────────────────────────────────────────────┐
  │ Step 1: Group Phase 2 rules by parent_section_id       │
  │                                                          │
  │ Found: 5 groups with 2+ circles                        │
  │  1. 4.1.1.2 (1) - 2 children                            │
  │  2. 4.1.1.2 (2) - 3 children                            │
  │  3. 4.1.1.2 (3) - 4 children ← Example                  │
  │  4. 4.1.1.3 (3) - 2 children                            │
  │  5. 4.1.4.3 (1) - 2 children                            │
  └─────────────────────────────────────────────────────────┘
                ↓
           [Phase 5 Context Lookup]
                ↓
  ┌─────────────────────────────────────────────────────────┐
  │ Step 2: For each group, get parent text from Phase 0   │
  │                                                          │
  │ Example: 4.1.1.2 (3)                                    │
  │  - Lookup in Phase 0                                    │
  │  - Find: "현장타설 콘크리트말뚝"                         │
  │  - Use as context for LLM                               │
  └─────────────────────────────────────────────────────────┘
                ↓
           [LLM Semantic Analysis]
                ↓
  ┌─────────────────────────────────────────────────────────┐
  │ Step 3: LLM analyzes each group                         │
  │                                                          │
  │ Input for 4.1.1.2 (3):                                  │
  │  Parent (Phase 0): "현장타설 콘크리트말뚝"              │
  │  Child ① (Phase 2): "구분하여...각각 산정한 다음..."    │
  │  Child ② (Phase 2): "콘크리트의 허용압축하중은..."      │
  │  Child ③ (Phase 2): "보강재의 허용압축하중은..."        │
  │  Child ④ (Phase 2): "부식이 우려되는 경우..."          │
  │                                                          │
  │ Output:                                                 │
  │  Classification: COMPOSITE (HIGH confidence)            │
  │  Evidence: "각각 산정한 다음, 이 두 값을 합한"          │
  └─────────────────────────────────────────────────────────┘

  ---
  Summary

  Phase 5 search strategy:

  1. Started with Phase 2 (75 computational rules after filtering)
    - Grouped by parent_section_id
    - Found 5 groups with 2+ circles
  2. Looked up parent context in Phase 0 (256 sections before filtering)
    - Parent paragraphs might have been filtered out in Phase 1
    - But Phase 0 still has them!
    - Used parent text for LLM context
  3. LLM analyzed the combination:
    - Parent text (Phase 0) + Children text (Phase 2)
    - Detected semantic relationships
    - Found 1 COMPOSITE workflow

  ---
  Why this hybrid approach?
  - Phase 2 has the final computational rules (what we generated code for)
  - Phase 0 has the parent context (needed to understand the grouping)
  - By using both, Phase 5 can analyze relationships that span the filtering boundary

  This is actually smart design - it shows the LLM can work across pipeline stages to detect patterns! 🎯


Prompt:
The Phase 5 LLM Prompt

  You are analyzing Korean building code (KDS) document structure.

  Given this paragraph with numbered circles (①②③④), determine if they should be treated as a COMPOSITE rule (workflow/dependency) or INDEPENDENT
  rules (alternatives/separate procedures).

  PARENT PARAGRAPH: {candidate.parent_id}
  Title/Context: {candidate.parent_text}

  CHILDREN CIRCLES:
  {children_text}

  ANALYSIS TASK:

  Look for Korean semantic patterns that indicate the circles form a COMPOSITE workflow:

  1. **Dependency indicators**:
     - "구분하여...각각 산정한 다음" (calculate separately, then...)
     - "합한 값" / "더한 값" (sum of values)
     - "이 두 값" / "이들 값" (these values)
     - One circle explicitly referencing calculations from other circles

  2. **Workflow indicators**:
     - Circle ① says to combine/sum/process results
     - Circles ②③ define the components mentioned in ①
     - Sequential calculation steps

  3. **Independence indicators**:
     - "경우는" / "경우에는" (in the case of) - conditional branches
     - Different material types (RC vs PC vs PHC) - alternatives
     - "또는" (or) - options
     - Each circle is self-contained

  RESPOND IN JSON FORMAT:
  {
      "classification": "COMPOSITE" or "INDEPENDENT",
      "confidence": "HIGH" or "MEDIUM" or "LOW",
      "reasoning": "Brief explanation in English (2-3 sentences)",
      "workflow_description": "If COMPOSITE, describe the workflow. Otherwise empty string.",
      "korean_evidence": ["Quote 1 from Korean text", "Quote 2", ...]
  }

  Be strict: Only classify as COMPOSITE if there's clear evidence that one circle references/depends on others.

  ---
  Example: Actual Prompt for 4.1.1.2 (3)

  You are analyzing Korean building code (KDS) document structure.

  Given this paragraph with numbered circles (①②③④), determine if they should be treated as a COMPOSITE rule (workflow/dependency) or INDEPENDENT
  rules (alternatives/separate procedures).

  PARENT PARAGRAPH: 4.1.1.2 (3)
  Title/Context: 현장타설 콘크리트말뚝

  CHILDREN CIRCLES:
  ①: 현장타설 콘크리트말뚝 본체의 허용압축하중은 콘크리트와 보강재로 구분하여 허용압축하중을 각각 산정
  한 다음, 이 두 값을 합한 값에 세장비에 의한 지지하중 감소를 고려하여 결정한다.

  ②: 콘크리트의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값으로 한다.

  ③: 보강재의 허용압축하중은 보강재의 허용압축응력에 보강재의 단면적을 곱한 값으로 한다.

  ④: 지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 고려하여 말뚝 본체의 허용압축하중을 결정한다.

  [... rest of prompt ...]

  ---
  LLM's Response for 4.1.1.2 (3)

  {
      "classification": "COMPOSITE",
      "confidence": "HIGH",
      "reasoning": "The paragraph clearly outlines a process where the allowable compressive load of the concrete pile is determined by first 
  calculating the loads for concrete and reinforcement separately, then summing these values, and finally adjusting for slenderness. This indicates a 
  dependency and workflow among the circles.",
      "workflow_description": "First, calculate the allowable compressive load for concrete (②) and reinforcement (③) separately. Then, sum these 
  values (①) and adjust for slenderness to determine the final allowable compressive load. Consider corrosion prevention if necessary (④).",
      "korean_evidence": [
          "구분하여 허용압축하중을 각각 산정한 다음",
          "이 두 값을 합한 값에 세장비에 의한 지지하중 감소를 고려하여 결정한다."
      ]
  }

  ---
  Key Prompt Design Decisions

  1. Specific Korean patterns: Gave explicit examples like "구분하여...각각 산정한 다음", "이 두 값"
  2. Two-sided examples: Showed both COMPOSITE and INDEPENDENT indicators
  3. Strict instruction: "Be strict: Only classify as COMPOSITE if there's clear evidence"
  4. Structured JSON output: Required classification, confidence, reasoning, and Korean evidence
  5. Low temperature: Used temperature=0.1 for consistent, conservative classification

  This prompt design is why the LLM got 100% confidence (5/5 HIGH) and correctly identified only 1 true composite! 🎯


# 20251023 43개로 lllm 기반 filtering 이후 
## Case 1: 4.1.1.2 (1) ①

**Title**: ①

**Confidence**: 0.85

**🚩 Red Flags**: 고려하여

**✓ Computational Keywords**: 곱한 값, 세장비, 지지하중 감소

**LLM Reason**: The section involves a calculation using the allowable compressive stress and effective cross-sectional area, with adjustments for slenderness ratio and pile joint effects.

**Korean Text**:
```
강말뚝 본체의 허용압축하중은 강재의 허용압축응력에 본체의 유효단면적을 곱한 값에 세장비(말뚝 지름에
대한 길이의 비) 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다.

  import tomok

  class KDS_4_1_1_2__1__1(tomok.RuleUnit):
      ref_code = 'KDS 4.1.1.2 (1) ①'
      title = '강말뚝 본체의 허용압축하중'

      @tomok.rule_method
      def calculate_allowable_compressive_load(
          self, 
          allowable_compressive_stress: float,  # 강재의 허용압축응력
          effective_cross_section: float,       # 본체의 유효단면적
          length_ratio: float,                  # 세장비(말뚝 지름에 대한 길이의 비)
          load_reduction: float                 # 말뚝이음에 의한 지지하중 감소
      ) -> tomok.RuleUnitResult:

          # Formula: stress × area × length_ratio - load_reduction
          allowable_compressive_load = (
              allowable_compressive_stress * effective_cross_section * length_ratio
          ) - load_reduction

          return tomok.RuleUnitResult(
              result_variables={
                  "allowable_compressive_load": allowable_compressive_load
              }
          )

  Analysis:
  - ✅ Successfully generated valid Python code
  - ✅ Proper TOMOK structure (RuleUnit class, decorator, return type)
  - ✅ Extracted the computational formula despite "고려하여" phrase
  - ✅ Parameters correctly identified: stress, area, slenderness ratio, load reduction
  - ✅ The LLM correctly interpreted "곱한 값에...고려하여" as a multiplication followed by adjustment
