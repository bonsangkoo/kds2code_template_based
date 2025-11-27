import tomok

class KDS_4_1_4_4__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.4.4 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '강말뚝의 장기 허용압축응력'

    @tomok.rule_method
    def calculate_long_term_allowable_stress(self, yield_stress: float, local_buckling_stress: float) -> tomok.RuleUnitResult:
        '''강말뚝의 장기 허용압축응력은 일반적으로 부식부분을 제외한 단면에 대해 재료의 항복응력과 국부좌굴응력을 고려하여 결정한다.

        Args:
            yield_stress (float): 재료의 항복응력
            local_buckling_stress (float): 국부좌굴응력

        Returns:
            long_term_allowable_stress (float): 강말뚝의 장기 허용압축응력
        '''
        assert isinstance(yield_stress, float)
        assert isinstance(local_buckling_stress, float)

        # Implement the computational logic from the Korean text
        long_term_allowable_stress = min(yield_stress, local_buckling_stress)

        return tomok.RuleUnitResult(
            result_variables={
                "long_term_allowable_stress": long_term_allowable_stress
            }
        )