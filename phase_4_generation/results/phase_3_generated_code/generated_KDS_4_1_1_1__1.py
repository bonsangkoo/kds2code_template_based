import tomok

class KDS_4_1_1_1__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.1.1 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝기초의 축방향 허용지지력'

    @tomok.rule_method
    def calculate_allowable_axial_capacity(self, pile_allowable_compression: float, ground_allowable_capacity: float) -> tomok.RuleUnitResult:
        '''말뚝기초의 축방향 허용지지력은 말뚝본체의 허용압축하중과 지반의 허용지지력 중 작은 값으로 한다.

        Args:
            pile_allowable_compression (float): 말뚝본체의 허용압축하중
            ground_allowable_capacity (float): 지반의 허용지지력

        Returns:
            allowable_axial_capacity (float): 말뚝기초의 축방향 허용지지력
        '''
        assert isinstance(pile_allowable_compression, float)
        assert isinstance(ground_allowable_capacity, float)

        # Calculate the minimum of the two inputs
        allowable_axial_capacity = min(pile_allowable_compression, ground_allowable_capacity)

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_axial_capacity": allowable_axial_capacity
            }
        )