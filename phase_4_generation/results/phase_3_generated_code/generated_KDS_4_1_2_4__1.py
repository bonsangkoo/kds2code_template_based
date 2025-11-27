import tomok

class KDS_4_1_2_4__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.2.4 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '횡방향 허용지지력'

    @tomok.rule_method
    def calculate_allowable_lateral_support(self, static_lateral_allowable_support: float, lateral_ground_reaction_coefficient: float) -> tomok.RuleUnitResult:
        '''주기적으로나 장기적으로 횡방향 하중을 받는 조건에서의 횡방향 허용지지력은 정적인 하중조건으로 결정된
        횡방향 허용지지력에 횡방향 지반반력계수 등을 감소시켜 결정한다.

        Args:
            static_lateral_allowable_support (float): 정적인 하중조건으로 결정된 횡방향 허용지지력
            lateral_ground_reaction_coefficient (float): 횡방향 지반반력계수

        Returns:
            lateral_allowable_support (float): 횡방향 허용지지력
        '''
        assert isinstance(static_lateral_allowable_support, float)
        assert isinstance(lateral_ground_reaction_coefficient, float)

        # Implement the computational logic from the Korean text
        lateral_allowable_support = static_lateral_allowable_support * lateral_ground_reaction_coefficient

        return tomok.RuleUnitResult(
            result_variables={
                "lateral_allowable_support": lateral_allowable_support
            }
        )