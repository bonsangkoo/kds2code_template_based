import tomok

class KDS_4_1_1_5__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.5 (3)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '항타공식에 의한 압축지지력 추정 방식'

    @tomok.rule_method
    def calculate_compression_support(self, hammer_efficiency: float, time_effect: float) -> tomok.RuleUnitResult:
        '''항타공식에 의한 압축지지력 추정 방식은 간편하지만 신뢰도가 낮으므로 동재하시험으로 얻은 실측 해머효율
        과 시간경과효과를 고려하는 경우에도 항타공식 계산 결과는 시공관리 목적으로만 사용한다.

        Args:
            hammer_efficiency (float): 실측 해머효율
            time_effect (float): 시간경과효과

        Returns:
            compression_support (float): 압축지지력 추정 값
        '''
        assert isinstance(hammer_efficiency, float)
        assert isinstance(time_effect, float)

        # Implement the computational logic from the Korean text
        compression_support = hammer_efficiency * time_effect  # This is a placeholder. Actual computation might be different

        return tomok.RuleUnitResult(
            result_variables={
                "compression_support": compression_support
            }
        )