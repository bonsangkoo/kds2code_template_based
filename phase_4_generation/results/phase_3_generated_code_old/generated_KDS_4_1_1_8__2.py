import tomok

class KDS_4_1_1_8__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.8 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지반의 축방향 허용인발저항력'

    @tomok.rule_method
    def determine_allowable_axial_resistance(self, test_result: float) -> tomok.RuleUnitResult:
        '''지반의 축방향 허용인발저항력은 인발재하시험을 실시하여 결정한다.

        Args:
            test_result (float): 인발재하시험 결과

        Returns:
            allowable_axial_resistance (float): 지반의 축방향 허용인발저항력
        '''
        assert isinstance(test_result, float)

        # The allowable axial resistance is determined by the pile load test
        allowable_axial_resistance = test_result

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_axial_resistance": allowable_axial_resistance
            }
        )