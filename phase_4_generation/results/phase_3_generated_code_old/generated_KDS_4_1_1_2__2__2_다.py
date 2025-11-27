import tomok

class KDS_4_1_1_2__2__2_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (2) ② 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지하수에 의한 부식 방지공 검토 및 말뚝 본체의 허용압축하중 결정'

    @tomok.rule_method
    def check_corrosion_and_determine_allowable_compression(self, corrosion_risk: bool, pile_body_allowable_compression: float) -> tomok.RuleUnitResult:
        '''지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 검토하여야 하며, 이 조건을 고려하여 말뚝 본체의 허용압축하중을 결정한다

        Args:
            corrosion_risk (bool): 지하수에 의한 부식 우려 여부
            pile_body_allowable_compression (float): 말뚝 본체의 허용압축하중

        Returns:
            corrosion_checked (bool): 부식 방지공 검토 여부
        '''
        assert isinstance(corrosion_risk, bool)
        assert isinstance(pile_body_allowable_compression, float)

        # If there is a risk of corrosion, corrosion prevention measures should be reviewed
        corrosion_checked = corrosion_risk

        return tomok.RuleUnitResult(
            result_variables={
                "corrosion_checked": corrosion_checked,
                "pile_body_allowable_compression": pile_body_allowable_compression
            }
        )