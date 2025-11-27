#!/usr/bin/env python3
"""
Phase 5: Semantic Aggregation Detector

Demonstrates LLM's superior semantic understanding of Korean building code text
by detecting composite rules that manual approaches would miss.

This is a DEMONSTRATION of capability, not a pipeline modification.
Total rule count remains at 75.
"""

import os
import sys
import json
from pathlib import Path
from typing import List, Dict, Any
from openai import OpenAI
from dataclasses import dataclass, asdict


@dataclass
class AggregationCandidate:
    """A group of rules that might form a composite"""
    parent_id: str
    parent_text: str
    children: List[Dict[str, Any]]
    num_children: int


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


class SemanticAggregationDetector:
    """Detects composite rules using LLM semantic analysis"""

    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-2024-08-06"

        # Load data
        self.phase0_data = self._load_phase0()
        self.phase2_data = self._load_phase2()

        print("📚 Semantic Aggregation Detector initialized")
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

    def find_aggregation_candidates(self) -> List[AggregationCandidate]:
        """Find groups of rules that might need aggregation"""

        print("\n🔍 Searching for aggregation candidates...")

        # Group children by parent
        from collections import defaultdict
        parent_groups = defaultdict(list)

        for rule in self.phase2_data['computational_rules']:
            parent = rule.get('parent_section_id', '')
            if parent:
                parent_groups[parent].append(rule)

        # Find candidates (2+ children with circles)
        candidates = []

        for parent_id, children in parent_groups.items():
            if len(children) >= 2:
                # Check if they have circle numbers
                has_circles = any('①' in c['section_id'] or '②' in c['section_id'] or
                                 '③' in c['section_id'] or '④' in c['section_id']
                                 for c in children)

                if has_circles:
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
                        num_children=len(children)
                    ))

        print(f"   Found {len(candidates)} candidates with 2+ circle children")
        return candidates

    def _create_analysis_prompt(self, candidate: AggregationCandidate) -> str:
        """Create LLM prompt for semantic analysis"""

        # Format children text
        children_text = ""
        for child in candidate.children:
            # Extract circle number from section_id (e.g., "4.1.1.2 (3) ①" -> "①")
            circle = child['section_id'].split()[-1]
            children_text += f"{circle}: {child['full_text']}\n\n"

        prompt = f"""You are analyzing Korean building code (KDS) document structure.

Given this paragraph with numbered circles (①②③④), determine if they should be treated as a COMPOSITE rule (workflow/dependency) or INDEPENDENT rules (alternatives/separate procedures).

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
{{
    "classification": "COMPOSITE" or "INDEPENDENT",
    "confidence": "HIGH" or "MEDIUM" or "LOW",
    "reasoning": "Brief explanation in English (2-3 sentences)",
    "workflow_description": "If COMPOSITE, describe the workflow. Otherwise empty string.",
    "korean_evidence": ["Quote 1 from Korean text", "Quote 2", ...]
}}

Be strict: Only classify as COMPOSITE if there's clear evidence that one circle references/depends on others.
"""
        return prompt

    def analyze_candidate(self, candidate: AggregationCandidate) -> AggregationAnalysisResult:
        """Analyze a single candidate using LLM"""

        print(f"\n📊 Analyzing: {candidate.parent_id} ({candidate.num_children} children)")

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
        print("PHASE 5: SEMANTIC AGGREGATION ANALYSIS")
        print("="*80)

        candidates = self.find_aggregation_candidates()

        results = []
        for candidate in candidates:
            result = self.analyze_candidate(candidate)
            results.append({
                'parent_id': candidate.parent_id,
                'num_children': candidate.num_children,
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

        return summary


def main():
    """Run semantic aggregation analysis"""

    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found")
        return

    detector = SemanticAggregationDetector(api_key=api_key)
    summary = detector.analyze_all_candidates()

    # Save results
    output_dir = Path(__file__).parent / 'results'
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / 'semantic_aggregation_analysis.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Results saved to: {output_file}")


if __name__ == "__main__":
    main()
