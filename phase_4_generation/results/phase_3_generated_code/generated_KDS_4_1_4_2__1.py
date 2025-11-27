import tomok

class KDS_4_1_4_2__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.4.2 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '기성콘크리트말뚝의 장기 허용압축응력과 단기 허용압축응력'

    @tomok.rule_method
    def calculate_allowable_stress(self, design_strength: float) -> tomok.RuleUnitResult:
        '''기성콘크리트말뚝의 장기 허용압축응력과 단기 허용압축응력을 계산한다.

        Args:
            design_strength (float): 콘크리트 설계기준강도

        Returns:
            long_term_stress (float): 장기 허용압축응력
            short_term_stress (float): 단기 허용압축응력
        '''
        assert isinstance(design_strength, float)

        # 장기 허용압축응력은 설계기준강도의 최대 1/4까지를 적용
        long_term_stress = design_strength * 0.25

        # 단기 허용압축응력은 장기 허용압축응력의 1.5배로 한다
        short_term_stress = long_term_stress * 1.5

        return tomok.RuleUnitResult(
            result_variables={
                "long_term_stress": long_term_stress,
                "short_term_stress": short_term_stress
            }
        )