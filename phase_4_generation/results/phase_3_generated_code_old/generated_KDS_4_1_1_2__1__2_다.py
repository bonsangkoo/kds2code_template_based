import tomok

class KDS_4_1_1_2__1__2_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (1) ② 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지하수에 의해 부식이 우려되는 경우 강말뚝 본체의 허용압축하중 결정'

    @tomok.rule_method
    def calculate_allowable_compression_load(self, corrosion_prevention: bool, allowable_compression_load: float) -> tomok.RuleUnitResult:
        '''지하수에 의해 부식이 우려되는 경우에는 강재 부식 방지공을 검토하고, 이 조건을 고려하여 강말뚝 본체의 허용압축하중을 결정한다

        Args:
            corrosion_prevention (bool): 강재 부식 방지공 검토 여부
            allowable_compression_load (float): 강말뚝 본체의 허용압축하중

        Returns:
            allowable_compression_load (float): 부식 방지공을 고려한 강말뚝 본체의 허용압축하중
        '''
        assert isinstance(corrosion_prevention, bool)
        assert isinstance(allowable_compression_load, float)

        # If corrosion prevention measures are in place, the allowable compression load does not change
        if corrosion_prevention:
            return tomok.RuleUnitResult(
                result_variables={
                    "allowable_compression_load": allowable_compression_load
                }
            )

        # If corrosion prevention measures are not in place, the allowable compression load is reduced by 10%
        else:
            allowable_compression_load *= 0.9
            return tomok.RuleUnitResult(
                result_variables={
                    "allowable_compression_load": allowable_compression_load
                }
            )