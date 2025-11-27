import tomok

class KDS_4_1_1_3__3__2_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (3) ② 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '경험식에 의한 축방향 압축지지력 산정방법'

    @tomok.rule_method
    def check_compression_support(self, actual_compression: float, allowable_compression: float) -> tomok.RuleUnitResult:
        '''경험식에 의한 축방향 압축지지력 산정방법은 신뢰도가 낮기 때문에 공사 초기에 실제 말뚝을 대상으로 압축
        재하시험을 실시하여 축방향 허용압축지지력을 확인하여야 한

        Args:
            actual_compression (float): 실제 압축
            allowable_compression (float): 허용 압축

        Returns:
            is_valid (bool): 축방향 허용압축지지력 확인 결과
        '''
        assert isinstance(actual_compression, float)
        assert isinstance(allowable_compression, float)

        # Check if actual compression is within allowable compression
        is_valid = actual_compression <= allowable_compression

        return tomok.RuleUnitResult(
            result_variables={{
                "is_valid": is_valid
            }}
        )