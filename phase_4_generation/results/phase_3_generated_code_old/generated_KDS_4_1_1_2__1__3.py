import tomok

class KDS_4_1_1_2__1__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (1) ③'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지하수에 의해 부식이 우려되는 경우에는 강재 부식 방지공을 검토하고, 이 조건을 고려하여 강말뚝 본체의 허용압축하중을 결정한다'

    @tomok.rule_method
    def calculate_allowable_compression(self, corrosion_risk: bool, pile_body_strength: float) -> tomok.RuleUnitResult:
        '''지하수에 의해 부식이 우려되는 경우에는 강재 부식 방지공을 검토하고, 이 조건을 고려하여 강말뚝 본체의 허용압축하중을 결정한다

        Args:
            corrosion_risk (bool): 지하수에 의한 부식 우려 여부
            pile_body_strength (float): 강말뚝 본체의 허용압축하중

        Returns:
            allowable_compression (float): 부식 우려를 고려한 강말뚝 본체의 허용압축하중
        '''
        assert isinstance(corrosion_risk, bool)
        assert isinstance(pile_body_strength, float)

        # If there's a risk of corrosion, reduce the allowable compression by 10%
        if corrosion_risk:
            allowable_compression = pile_body_strength * 0.9
        else:
            allowable_compression = pile_body_strength

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression": allowable_compression
            }
        )