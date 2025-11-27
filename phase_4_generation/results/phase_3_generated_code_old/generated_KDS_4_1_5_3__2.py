import tomok

class KDS_4_1_5_3__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.5.3 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝기초의 횡방향 하중'

    @tomok.rule_method
    def calculate_lateral_load(self, pile_supported_load: float, foundation_depth: float, well_compacted_backfill: bool, lateral_resistance: float) -> tomok.RuleUnitResult:
        '''말뚝기초의 횡방향 하중은 말뚝에 의해서 지지되는 것으로 하되, 다만 기초의 깊이가 깊고 뒤채움이 잘 다져져서 횡방향 하중을 분담할 수 있다고 판단될 때에는 기초 측면의 횡방향 지지력을 고려할 수 있다.

        Args:
            pile_supported_load (float): 말뚝에 의해 지지되는 하중
            foundation_depth (float): 기초의 깊이
            well_compacted_backfill (bool): 뒤채움이 잘 다져져 있는지 여부
            lateral_resistance (float): 기초 측면의 횡방향 지지력

        Returns:
            lateral_load (float): 말뚝기초의 횡방향 하중
        '''
        assert isinstance(pile_supported_load, float)
        assert isinstance(foundation_depth, float)
        assert isinstance(well_compacted_backfill, bool)
        assert isinstance(lateral_resistance, float)

        # 말뚝에 의해 지지되는 하중을 기본적으로 횡방향 하중으로 설정
        lateral_load = pile_supported_load

        # 기초의 깊이가 깊고 뒤채움이 잘 다져져 있을 경우 횡방향 하중을 분담할 수 있다고 판단하고, 기초 측면의 횡방향 지지력을 고려
        if foundation_depth > 10 and well_compacted_backfill:
            lateral_load += lateral_resistance

        return tomok.RuleUnitResult(
            result_variables={
                "lateral_load": lateral_load
            }
        )