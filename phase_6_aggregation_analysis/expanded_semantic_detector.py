#!/usr/bin/env python3
"""
Expanded Semantic Aggregation Detector

Analyzes ALL potential composite candidates (not just circle children):
1. Parent-child groups at any level (15 candidates)
2. Cross-section references (8 candidates)
3. Korean semantic patterns (overlap)

Total: ~23 candidates (vs original 5)
"""

import os
import sys
import json
from pathlib import Path
from typing import List, Dict, Any
from openai import OpenAI
from dataclasses import dataclass, asdict
from collections import defaultdict
import re


@dataclass
class AggregationCandidate:
    """A group of rules that might form a composite"""
    parent_id: str
    parent_text: str
    children: List[Dict[str, Any]]
    num_children: int
    detection_strategy: str  # "parent_child", "cross_ref", "semantic_pattern"


@dataclass
class AggregationAnalysisResult:
    """Result from LLM semantic analysis"""
    parent_id: str
    classification: str  # "COMPOSITE" or "INDEPENDENT"
    confidence: str  # "HIGH", "MEDIUM", "LOW"
    reasoning: str
    workflow_description: str = ""
    korean_evidence: List[str] = None

    def __post_init__(self):
        if self.korean_evidence is None:
            self.korean_evidence = []


class ExpandedSemanticAggregationDetector:
    """Detects composite rules using expanded LLM semantic analysis"""

    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-2024-08-06"

        # Load data
        self.phase0_data = self._load_phase0()
        self.phase2_data = self._load_phase2()

        print("📚 Expanded Semantic Aggregation Detector initialized")
        print(f"   Model: {self.model}")

    def _load_phase0(self) -> Dict:
        """Load Phase 0 extraction data"""
        base_dir = Path(__file__).parent.parent
        phase0_file = base_dir / 'phase_1_extraction' / 'results' / 'phase_1_extraction.json'

        with open(phase0_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _load_phase2(self) -> Dict:
        """Load Phase 2 finalized data"""
        base_dir = Path(__file__).parent.parent
        phase2_file = base_dir / 'phase_3_decomposition' / 'results' / 'phase_3_finalized.json'

        with open(phase2_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def find_all_aggregation_candidates(self) -> List[AggregationCandidate]:
        """Find ALL potential composites using multiple strategies"""

        print("\n🔍 Searching for aggregation candidates (EXPANDED)...")

        all_candidates = []

        # Strategy 1: Parent-child groups (ANY level, not just circles)
        candidates_1 = self._find_parent_child_groups()
        all_candidates.extend(candidates_1)
        print(f"   Strategy 1 (Parent-child groups): {len(candidates_1)} candidates")

        # Strategy 2: Cross-section references
        candidates_2 = self._find_cross_references()
        all_candidates.extend(candidates_2)
        print(f"   Strategy 2 (Cross-section refs): {len(candidates_2)} candidates")

        # Strategy 3: Korean semantic patterns
        candidates_3 = self._find_semantic_patterns()
        all_candidates.extend(candidates_3)
        print(f"   Strategy 3 (Semantic patterns): {len(candidates_3)} candidates")

        # Deduplicate by parent_id
        unique_candidates = self._deduplicate_candidates(all_candidates)

        print(f"\n   Total unique candidates: {len(unique_candidates)}")
        return unique_candidates

    def _find_parent_child_groups(self) -> List[AggregationCandidate]:
        """Strategy 1: Find parent sections with 2+ children (any level)"""

        candidates = []
        parent_groups = defaultdict(list)

        # Group children by parent
        for rule in self.phase2_data['computational_rules']:
            parent = rule.get('parent_section_id', '')
            if parent:
                parent_groups[parent].append(rule)

        # Find groups with 2+ children
        for parent_id, children in parent_groups.items():
            if len(children) >= 2:
                # Get parent text from Phase 0
                parent_text = ""
                for rule in self.phase0_data['parsed_rules']:
                    if rule['section_id'] == parent_id:
                        parent_text = rule['full_text']
                        break

                candidates.append(AggregationCandidate(
                    parent_id=parent_id,
                    parent_text=parent_text,
                    children=children,
                    num_children=len(children),
                    detection_strategy="parent_child"
                ))

        return candidates

    def _find_cross_references(self) -> List[AggregationCandidate]:
        """Strategy 2: Find rules with explicit cross-section references"""

        candidates = []

        # Pattern for section references: "4.1.1.4", "4.1.1.4(1)", "4.1.1.4(1) ①"
        ref_pattern = r'\d+\.\d+\.\d+\.\d+(?:\(\d+\))?(?:\s*[①-⑳])?'

        for rule in self.phase2_data['computational_rules']:
            text = rule['full_text']
            refs = re.findall(ref_pattern, text)

            if refs:
                # This rule references other sections - might be composite
                # Create a candidate with this rule as parent
                candidates.append(AggregationCandidate(
                    parent_id=rule['section_id'],
                    parent_text=text,
                    children=[rule],  # Single rule, but references others
                    num_children=1 + len(refs),  # Count references
                    detection_strategy="cross_ref"
                ))

        return candidates

    def _find_semantic_patterns(self) -> List[AggregationCandidate]:
        """Strategy 3: Find rules with Korean composite indicators"""

        candidates = []

        # Korean patterns indicating workflows
        composite_patterns = [
            r'구분하여.*각각.*산정',  # calculate separately
            r'이 두 값',  # these two values
            r'이 값을 합한',  # sum these values
            r'합한 값',  # summed value
        ]

        for rule in self.phase2_data['computational_rules']:
            text = rule['full_text']

            # Check if text contains composite indicators
            for pattern in composite_patterns:
                if re.search(pattern, text):
                    # This rule has semantic composite indicators
                    candidates.append(AggregationCandidate(
                        parent_id=rule['section_id'],
                        parent_text=text,
                        children=[rule],
                        num_children=1,
                        detection_strategy="semantic_pattern"
                    ))
                    break  # Only add once per rule

        return candidates

    def _deduplicate_candidates(self, candidates: List[AggregationCandidate]) -> List[AggregationCandidate]:
        """Remove duplicate candidates by parent_id, keeping the most complete"""

        # Group by parent_id
        grouped = defaultdict(list)
        for cand in candidates:
            grouped[cand.parent_id].append(cand)

        # For each parent, keep the one with most children
        unique = []
        for parent_id, cands in grouped.items():
            best = max(cands, key=lambda c: c.num_children)
            unique.append(best)

        return unique

    def _create_analysis_prompt(self, candidate: AggregationCandidate) -> str:
        """Create LLM prompt for semantic analysis"""

        # Format children text
        children_text = ""
        for i, child in enumerate(candidate.children, 1):
            child_id = child['section_id']
            child_text = child['full_text']
            children_text += f"{i}. {child_id}:\n   {child_text}\n\n"

        prompt = f"""You are analyzing Korean building code (KDS) document structure.

Given this section with potential child rules, determine if they should be treated as a COMPOSITE rule (workflow/dependency) or INDEPENDENT rules (alternatives/separate procedures).

PARENT SECTION: {candidate.parent_id}
Detection Strategy: {candidate.detection_strategy}
Parent Context: {candidate.parent_text}

CHILDREN/RELATED RULES ({candidate.num_children} total):
{children_text}

ANALYSIS TASK:

Look for Korean semantic patterns that indicate the rules form a COMPOSITE workflow:

1. **Dependency indicators**:
   - "구분하여...각각 산정한 다음" (calculate separately, then...)
   - "합한 값" / "더한 값" (sum of values)
   - "이 두 값" / "이들 값" (these values)
   - One rule explicitly referencing calculations from other rules

2. **Workflow indicators**:
   - Parent says to combine/sum/process results
   - Children define the components mentioned in parent
   - Sequential calculation steps

3. **Independence indicators**:
   - "경우는" / "경우에는" (in the case of) - conditional branches
   - Different material types (RC vs PC vs PHC) - alternatives
   - "또는" (or) - options
   - Each rule is self-contained

4. **Cross-reference patterns**:
   - Explicit section references like "4.1.1.4(1) ① 및 ②를 고려하여"
   - "따른다" (follow/according to) pointing to other sections

RESPOND IN JSON FORMAT:
{{
    "classification": "COMPOSITE" or "INDEPENDENT",
    "confidence": "HIGH" or "MEDIUM" or "LOW",
    "reasoning": "Brief explanation in English (2-3 sentences)",
    "workflow_description": "If COMPOSITE, describe the workflow. Otherwise empty string.",
    "korean_evidence": ["Quote 1 from Korean text", "Quote 2", ...]
}}

Be strict: Only classify as COMPOSITE if there's clear evidence that one rule references/depends on others.
"""
        return prompt

    def analyze_candidate(self, candidate: AggregationCandidate) -> AggregationAnalysisResult:
        """Analyze a single candidate using LLM"""

        print(f"\n📊 Analyzing: {candidate.parent_id} ({candidate.num_children} children, {candidate.detection_strategy})")

        prompt = self._create_analysis_prompt(candidate)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert in Korean building code document analysis."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"},
                temperature=0.1
            )

            result_json = json.loads(response.choices[0].message.content)

            result = AggregationAnalysisResult(
                parent_id=candidate.parent_id,
                classification=result_json['classification'],
                confidence=result_json['confidence'],
                reasoning=result_json['reasoning'],
                workflow_description=result_json.get('workflow_description', ''),
                korean_evidence=result_json.get('korean_evidence', [])
            )

            print(f"   Classification: {result.classification} ({result.confidence} confidence)")
            print(f"   Reasoning: {result.reasoning[:80]}...")

            return result

        except Exception as e:
            print(f"   ❌ Error: {e}")
            return AggregationAnalysisResult(
                parent_id=candidate.parent_id,
                classification="ERROR",
                confidence="N/A",
                reasoning=f"Analysis failed: {str(e)}"
            )

    def analyze_all_candidates(self) -> Dict[str, Any]:
        """Run analysis on all candidates"""

        print("\n" + "="*80)
        print("EXPANDED SEMANTIC AGGREGATION ANALYSIS")
        print("="*80)

        candidates = self.find_all_aggregation_candidates()

        results = []
        for candidate in candidates:
            result = self.analyze_candidate(candidate)
            results.append({
                'parent_id': candidate.parent_id,
                'num_children': candidate.num_children,
                'detection_strategy': candidate.detection_strategy,
                'children_ids': [c['section_id'] for c in candidate.children],
                'analysis': asdict(result)
            })

        # Calculate statistics
        total = len(results)
        composite = sum(1 for r in results if r['analysis']['classification'] == 'COMPOSITE')
        independent = sum(1 for r in results if r['analysis']['classification'] == 'INDEPENDENT')
        high_conf = sum(1 for r in results if r['analysis']['confidence'] == 'HIGH')

        total_rules_affected = sum(r['num_children'] for r in results if r['analysis']['classification'] == 'COMPOSITE')

        summary = {
            'total_candidates_analyzed': total,
            'composite_workflows': composite,
            'independent_rules': independent,
            'high_confidence_results': high_conf,
            'total_rules_affected': total_rules_affected,
            'detailed_results': results
        }

        # Print summary
        print("\n" + "="*80)
        print("ANALYSIS COMPLETE")
        print("="*80)
        print(f"\n📊 Summary:")
        print(f"   Total candidates analyzed: {total}")
        print(f"   Composite workflows: {composite} ({composite/total*100:.1f}%)")
        print(f"   Independent rules: {independent} ({independent/total*100:.1f}%)")
        print(f"   High confidence: {high_conf} ({high_conf/total*100:.1f}%)")
        print(f"   Total rules affected by composites: {total_rules_affected}")

        # Decision guidance
        print(f"\n🚦 DECISION GUIDANCE:")
        if composite >= 6:
            print(f"   ✅ RECOMMEND: Implement Phase 5 (≥6 composites detected)")
            print(f"   Impact: Significant codebase reduction (~{(total_rules_affected-composite)/75*100:.1f}%)")
        elif composite >= 4:
            print(f"   ⚠️  BORDERLINE: {composite} composites detected")
            print(f"   Impact: Moderate reduction (~{(total_rules_affected-composite)/75*100:.1f}%)")
            print(f"   Judgment call - consider quality of detected composites")
        else:
            print(f"   ❌ INSUFFICIENT: Only {composite} composites detected")
            print(f"   Recommendation: Keep as Discussion demonstration")

        return summary


def main():
    """Run expanded semantic aggregation analysis"""

    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found")
        return

    detector = ExpandedSemanticAggregationDetector(api_key=api_key)
    summary = detector.analyze_all_candidates()

    # Save results
    output_dir = Path(__file__).parent / 'results'
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / 'expanded_semantic_aggregation_analysis.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Results saved to: {output_file}")


if __name__ == "__main__":
    main()
