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
    def check_concrete_design_strength(self, allowable_stress: float, concrete_design_strength: float) -> tomok.RuleUnitResult:
        '''말뚝본체의 전부 또는 일부의 콘크리트가 물 또는 흙탕물 중에 타설될 경우는 콘크리트 설계기준강도의 20% 이하

        Args:
            allowable_stress (float): 허용응력
            concrete_design_strength (float): 콘크리트 설계기준강도

        Returns:
            is_valid (bool): 허용응력이 콘크리트 설계기준강도의 20% 이하인지 여부
        '''
        assert isinstance(allowable_stress, float)
        assert isinstance(concrete_design_strength, float)

        # Check if allowable stress is less than or equal to 20% of concrete design strength
        is_valid = allowable_stress <= concrete_design_strength * 0.2

        return tomok.RuleUnitResult(
            result_variables={
                "is_valid": is_valid
            }
        )