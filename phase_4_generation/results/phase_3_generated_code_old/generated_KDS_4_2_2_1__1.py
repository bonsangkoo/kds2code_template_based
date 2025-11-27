import tomok

class KDS_4_2_2_1__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.2.2.1 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '케이슨 기초지반의 허용연직지지력'

    @tomok.rule_method
    def calculate_allowable_vertical_bearing_capacity(self, ground_investigation_result: float, static_formula_result: float, pile_loading_test_result: float, foundation_width: float) -> tomok.RuleUnitResult:
        '''지반조사 및 시험결과를 이용하여 정역학적 공식에 의해 구하거나, 시추조사 결과와 평판재하시험 결과를 반영하고 기초 폭에 의한 크기효과도 고려하여 결정한다.

        Args:
            ground_investigation_result (float): 지반조사 결과
            static_formula_result (float): 정역학적 공식 결과
            pile_loading_test_result (float): 평판재하시험 결과
            foundation_width (float): 기초 폭

        Returns:
            allowable_vertical_bearing_capacity (float): 허용연직지지력
        '''
        assert isinstance(ground_investigation_result, float)
        assert isinstance(static_formula_result, float)
        assert isinstance(pile_loading_test_result, float)
        assert isinstance(foundation_width, float)

        # 지반조사 및 시험결과를 이용하여 정역학적 공식에 의해 구하거나, 시추조사 결과와 평판재하시험 결과를 반영하고 기초 폭에 의한 크기효과도 고려하여 결정한다.
        allowable_vertical_bearing_capacity = min(ground_investigation_result, static_formula_result, pile_loading_test_result, foundation_width)

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_vertical_bearing_capacity": allowable_vertical_bearing_capacity
            }
        )