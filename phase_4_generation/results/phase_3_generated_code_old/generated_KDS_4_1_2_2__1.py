import tomok

class KDS_4_1_2_2__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.2.2 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '외말뚝의 횡방향 허용지지력'

    @tomok.rule_method
    def lateral_allowable_support_force(self, lateral_load_test: float) -> tomok.RuleUnitResult:
        '''외말뚝의 횡방향 허용지지력은 횡방향재하시험을 실시하여 결정한다.

        Args:
            lateral_load_test (float): 횡방향재하시험 결과 값

        Returns:
            lateral_allowable_support_force (float): 외말뚝의 횡방향 허용지지력
        '''
        assert isinstance(lateral_load_test, float)

        # Implement the computational logic from the Korean text
        lateral_allowable_support_force = lateral_load_test

        return tomok.RuleUnitResult(
            result_variables={
                "lateral_allowable_support_force": lateral_allowable_support_force
            }
        )