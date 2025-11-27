import tomok

class KDS_4_1_2_4__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.2.4 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '횡방향 허용지지력 결정'

    @tomok.rule_method
    def calculate_allowable_lateral_support(self, static_load_allowable_lateral_support: float, lateral_ground_reaction_coefficient: float) -> tomok.RuleUnitResult:
        '''횡방향 허용지지력은 정적인 하중조건으로 결정된 횡방향 허용지지력에 횡방향 지반반력계수 등을 감소시켜 결정한다.

        Args:
            static_load_allowable_lateral_support (float): 정적인 하중조건으로 결정된 횡방향 허용지지력
            lateral_ground_reaction_coefficient (float): 횡방향 지반반력계수

        Returns:
            allowable_lateral_support (float): 횡방향 허용지지력
        '''
        assert isinstance(static_load_allowable_lateral_support, float)
        assert isinstance(lateral_ground_reaction_coefficient, float)

        # Implement the computational logic from the Korean text
        allowable_lateral_support = static_load_allowable_lateral_support * lateral_ground_reaction_coefficient

        return tomok.RuleUnitResult(
            result_variables={{
                "allowable_lateral_support": allowable_lateral_support
            }}
        )