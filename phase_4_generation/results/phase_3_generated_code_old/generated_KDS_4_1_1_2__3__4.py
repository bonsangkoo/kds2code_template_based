import tomok

class KDS_4_1_1_2__3__4(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (3) ④'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 고려하여 말뚝 본체의 허용압축하중을 결정한다.'

    @tomok.rule_method
    def calculate_allowable_compression(self, pile_body_allowable_compression: float, corrosion_prevention: bool) -> tomok.RuleUnitResult:
        '''지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 고려하여 말뚝 본체의 허용압축하중을 결정한다.

        Args:
            pile_body_allowable_compression (float): 말뚝 본체의 허용압축하중
            corrosion_prevention (bool): 부식 방지공의 존재 여부

        Returns:
            pile_body_allowable_compression (float): 부식 방지공을 고려한 말뚝 본체의 허용압축하중
        '''
        assert isinstance(pile_body_allowable_compression, float)
        assert isinstance(corrosion_prevention, bool)

        # If corrosion prevention measures are in place, the allowable compression remains the same
        if corrosion_prevention:
            pile_body_allowable_compression = pile_body_allowable_compression
        # If there are no corrosion prevention measures, the allowable compression is reduced by 20%
        else:
            pile_body_allowable_compression = pile_body_allowable_compression * 0.8

        return tomok.RuleUnitResult(
            result_variables={
                "pile_body_allowable_compression": pile_body_allowable_compression
            }
        )