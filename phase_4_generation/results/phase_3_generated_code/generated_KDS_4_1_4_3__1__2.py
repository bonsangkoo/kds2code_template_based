import tomok

class KDS_4_1_4_3__1__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.4.3 (1) ②'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝본체 콘크리트 타설을 위한 굴착구멍에 물 또는 흙탕물이 없는 상태에서 콘크리트가 타설될 경우 또는 수중타설콘크리트에 대한 조치가 있는 경우는 콘크리트 설계기준강도의 25% 또는 8.5 MPa 이하'

    @tomok.rule_method
    def check_concrete_strength(self, concrete_strength: float) -> tomok.RuleUnitResult:
        '''말뚝본체 콘크리트 타설을 위한 굴착구멍에 물 또는 흙탕물이 없는 상태에서 콘크리트가 타설될 경우 또는 수중타설콘크리트에 대한 조치가 있는 경우는 콘크리트 설계기준강도의 25% 또는 8.5 MPa 이하

        Args:
            concrete_strength (float): 콘크리트 설계기준강도

        Returns:
            is_valid (bool): 설계기준강도가 25% 또는 8.5 MPa 이하인지 여부
        '''
        assert isinstance(concrete_strength, float)

        # Implement the computational logic from the Korean text
        max_allowed = min(concrete_strength * 0.25, 8.5)
        is_valid = concrete_strength <= max_allowed

        return tomok.RuleUnitResult(
            result_variables={{
                "is_valid": is_valid
            }}
        )