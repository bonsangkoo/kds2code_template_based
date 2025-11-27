import tomok

class KDS_4_1_4_2__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.4.2 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '콘크리트의 설계기준강도와 허용하중'

    @tomok.rule_method
    def check_and_calculate_design_strength_and_allowable_load(self, design_strength: float, pile_cross_section: float) -> tomok.RuleUnitResult:
        '''콘크리트의 설계기준강도는 35 MPa 이상으로 하고 허용하중은 말뚝의 최소단면으로결정한다.

        Args:
            design_strength (float): 콘크리트의 설계기준강도
            pile_cross_section (float): 말뚝의 최소단면

        Returns:
            meets_requirement (bool): 설계기준강도가 35 MPa 이상인지 여부
            allowable_load (float): 허용하중
        '''
        assert isinstance(design_strength, float)
        assert isinstance(pile_cross_section, float)

        # Validation: Check if design strength meets minimum
        meets_requirement = design_strength >= 35.0

        # Calculation: Calculate load using given strength (not modified)
        allowable_load = design_strength * pile_cross_section

        return tomok.RuleUnitResult(
            result_variables={
                "meets_requirement": meets_requirement,
                "allowable_load": allowable_load
            }
        )