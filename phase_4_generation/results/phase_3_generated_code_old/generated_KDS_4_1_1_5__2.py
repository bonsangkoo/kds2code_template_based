import tomok

class KDS_4_1_1_5__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.5 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '항타공식 계산결과와 시간경과효과 고려'

    @tomok.rule_method
    def consider_time_effect(self, pile_compression_resistance: float, time_effect: float) -> tomok.RuleUnitResult:
        '''항타공식 계산결과는 항타시의 말뚝의 압축지지력이므로 시간경과효과를 추가로 고려한다.

        Args:
            pile_compression_resistance (float): 항타시의 말뚝의 압축지지력
            time_effect (float): 시간경과효과

        Returns:
            final_resistance (float): 시간경과효과를 고려한 최종 압축지지력
        '''
        assert isinstance(pile_compression_resistance, float)
        assert isinstance(time_effect, float)

        # Add time effect to the pile compression resistance
        final_resistance = pile_compression_resistance + time_effect

        return tomok.RuleUnitResult(
            result_variables={{
                "final_resistance": final_resistance
            }}
        )