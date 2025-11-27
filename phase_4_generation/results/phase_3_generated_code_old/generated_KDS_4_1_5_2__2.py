import tomok

class KDS_4_1_5_2__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.5.2 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝중심 간격과 기초측면과 말뚝중심 간의 거리'

    @tomok.rule_method
    def check_pile_spacing_and_distance(self, pile_diameter: float, pile_spacing: float, pile_to_base_distance: float) -> tomok.RuleUnitResult:
        '''말뚝중심 간격은 최소한 말뚝지름의 2.5배 이상, 기초측면과 말뚝중심 간의 거리는 최소 말뚝지름의 1.25배
        이상으로 한다.

        Args:
            pile_diameter (float): 말뚝지름
            pile_spacing (float): 말뚝중심 간격
            pile_to_base_distance (float): 기초측면과 말뚝중심 간의 거리

        Returns:
            is_valid_spacing (bool): 말뚝중심 간격이 말뚝지름의 2.5배 이상인지 여부
            is_valid_distance (bool): 기초측면과 말뚝중심 간의 거리가 말뚝지름의 1.25배 이상인지 여부
        '''
        assert isinstance(pile_diameter, float)
        assert isinstance(pile_spacing, float)
        assert isinstance(pile_to_base_distance, float)

        is_valid_spacing = pile_spacing >= 2.5 * pile_diameter
        is_valid_distance = pile_to_base_distance >= 1.25 * pile_diameter

        return tomok.RuleUnitResult(
            result_variables={
                "is_valid_spacing": is_valid_spacing,
                "is_valid_distance": is_valid_distance
            }
        )