import tomok

class KDS_4_1_1_3__3__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (3) ③'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '경험식에 의한 축방향 압축지지력 산정방법'

    @tomok.rule_method
    def validate_axial_compression(self, actual_axial_compression: float, expected_axial_compression: float) -> tomok.RuleUnitResult:
        '''경험식에 의한 축방향 압축지지력 산정방법을 실제 말뚝을 대상으로 압축 재하시험을 실시하여 축방향 허용압축지지력을 확인한다.

        Args:
            actual_axial_compression (float): 실제 축방향 압축지지력
            expected_axial_compression (float): 예상 축방향 압축지지력

        Returns:
            is_valid (bool): 축방향 압축지지력이 예상치를 만족하는지 여부
        '''
        assert isinstance(actual_axial_compression, float)
        assert isinstance(expected_axial_compression, float)

        # Check if actual axial compression meets the expected axial compression
        is_valid = actual_axial_compression >= expected_axial_compression

        return tomok.RuleUnitResult(
            result_variables={{
                "is_valid": is_valid
            }}
        )