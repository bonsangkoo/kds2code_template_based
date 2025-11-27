import tomok

class KDS_4_1_3_1__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.3.1 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '외말뚝의 축방향 스프링정수'

    @tomok.rule_method
    def calculate_spring_constant(self, load_displacement_curve: list, soil_test_result: float, field_test_result: float) -> tomok.RuleUnitResult:
        '''외말뚝의 축방향 스프링정수는 압축재하시험을 통한 하중-침하량 곡선으로부터 결정하며, 기존의 압축재하
        시험에 기초한 추정식, 토질시험 및 현장시험의 결과를 이용하여 추정할 수 있다.

        Args:
            load_displacement_curve (list): 압축재하시험을 통한 하중-침하량 곡선
            soil_test_result (float): 토질시험 결과
            field_test_result (float): 현장시험 결과

        Returns:
            spring_constant (float): 외말뚝의 축방향 스프링정수
        '''
        assert isinstance(load_displacement_curve, list)
        assert isinstance(soil_test_result, float)
        assert isinstance(field_test_result, float)

        # Implement the computational logic from the Korean text
        # This is a placeholder as the actual computation is not clear from the text
        spring_constant = min(load_displacement_curve) + soil_test_result + field_test_result

        return tomok.RuleUnitResult(
            result_variables={{
                "spring_constant": spring_constant
            }}
        )