import tomok

class KDS_4_1_4_3__1__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.4.3 (1) ①'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝본체의 콘크리트 설계기준강도'

    @tomok.rule_method
    def check_concrete_strength(self, concrete_strength: float, design_strength: float) -> tomok.RuleUnitResult:
        '''말뚝본체의 전부 또는 일부의 콘크리트가 물 또는 흙탕물 중에 타설될 경우는 콘크리트 설계기준강도의 20% 이하

        Args:
            concrete_strength (float): 말뚝본체의 콘크리트 강도
            design_strength (float): 콘크리트 설계기준강도

        Returns:
            is_valid (bool): 설계기준강도의 20% 이하인지 여부
        '''
        assert isinstance(concrete_strength, float)
        assert isinstance(design_strength, float)

        is_valid = concrete_strength <= design_strength * 0.2

        return tomok.RuleUnitResult(
            result_variables={{
                "is_valid": is_valid
            }}
        )