import tomok

class KDS_4_1_4_4__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.4.4 (3)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '단기 허용압축응력'

    @tomok.rule_method
    def calculate_short_term_allowable_compression_stress(self, long_term_allowable_compression_stress: float) -> tomok.RuleUnitResult:
        '''단기 허용압축응력은 장기 허용압축응력의 1.5배로 한다.

        Args:
            long_term_allowable_compression_stress (float): 장기 허용압축응력

        Returns:
            short_term_allowable_compression_stress (float): 단기 허용압축응력
        '''
        assert isinstance(long_term_allowable_compression_stress, float)

        # Implement the computational logic from the Korean text
        short_term_allowable_compression_stress = long_term_allowable_compression_stress * 1.5

        return tomok.RuleUnitResult(
            result_variables={
                "short_term_allowable_compression_stress": short_term_allowable_compression_stress
            }
        )