import tomok

class KDS_4_1_1_9__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.9 (3)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '외말뚝의 침하량'

    @tomok.rule_method
    def estimate_settlement(self, compression_test_result: float = None, analytical_technique_result: float = None) -> tomok.RuleUnitResult:
        '''외말뚝의 침하량은 압축 정재하시험을 실시하여 판정하는 것이 가장 바람직하며, 압축 정재하시험 결과를 얻을 수 없는 경우에는 침하량 산정 공식이나 해석적 기법을 이용하여 추정한다.

        Args:
            compression_test_result (float): 압축 정재하시험 결과
            analytical_technique_result (float): 해석적 기법을 이용한 추정 결과

        Returns:
            settlement (float): 외말뚝의 침하량
        '''
        assert isinstance(compression_test_result, (float, type(None)))
        assert isinstance(analytical_technique_result, (float, type(None)))

        # If compression test result is available, use it
        if compression_test_result is not None:
            settlement = compression_test_result
        # If not, use the result from analytical technique
        elif analytical_technique_result is not None:
            settlement = analytical_technique_result
        else:
            raise ValueError("At least one of compression_test_result or analytical_technique_result must be provided")

        return tomok.RuleUnitResult(
            result_variables={{
                "settlement": settlement
            }}
        )