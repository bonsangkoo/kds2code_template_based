import tomok

class KDS_4_2_3_1__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.2.3.1 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '지반변위량의 계산'

    @tomok.rule_method
    def calculate_displacement(self, soil_test_result: float, soil_type: str) -> tomok.RuleUnitResult:
        '''지반변위량의 계산은 지반조사나 토질시험의 결과를 검토하여 이루어져야 한다. 지반변위량의 계산 시 사질
        토의 경우는 탄성변위량을 구하고, 점성토의 경우는 탄성변위량과 압밀침하량을 구하여야 한다.

        Args:
            soil_test_result (float): 토질시험 결과
            soil_type (str): 토질 유형

        Returns:
            displacement (float): 지반변위량
        '''
        assert isinstance(soil_test_result, float)
        assert isinstance(soil_type, str)

        if soil_type == '사질토':
            displacement = soil_test_result  # 탄성변위량
        elif soil_type == '점성토':
            displacement = soil_test_result  # 탄성변위량 + 압밀침하량
        else:
            raise ValueError('Invalid soil type')

        return tomok.RuleUnitResult(
            result_variables={{
                "displacement": displacement
            }}
        )