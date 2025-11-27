import tomok

class KDS_4_1_5_2__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.5.2 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝중심 간격 및 기초측면과 말뚝중심 간의 거리'

    @tomok.rule_method
    def check_pile_spacing_and_distance(self, pile_diameter: float, pile_center_spacing: float, distance_to_foundation_side: float) -> tomok.RuleUnitResult:
        '''말뚝중심 간격은 최소한 말뚝지름의 2.5배 이상, 기초측면과 말뚝중심 간의 거리는 최소 말뚝지름의 1.25배 이상으로 한다.

        Args:
            pile_diameter (float): 말뚝지름
            pile_center_spacing (float): 말뚝중심 간격
            distance_to_foundation_side (float): 기초측면과 말뚝중심 간의 거리

        Returns:
            is_valid_spacing (bool): 말뚝중심 간격이 말뚝지름의 2.5배 이상인지 여부
            is_valid_distance (bool): 기초측면과 말뚝중심 간의 거리가 말뚝지름의 1.25배 이상인지 여부
        '''
        assert isinstance(pile_diameter, float)
        assert isinstance(pile_center_spacing, float)
        assert isinstance(distance_to_foundation_side, float)

        is_valid_spacing = pile_center_spacing >= 2.5 * pile_diameter
        is_valid_distance = distance_to_foundation_side >= 1.25 * pile_diameter

        # Combined validation: both conditions must be met
        pass_fail = is_valid_spacing and is_valid_distance

        return tomok.RuleUnitResult(
            result_variables={
                "pass_fail": pass_fail
            }
        )