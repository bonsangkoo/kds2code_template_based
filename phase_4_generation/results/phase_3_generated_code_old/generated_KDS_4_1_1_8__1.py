import tomok

class KDS_4_1_1_8__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.8 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '외말뚝의 허용인발저항력'

    @tomok.rule_method
    def calculate_allowable_pullout_resistance(self, ground_axial_allowable_pullout_resistance: float, pile_weight: float, pile_body_allowable_pullout_load: float) -> tomok.RuleUnitResult:
        '''외말뚝의 허용인발저항력은 지반의 축방향 허용인발저항력에 말뚝의 무게를 더한 값과 말뚝본체의 허용인발
        하중 중 작은 값으로 한다.

        Args:
            ground_axial_allowable_pullout_resistance (float): 지반의 축방향 허용인발저항력
            pile_weight (float): 말뚝의 무게
            pile_body_allowable_pullout_load (float): 말뚝본체의 허용인발하중

        Returns:
            allowable_pullout_resistance (float): 외말뚝의 허용인발저항력
        '''
        assert isinstance(ground_axial_allowable_pullout_resistance, float)
        assert isinstance(pile_weight, float)
        assert isinstance(pile_body_allowable_pullout_load, float)

        # Calculate the allowable pullout resistance
        allowable_pullout_resistance = min(ground_axial_allowable_pullout_resistance + pile_weight, pile_body_allowable_pullout_load)

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_pullout_resistance": allowable_pullout_resistance
            }
        )