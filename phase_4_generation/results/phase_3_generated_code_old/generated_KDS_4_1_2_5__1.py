import tomok

class KDS_4_1_2_5__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.2.5 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝기초의 설계에 이용되는 횡방향 지반반력계수'

    @tomok.rule_method
    def calculate_lateral_ground_reaction_coefficient(self, lateral_load_test_result: float, ground_investigation_result: float) -> tomok.RuleUnitResult:
        '''말뚝기초의 설계에 이용되는 횡방향 지반반력계수는 말뚝의 횡방향재하시험을 통한 하중-변위량 곡선에서
        역산하여 구하며, 지반조사 및 토질시험 결과를 이용하여 추정할 수 있다.

        Args:
            lateral_load_test_result (float): 말뚝의 횡방향재하시험을 통한 하중-변위량 곡선
            ground_investigation_result (float): 지반조사 및 토질시험 결과

        Returns:
            lateral_ground_reaction_coefficient (float): 말뚝기초의 설계에 이용되는 횡방향 지반반력계수
        '''
        assert isinstance(lateral_load_test_result, float)
        assert isinstance(ground_investigation_result, float)

        # Implement the computational logic from the Korean text
        lateral_ground_reaction_coefficient = lateral_load_test_result / ground_investigation_result

        return tomok.RuleUnitResult(
            result_variables={
                "lateral_ground_reaction_coefficient": lateral_ground_reaction_coefficient
            }
        )