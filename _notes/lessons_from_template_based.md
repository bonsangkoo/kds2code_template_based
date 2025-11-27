# 📚 Lessons Learned from template_based

**Date**: 2025-10-11
**Purpose**: Document key insights from KDS 24 14 51 work to avoid repeating mistakes in template_based_v2

---

## 🎯 What Worked Well

### ✅ 1. Two-Stage Filtering Approach
**Stage 1 (Python Regex) + Stage 2 (LLM Classification)**

**Why it worked**:
- Stage 1 efficiently eliminates obvious non-quantitative rules (qualitative descriptions)
- Stage 2 provides nuanced judgment on edge cases
- Two stages balance speed and accuracy

**Metrics**:
- Stage 1 pass rate: 61.5% (88/143)
- Stage 2 pass rate: 85% (75/88)
- Overall pass rate: 52% (75/143)

**Reuse in v2**: ✅ Copy filter implementations directly

---

### ✅ 2. Page Contamination Cleaning
**Regex-based removal of page number patterns**

**Problem solved**:
- 15 rules rejected by Stage 1 due to "Page X" patterns
- GT recall improved from 47.6% → 63.5% after cleaning

**Patterns used**:
```python
patterns = [
    r'\[?Page\s*\d+\]?',      # Page 41, [Page 41]
    r'\[?페이지\s*\d+\]?',     # 페이지 41
    r'\[\s*Page\s*\d+\s*\]',  # [ Page 41 ]
]
```

**Reuse in v2**: ✅ Integrate cleaning into extraction phase (not post-processing)

---

### ✅ 3. Ground Truth Tracking
**Comprehensive validation against 64 manual rules**

**Why it worked**:
- Provided objective success metric (GT recall)
- Identified filter weaknesses (15 Stage 1 rejections, 2 Stage 2 rejections)
- Enabled before/after comparison

**Metrics tracked**:
- Initial GT recall: 30/63 (47.6%)
- After page cleaning: 40/63 (63.5%)
- Missing: 23/63 (36.5%)

**Reuse in v2**: ✅ Track GT recall at each pipeline stage

---

### ✅ 4. Fine-Grained Breakdown (Regex-Based)
**Decompose aggregates into atomic rules using regex**

**Why it worked**:
- Fast (no LLM API calls)
- Deterministic (consistent results)
- Expanded 105 → 143 rules

**Reuse in v2**: ✅ Use regex-based breakdown with enhanced boundary detection

---

## ❌ What Didn't Work / Needs Improvement

### ❌ 1. Extraction Quality Issues (19% error rate)

**Problems Found**:
- **Content Mixing** (1 confirmed, possibly more): Section 3.2.3.1 (5) ② 가 contained wrong content (undrained shear strength instead of eccentricity)
- **Truncated Text** (17 rules): Rules with 9-75 chars missing content
- **Missing Sections** (1 confirmed): Section 3.2.3.1 (5) ③ completely missing
- **Boundary Bleeding** (1 rule): Section 3.1.5 with 4423 chars (likely multiple sections merged)

**Root Cause**:
```python
# OLD regex pattern (has boundary bleeding):
section_pattern = rf'(?:^|\n)({section_prefix}\d+(?:\.\d+)*)\s+([^\n]+)'
#                                                            ^^^^^^^^ No stop condition - grabs too much
```

**Impact**:
- 20/105 rules affected (19%)
- GT recall limited to 63.5%

**Fix for v2**: ✅ Enhanced boundary detection with lookahead
```python
# NEW regex pattern (stops at next section):
section_pattern = rf'(?:^|\n)({section_prefix}\d+(?:\.\d+)*)\s+([^\n]+?)(?=\n(?:{section_prefix}|\(|①|$))'
#                                                                    ^^^^ Lookahead to stop at next boundary
```

---

### ❌ 2. Vision API Unnecessary for Pre-Cleaned PDFs

**Problem**:
- Used Vision API for KDS 24 14 51 extraction
- Cost: $2/extraction
- Speed: 30 seconds
- **Overkill for text-based documents**

**Why Vision API was not needed**:
- Document had no complex tables/figures that required visual understanding
- Conventional extraction (PyPDF2/pdfplumber) would suffice

**Fix for v2**: ✅ Use conventional PDF extraction
- Cost: FREE
- Speed: <5 seconds
- KDS 11 50 15 is pre-cleaned text-based PDF

---

### ❌ 3. No Aggregation Reversibility Validation

**Problem**:
- Breakdown process (105 → 143) had no reverse validation
- No guarantee that `aggregate(decompose(X)) == X`
- Potential for content loss during aggregation/breakdown cycles

**Example risk**:
```
Original aggregate: "3.3.3.2 (entire section with 2000 chars)"
→ Breakdown: 5 fine-grained rules (300 chars each = 1500 chars)
→ Missing 500 chars! ⚠️
```

**Fix for v2**: ✅ Implement reversibility validator
```python
def validate_reversibility(original, decomposed):
    """Ensure no content lost during breakdown"""
    assert len(original_text) == sum(len(d['text']) for d in decomposed)
    assert original_section_ids == set(d['parent_id'] for d in decomposed)
```

---

### ❌ 4. Short Text Rules Filtered Out (Stage 1)

**Problem**:
- 15 GT rules rejected by Stage 1 due to short text (9-75 chars)
- Stage 1 filter has minimum length threshold
- **Valid rules were lost** (e.g., "② 사질토: 0.30" - 11 chars)

**Examples**:
```
❌ 3.3.1.16 (4) ②: "② 인장= " (9 chars)
❌ 3.5.3.4 (2) ①: "① 실트나점성토: 0.20" (14 chars)
❌ 3.2.3.3 (3) ①: "① 점성토의점착력" (9 chars)
```

**Why short rules are valid**:
- These are threshold definitions or parameter values
- Should be preserved as quantitative rules

**Fix for v2**: ✅ Adjust Stage 1 minimum length threshold
- OLD threshold: 50 chars minimum
- NEW threshold: 10 chars minimum (if has numbers/units)

---

### ❌ 5. No Code Generation or Validation

**Problem**:
- template_based only extracted and filtered rules
- No code generation from rules
- No validation that generated code is correct
- **Incomplete for kds2code project**

**Fix for v2**: ✅ Add Phase 3 (Templates) + Phase 4 (Code Validation)
- Template matching + code generation
- Validation against 11 manual implementations
- Test case generation for correctness

---

### ❌ 6. Orphaned Subclauses (No Parent Validation)

**Problem**:
- 2 rules were orphaned subclauses (가/나/다 without parent ②)
- Extraction failed to maintain hierarchical parent-child relationships

**Example**:
```
❌ "가. 지지력계수..." found without parent "② ..."
```

**Fix for v2**: ✅ Validate hierarchical consistency
```python
def validate_no_orphans(rules):
    """Check all children have parents"""
    for rule in rules:
        if rule['level'] == '가/나/다':
            parent_id = rule['section_id'].rsplit(' ', 1)[0]  # Remove 가/나/다
            if parent_id not in rule_ids:
                raise ValueError(f"Orphan found: {rule['section_id']}")
```

---

## 📊 Key Metrics Comparison

| Issue | template_based | template_based_v2 Target |
|-------|----------------|--------------------------|
| **Extraction Quality** | 81% (20/105 issues) | >95% |
| **GT Recall** | 63.5% (40/63) | >90% (10+/11) |
| **Extraction Method** | Vision API ($2, 30s) | Conventional (FREE, <5s) |
| **Boundary Bleeding** | 1 rule (4423 chars) | 0 rules |
| **Content Mixing** | 1+ confirmed | 0 confirmed |
| **Orphaned Rules** | 2 rules | 0 rules |
| **Truncated Rules** | 17 rules (<50 chars) | <5 rules (adjust threshold) |
| **Reversibility** | Not validated | 100% validated |
| **Code Generation** | Not implemented | Implemented |
| **Code Validation** | Not implemented | 100% correctness |

---

## 🔧 Specific Code Improvements for v2

### 1. Enhanced Boundary Detection

**OLD (template_based)**:
```python
section_pattern = rf'(?:^|\n)({section_prefix}\d+(?:\.\d+)*)\s+([^\n]+)'
```

**NEW (template_based_v2)**:
```python
section_pattern = rf'(?:^|\n)({section_prefix}\d+(?:\.\d+)*)\s+([^\n]+?)(?=\n(?:{section_prefix}|\(|①|$))'
#                                                                    ^^^^ Lookahead stops at next section/paragraph/circle
```

---

### 2. Stage 1 Filter Threshold Adjustment

**OLD (template_based)**:
```python
def is_too_short(text):
    return len(text) < 50  # Rejects valid 10-40 char rules
```

**NEW (template_based_v2)**:
```python
def is_too_short(text):
    # Allow shorter text if it has quantitative indicators
    if len(text) < 10:
        return True
    if len(text) < 50:
        # Check for numbers/units
        has_numbers = bool(re.search(r'\d', text))
        has_units = bool(re.search(r'(mm|m|MPa|kN|%)', text))
        return not (has_numbers or has_units)
    return False
```

---

### 3. Page Contamination Prevention (During Extraction)

**OLD (template_based)**:
- Post-processing script after extraction
- Required separate cleaning step

**NEW (template_based_v2)**:
```python
def extract_text_from_pdf(pdf_path):
    """Extract with inline page number removal"""
    text = extract_raw_text(pdf_path)

    # Remove page contamination immediately
    page_patterns = [
        r'\[?Page\s*\d+\]?',
        r'\[?페이지\s*\d+\]?',
    ]
    for pattern in page_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)

    return text
```

---

### 4. Hierarchical Consistency Validation

**NEW (template_based_v2)**:
```python
def validate_hierarchical_consistency(rules):
    """
    Validate all children have parents

    Hierarchy: 1.1 → 1.1.1 → (1) → ① → 가
    """

    rule_ids = set(r['section_id'] for r in rules)

    for rule in rules:
        section_id = rule['section_id']

        # Check parent exists
        parent_id = get_parent_section_id(section_id)
        if parent_id and parent_id not in rule_ids:
            raise ValueError(f"Orphan rule: {section_id} (parent {parent_id} missing)")

        # Check no content mixing (length sanity check)
        text_len = len(rule['full_text'])
        if text_len > 3000:
            warnings.append(f"Suspicious long rule: {section_id} ({text_len} chars)")

        # Check not truncated (compare with original PDF text)
        # ... implementation

    return True
```

---

### 5. Reversibility Validation

**NEW (template_based_v2)**:
```python
def validate_reversibility(original_aggregates, decomposed_fine_grained):
    """
    Mathematical guarantee: aggregate(decompose(X)) == X
    """

    # Group fine-grained by parent
    grouped = {}
    for rule in decomposed_fine_grained:
        parent = rule['parent_section_id']
        grouped.setdefault(parent, []).append(rule)

    # Re-aggregate
    re_aggregated = {}
    for parent_id, children in grouped.items():
        combined_text = '\n'.join(c['full_text'] for c in children)
        re_aggregated[parent_id] = combined_text

    # Compare with original
    for orig in original_aggregates:
        orig_id = orig['section_id']
        orig_text = orig['full_text']

        if orig_id not in re_aggregated:
            raise ValueError(f"Lost during decomposition: {orig_id}")

        if orig_text != re_aggregated[orig_id]:
            raise ValueError(f"Content mismatch after re-aggregation: {orig_id}")

    return True
```

---

## 🚀 Action Items for template_based_v2

### Phase 0: Extraction
- [ ] Use conventional PDF extraction (pdfplumber) instead of Vision API
- [ ] Implement enhanced boundary detection with lookahead regex
- [ ] Add inline page contamination removal
- [ ] Validate hierarchical consistency (no orphans)
- [ ] Check for content mixing (length sanity checks)

### Phase 1: Filtering
- [ ] Reuse Stage 1 filter with adjusted short text threshold (10 chars if has numbers/units)
- [ ] Reuse Stage 2 filter as-is
- [ ] Track GT recall at each stage

### Phase 2: Aggregation
- [ ] Implement fine-grained breakdown with boundary validation
- [ ] Implement universal aggregation with smart grouping
- [ ] **NEW**: Validate reversibility: `aggregate(decompose(X)) == X`

### Phase 3: Templates (NEW)
- [ ] Identify template subset for KDS 11 50 15 (5-7 templates)
- [ ] Implement template matcher
- [ ] Implement code generator

### Phase 4: Code Validation (NEW)
- [ ] Load 11 manual reference implementations
- [ ] Generate test cases (boundary value analysis)
- [ ] Compare automated vs manual outputs
- [ ] Report 100% correctness target

---

## 📝 Summary

**Key Takeaways**:
1. ✅ **Keep**: Two-stage filtering, page cleaning, GT tracking, regex breakdown
2. ❌ **Fix**: Extraction boundary detection, Vision API overkill, short text threshold
3. ✅ **Add**: Reversibility validation, code generation, code validation
4. 🎯 **Target**: >95% extraction quality, >90% GT recall, 100% code correctness

**Estimated Improvement**:
- Extraction quality: +14% (81% → >95%)
- GT recall: +26.5% (63.5% → >90%)
- Cost savings: $2 → FREE (conventional extraction)
- Speed improvement: 30s → <5s

**Paper Impact**:
- Quantifiable metrics for all phases
- Validated code generation (critical for kds2code)
- Reversibility guarantees (mathematical rigor)
- Comparison table (before/after)
