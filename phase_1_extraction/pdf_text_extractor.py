#!/usr/bin/env python3
"""
PDF Text Extractor - Conventional Extraction (No Vision API)

Extracts raw text from PDF using pdfplumber
Includes inline page contamination removal
"""

import re
from pathlib import Path
from typing import Dict, Any, List
import pdfplumber


class PDFTextExtractor:
    """Extract text from PDF using conventional methods"""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.page_patterns = config.get('extraction', {}).get('page_patterns', [
            r'\[?Page\s*\d+\]?',
            r'\[?페이지\s*\d+\]?',
            r'\[\s*Page\s*\d+\s*\]'
        ])

    def extract_text(self, pdf_path: str) -> Dict[str, Any]:
        """
        Extract text from PDF with inline page contamination removal

        Returns:
            {
                'full_text': str,
                'pages': List[{page_num, text}],
                'total_pages': int,
                'chars_removed': int,  # Page contamination cleanup
                'extraction_method': 'pdfplumber'
            }
        """
        print(f"📄 Extracting text from PDF: {pdf_path}")

        pdf_path = Path(pdf_path)
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        pages_data = []
        total_chars_removed = 0

        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            print(f"   Total pages: {total_pages}")

            for i, page in enumerate(pdf.pages, 1):
                # Extract text from page
                page_text = page.extract_text()

                if page_text:
                    # Remove page contamination inline
                    cleaned_text, chars_removed = self._remove_page_contamination(page_text)
                    total_chars_removed += chars_removed

                    if chars_removed > 0:
                        print(f"   Page {i}: Removed {chars_removed} chars (page contamination)")

                    pages_data.append({
                        'page_num': i,
                        'text': cleaned_text,
                        'original_length': len(page_text),
                        'cleaned_length': len(cleaned_text)
                    })

        # Combine all pages
        full_text = '\n\n'.join(p['text'] for p in pages_data)

        print(f"✅ Extraction complete:")
        print(f"   Total pages processed: {len(pages_data)}")
        print(f"   Total characters: {len(full_text):,}")
        print(f"   Page contamination removed: {total_chars_removed} chars")

        return {
            'full_text': full_text,
            'pages': pages_data,
            'total_pages': total_pages,
            'chars_removed': total_chars_removed,
            'extraction_method': 'pdfplumber',
            'pdf_path': str(pdf_path)
        }

    def _remove_page_contamination(self, text: str) -> tuple[str, int]:
        """
        Remove page number patterns from text

        Returns:
            (cleaned_text, chars_removed)
        """
        original_len = len(text)

        # Apply all page contamination patterns
        cleaned = text
        for pattern in self.page_patterns:
            cleaned = re.sub(pattern, '', cleaned, flags=re.IGNORECASE)

        # Clean up extra whitespace
        cleaned = re.sub(r'\n\s*\n\s*\n+', '\n\n', cleaned)
        cleaned = cleaned.strip()

        chars_removed = original_len - len(cleaned)
        return cleaned, chars_removed

    def extract_with_layout_preservation(self, pdf_path: str) -> Dict[str, Any]:
        """
        Extract text while attempting to preserve layout structure
        (Useful for understanding visual hierarchy)
        """
        pdf_path = Path(pdf_path)

        with pdfplumber.open(pdf_path) as pdf:
            layout_data = []

            for i, page in enumerate(pdf.pages, 1):
                # Extract with layout
                page_text = page.extract_text(layout=True)

                if page_text:
                    cleaned_text, _ = self._remove_page_contamination(page_text)
                    layout_data.append({
                        'page_num': i,
                        'text_with_layout': cleaned_text
                    })

        return {
            'pages_with_layout': layout_data,
            'extraction_method': 'pdfplumber_layout'
        }


def main():
    """Test PDF extraction"""
    import yaml
    import sys

    # Load config
    config_path = Path(__file__).parent.parent / 'config' / 'kds_11_50_15_config.yaml'
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    # Get PDF path
    pdf_path = Path(__file__).parent.parent / config['document']['pdf_path']

    # Extract
    extractor = PDFTextExtractor(config)
    result = extractor.extract_text(str(pdf_path))

    # Save to file
    output_dir = Path(__file__).parent.parent / 'results' / 'extraction'
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / 'kds_11_50_15_raw_text.txt'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(result['full_text'])

    print(f"\n💾 Saved raw text to: {output_file}")
    print(f"\n📊 Extraction Statistics:")
    print(f"   Method: {result['extraction_method']}")
    print(f"   Total pages: {result['total_pages']}")
    print(f"   Total chars: {len(result['full_text']):,}")
    print(f"   Contamination removed: {result['chars_removed']} chars")

    # Show first 500 chars
    print(f"\n📝 First 500 characters:")
    print(result['full_text'][:500])


if __name__ == '__main__':
    main()
