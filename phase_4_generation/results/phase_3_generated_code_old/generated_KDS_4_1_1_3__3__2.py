import tomok

class KDS_4_1_1_3__3__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (3) ②'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '축방향 극한압축지지력 계산'

    @tomok.rule_method
    def calculate_axial_compression_resistance(self, soil_investigation_result: float, penetration_test_result: float) -> tomok.RuleUnitResult:
        '''공사 규모가 작거나 제반 여건상 시험시공말뚝 설치와 압축재하시험이 곤란한 경우에는 지반조사와 토질시험 결과를 이용한 정역학적 지지력공식을 이용하거나, 표준관입시험, 정적관입시험, 공내재하시험 등과 같은 원위치시험 결과를 이용한 경험식에 의하여 축방향 극한압축지지력을 계산할 수 있다.

        Args:
            soil_investigation_result (float): 지반조사 결과
            penetration_test_result (float): 관입시험 결과

        Returns:
            axial_compression_resistance (float): 축방향 극한압축지지력
        '''
        assert isinstance(soil_investigation_result, float)
        assert isinstance(penetration_test_result, float)

        # Implement the computational logic from the Korean text
        axial_compression_resistance = min(soil_investigation_result, penetration_test_result)

        return tomok.RuleUnitResult(
            result_variables={{
                "axial_compression_resistance": axial_compression_resistance
            }}
        )