import tomok

class KDS_4_1_1_2__3__3_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (3) ③ 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지하수에 의해 부식이 우려되는 경우의 말뚝 본체의 허용압축하중 결정'

    @tomok.rule_method
    def calculate_allowable_compression_load(self, piling_body_allowable_compression_load: float, corrosion_prevention_allowance: float) -> tomok.RuleUnitResult:
        '''지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 고려하여 말뚝 본체의 허용압축하중을 결정한다

        Args:
            piling_body_allowable_compression_load (float): 말뚝 본체의 허용압축하중
            corrosion_prevention_allowance (float): 부식 방지공

        Returns:
            allowable_compression_load (float): 부식 방지공을 고려한 말뚝 본체의 허용압축하중
        '''
        assert isinstance(piling_body_allowable_compression_load, float)
        assert isinstance(corrosion_prevention_allowance, float)

        # Implement the computational logic from the Korean text
        allowable_compression_load = piling_body_allowable_compression_load - corrosion_prevention_allowance

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression_load": allowable_compression_load
            }
        )