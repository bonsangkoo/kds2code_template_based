import tomok

class KDS_4_1_1_2__2__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (2) ③'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 검토하여야 하며, 이 조건을 고려하여 말뚝 본체의 허용압축하중을 결정한다'

    @tomok.rule_method
    def check_corrosion_and_calculate_allowable_load(self, pile_body_compression: float, corrosion_protection: bool) -> tomok.RuleUnitResult:
        '''지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 검토하여야 하며, 이 조건을 고려하여 말뚝 본체의 허용압축하중을 결정한다

        Args:
            pile_body_compression (float): 말뚝 본체의 허용압축하중
            corrosion_protection (bool): 부식 방지공이 있는지 여부

        Returns:
            allowable_load (float): 부식 방지공을 고려한 말뚝 본체의 허용압축하중
        '''
        assert isinstance(pile_body_compression, float)
        assert isinstance(corrosion_protection, bool)

        # If corrosion protection is not present, reduce the allowable load
        if not corrosion_protection:
            allowable_load = pile_body_compression * 0.8  # Assume a 20% reduction
        else:
            allowable_load = pile_body_compression

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_load": allowable_load
            }
        )