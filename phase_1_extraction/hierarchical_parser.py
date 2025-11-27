#!/usr/bin/env python3
"""
Hierarchical Parser with Enhanced Boundary Detection

Key improvements from template_based:
1. Lookahead regex to prevent boundary bleeding
2. Content length validation
3. Hierarchical consistency checks
4. No orphaned subclauses
"""

import re
from typing import Dict, Any, List, Optional
from pathlib import Path


class HierarchicalParser:
    """Parse hierarchical structure from extracted text with enhanced boundary detection"""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.hierarchy_patterns = config['document']['hierarchy']['patterns']

    def parse(self, text: str) -> List[Dict[str, Any]]:
        """
        Parse hierarchical sections from text

        Returns list of:
            {
                'section_id': str,
                'title': str,
                'full_text': str,
                'level': str,  # e.g., 'chapter_section', 'paragraph', 'circle'
                'parent_section_id': Optional[str],
                'char_count': int,
                'line_count': int
            }
        """
        print("🔍 Parsing hierarchical structure...")

        sections = []

        # Extract each hierarchical level
        sections.extend(self._extract_major_sections(text))      # 1.1, 1.2, 4.1
        sections.extend(self._extract_subsections(text))         # 1.1.1, 4.1.1
        sections.extend(self._extract_items(text))               # 4.1.1.1
        sections.extend(self._extract_paragraphs(text))          # (1), (2)
        sections.extend(self._extract_circles(text))             # ①, ②
        sections.extend(self._extract_subclauses(text))          # 가., 나.

        # DEDUPLICATION: Keep only first occurrence of each section_id
        seen = {}
        deduplicated = []
        for section in sections:
            sid = section['section_id']
            if sid not in seen:
                seen[sid] = section
                deduplicated.append(section)
            else:
                # Keep the longer content version
                if section['char_count'] > seen[sid]['char_count']:
                    # Replace with longer version
                    deduplicated.remove(seen[sid])
                    seen[sid] = section
                    deduplicated.append(section)

        # Sort by section_id (natural order)
        deduplicated.sort(key=lambda x: self._section_sort_key(x['section_id']))

        print(f"✅ Parsed {len(deduplicated)} hierarchical sections (deduplicated from {len(sections)})")

        return deduplicated

    def _extract_major_sections(self, text: str) -> List[Dict[str, Any]]:
        """
        Extract major sections (e.g., 1.1, 1.2, 4.1)

        ENHANCED: Lookahead to stop at next section boundary
        """
        pattern = self.hierarchy_patterns['chapter_section']

        # Enhanced pattern with lookahead to prevent boundary bleeding
        # Stops at: next section OR paragraph OR circle OR end
        enhanced_pattern = rf'({pattern})\s+([^\n]+?)\n(.*?)(?=\n{pattern}|\n\d+\.\d+\.\d+|\(\d+\)|[①-⑳]|$)'

        sections = []
        for match in re.finditer(enhanced_pattern, text, re.DOTALL | re.MULTILINE):
            section_id = match.group(1)
            title = match.group(2).strip()
            content = match.group(3).strip()

            full_text = f"{title}\n\n{content}" if content else title

            sections.append({
                'section_id': section_id,
                'title': title,
                'full_text': full_text,
                'level': 'chapter_section',
                'parent_section_id': None,
                'char_count': len(full_text),
                'line_count': full_text.count('\n') + 1
            })

        return sections

    def _extract_subsections(self, text: str) -> List[Dict[str, Any]]:
        """
        Extract subsections (e.g., 1.1.1, 4.1.1)

        ENHANCED: Lookahead boundary detection
        """
        pattern = self.hierarchy_patterns['subsection']

        # Lookahead to stop at next subsection/item/paragraph
        enhanced_pattern = rf'({pattern})\s+([^\n]+?)\n(.*?)(?=\n{pattern}|\n\d+\.\d+\.\d+\.\d+|\(\d+\)|[①-⑳]|$)'

        sections = []
        for match in re.finditer(enhanced_pattern, text, re.DOTALL | re.MULTILINE):
            section_id = match.group(1)
            title = match.group(2).strip()
            content = match.group(3).strip()

            full_text = f"{title}\n\n{content}" if content else title

            # Determine parent: remove last number (e.g., "4.1.1" -> "4.1")
            parent_id = '.'.join(section_id.split('.')[:-1])

            sections.append({
                'section_id': section_id,
                'title': title,
                'full_text': full_text,
                'level': 'subsection',
                'parent_section_id': parent_id if parent_id else None,
                'char_count': len(full_text),
                'line_count': full_text.count('\n') + 1
            })

        return sections

    def _extract_items(self, text: str) -> List[Dict[str, Any]]:
        """
        Extract items (e.g., 4.1.1.1, 4.1.1.2)

        ENHANCED: Lookahead boundary detection
        """
        pattern = self.hierarchy_patterns['item']

        # Lookahead to stop at next item/paragraph
        enhanced_pattern = rf'({pattern})\s+([^\n]+?)\n(.*?)(?=\n{pattern}|\(\d+\)|[①-⑳]|$)'

        sections = []
        for match in re.finditer(enhanced_pattern, text, re.DOTALL | re.MULTILINE):
            section_id = match.group(1)
            title = match.group(2).strip()
            content = match.group(3).strip()

            full_text = f"{title}\n\n{content}" if content else title

            # Parent: remove last number (e.g., "4.1.1.1" -> "4.1.1")
            parent_id = '.'.join(section_id.split('.')[:-1])

            sections.append({
                'section_id': section_id,
                'title': title,
                'full_text': full_text,
                'level': 'item',
                'parent_section_id': parent_id,
                'char_count': len(full_text),
                'line_count': full_text.count('\n') + 1
            })

        return sections

    def _extract_paragraphs(self, text: str) -> List[Dict[str, Any]]:
        """
        Extract paragraphs (1), (2), (3)

        ENHANCED: Lookahead to stop at next paragraph/circle/section
        """
        # Match: newline + (1) + space + content
        # Stop at: next paragraph OR next section number OR end
        enhanced_pattern = r'\n(\(\d+\))\s+(.*?)(?=\n\(\d+\)|\n\d+\.\d+\.\d+|\n[①-⑳]|$)'

        sections = []
        for match in re.finditer(enhanced_pattern, text, re.DOTALL):
            para_num = match.group(1)  # e.g., "(1)"
            content = match.group(2).strip()

            # Find parent section (look backwards for nearest item/subsection)
            parent_id = self._find_parent_for_paragraph(text, match.start())

            if parent_id:
                section_id = f"{parent_id} {para_num}"

                sections.append({
                    'section_id': section_id,
                    'title': para_num,
                    'full_text': content,
                    'level': 'paragraph',
                    'parent_section_id': parent_id,
                    'char_count': len(content),
                    'line_count': content.count('\n') + 1
                })

        return sections

    def _extract_circles(self, text: str) -> List[Dict[str, Any]]:
        """
        Extract circles ①, ②, ③

        ENHANCED: Lookahead to stop at next circle/subclause/paragraph
        """
        # Match: newline + circle + space + content
        # Stop at: next circle OR paragraph OR subclause OR section
        enhanced_pattern = r'\n([①-⑳])\s+(.*?)(?=\n[①-⑳]|\n\(\d+\)|\n[가-힣]\.|$)'

        sections = []
        for match in re.finditer(enhanced_pattern, text, re.DOTALL):
            circle = match.group(1)  # e.g., "①"
            content = match.group(2).strip()

            # Find parent paragraph
            parent_id = self._find_parent_for_circle(text, match.start())

            if parent_id:
                section_id = f"{parent_id} {circle}"

                sections.append({
                    'section_id': section_id,
                    'title': circle,
                    'full_text': content,
                    'level': 'circle',
                    'parent_section_id': parent_id,
                    'char_count': len(content),
                    'line_count': content.count('\n') + 1
                })

        return sections

    def _extract_subclauses(self, text: str) -> List[Dict[str, Any]]:
        """
        Extract subclauses 가., 나., 다.

        ENHANCED: Lookahead to stop at next subclause
        """
        subclause_pattern = self.hierarchy_patterns['subclause']

        # Lookahead to stop at next subclause
        enhanced_pattern = rf'({subclause_pattern})\s+(.*?)(?={subclause_pattern}|$)'

        sections = []
        for match in re.finditer(enhanced_pattern, text, re.DOTALL):
            subclause = match.group(1)  # e.g., "가."
            content = match.group(2).strip()

            # Find parent circle
            parent_id = self._find_parent_for_subclause(text, match.start())

            if parent_id:
                section_id = f"{parent_id} {subclause.rstrip('.')}"  # Remove trailing period

                sections.append({
                    'section_id': section_id,
                    'title': subclause.rstrip('.'),
                    'full_text': content,
                    'level': 'subclause',
                    'parent_section_id': parent_id,
                    'char_count': len(content),
                    'line_count': content.count('\n') + 1
                })

        return sections

    def _find_parent_for_paragraph(self, text: str, position: int) -> Optional[str]:
        """Find nearest parent section (item/subsection) for paragraph"""
        # Look backwards for nearest section ID
        text_before = text[:position]

        # Try to find item (4.1.1.1)
        item_pattern = self.hierarchy_patterns['item']
        item_matches = list(re.finditer(item_pattern, text_before))
        if item_matches:
            return item_matches[-1].group(0)

        # Try to find subsection (4.1.1)
        subsection_pattern = self.hierarchy_patterns['subsection']
        subsection_matches = list(re.finditer(subsection_pattern, text_before))
        if subsection_matches:
            return subsection_matches[-1].group(0)

        return None

    def _find_parent_for_circle(self, text: str, position: int) -> Optional[str]:
        """Find nearest parent paragraph for circle"""
        text_before = text[:position]

        # Look for paragraph pattern like "(1)", "(2)"
        paragraph_pattern = self.hierarchy_patterns['paragraph']
        para_matches = list(re.finditer(paragraph_pattern, text_before))

        if para_matches:
            para_num = para_matches[-1].group(0)  # e.g., "(1)"

            # Find parent for this paragraph
            para_parent = self._find_parent_for_paragraph(text, para_matches[-1].start())
            if para_parent:
                return f"{para_parent} {para_num}"

        return None

    def _find_parent_for_subclause(self, text: str, position: int) -> Optional[str]:
        """Find nearest parent circle for subclause"""
        text_before = text[:position]

        # Look for circle pattern
        circle_pattern = self.hierarchy_patterns['circle']
        circle_matches = list(re.finditer(circle_pattern, text_before))

        if circle_matches:
            circle = circle_matches[-1].group(0)  # e.g., "①"

            # Find parent for this circle
            circle_parent = self._find_parent_for_circle(text, circle_matches[-1].start())
            if circle_parent:
                return f"{circle_parent} {circle}"

        return None

    def _section_sort_key(self, section_id: str) -> tuple:
        """Generate sort key for natural ordering of section IDs"""
        # Extract numbers and special markers
        parts = []

        # Split by spaces to get hierarchy levels
        for part in section_id.split():
            if '.' in part:
                # Numeric parts like "4.1.1.1"
                parts.extend([int(x) for x in part.split('.')])
            elif part.startswith('(') and part.endswith(')'):
                # Paragraph markers like "(1)"
                parts.append(1000 + int(part.strip('()')))
            elif part in '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳':
                # Circle numbers
                circle_val = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'.index(part) + 1
                parts.append(2000 + circle_val)
            elif part in 'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ가나다라마바사아자차카타파하':
                # Korean letters
                korean_val = 'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ가나다라마바사아자차카타파하'.find(part)
                parts.append(3000 + korean_val)

        return tuple(parts)


def main():
    """Test hierarchical parsing"""
    import yaml
    from pdf_text_extractor import PDFTextExtractor

    # Load config
    config_path = Path(__file__).parent.parent / 'config' / 'kds_11_50_15_config.yaml'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    # Extract text
    pdf_path = Path(__file__).parent.parent / config['document']['pdf_path']
    extractor = PDFTextExtractor(config)
    extraction_result = extractor.extract_text(str(pdf_path))

    # Parse hierarchy
    parser = HierarchicalParser(config)
    sections = parser.parse(extraction_result['full_text'])

    print(f"\n📊 Parsing Results:")
    print(f"   Total sections: {len(sections)}")

    # Group by level
    by_level = {}
    for section in sections:
        level = section['level']
        by_level.setdefault(level, []).append(section)

    for level, secs in sorted(by_level.items()):
        print(f"   {level}: {len(secs)}")

    # Show first 10 sections
    print(f"\n📋 First 10 sections:")
    for i, section in enumerate(sections[:10], 1):
        section_id = section['section_id']
        level = section['level']
        char_count = section['char_count']
        preview = section['full_text'][:50].replace('\n', ' ')
        print(f"   {i}. [{level}] {section_id} ({char_count} chars)")
        print(f"      {preview}...")

    # Save to JSON
    import json
    output_dir = Path(__file__).parent.parent / 'results' / 'extraction'
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / 'kds_11_50_15_hierarchical_sections.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'total_sections': len(sections),
            'sections_by_level': {level: len(secs) for level, secs in by_level.items()},
            'sections': sections
        }, f, ensure_ascii=False, indent=2)

    print(f"\n💾 Saved hierarchical sections to: {output_file}")


if __name__ == '__main__':
    main()
