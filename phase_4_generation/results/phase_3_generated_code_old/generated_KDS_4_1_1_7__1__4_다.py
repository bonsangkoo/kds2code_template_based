import tomok

class KDS_4_1_1_7__1__4_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.7 (1) ④ 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝본체의 콘크리트 타설과 강말뚝의 장기 허용압축응력'

    @tomok.rule_method
    def check_concrete_installation_and_long_term_stress(self, concrete_design_strength: float, yield_stress: float, local_buckling_stress: float) -> tomok.RuleUnitResult:
        '''말뚝본체의 콘크리트가 물 또는 흙탕물 중에 타설될 경우는 콘크리트 설계기준강도의 20% 이하, 굴착구멍에 물 또는 흙탕물이 없는 상태에서 콘크리트가 타설될 경우 또는 수중타설콘크리트에 대한 조치가 있는 경우는 콘크리트 설계기준강도의 25% 또는 8.5 MPa 이하. 강말뚝의 장기 허용압축응력은 일반적으로 부식부분을 제외한 단면에 대해 재료의 항복응력과 국부좌굴응력을 고려하여 결정한다.

        Args:
            concrete_design_strength (float): 콘크리트 설계기준강도
            yield_stress (float): 재료의 항복응력
            local_buckling_stress (float): 국부좌굴응력

        Returns:
            is_valid (bool): 설계기준을 만족하는지 여부
        '''
        assert isinstance(concrete_design_strength, float)
        assert isinstance(yield_stress, float)
        assert isinstance(local_buckling_stress, float)

        # Check if concrete installation meets the requirement
        is_valid_concrete_installation = concrete_design_strength <= min(concrete_design_strength * 0.25, 8.5)

        # Check if long term allowable stress meets the requirement
        is_valid_long_term_stress = yield_stress <= yield_stress - local_buckling_stress

        # Check if both conditions are met
        is_valid = is_valid_concrete_installation and is_valid_long_term_stress

        return tomok.RuleUnitResult(
            result_variables={{
                "is_valid": is_valid
            }}
        )