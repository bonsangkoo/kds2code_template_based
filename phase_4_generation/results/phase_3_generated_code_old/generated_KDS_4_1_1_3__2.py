import tomok

class KDS_4_1_1_3__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '안전율 적용'

    @tomok.rule_method
    def apply_safety_factor(self, axial_limit_compression: float, reliability: float) -> tomok.RuleUnitResult:
        '''안전율은 축방향 극한압축지지력을 산정하는 방법의 신뢰도에 따라 적용한다.

        Args:
            axial_limit_compression (float): 축방향 극한압축지지력
            reliability (float): 신뢰도

        Returns:
            safety_factor (float): 안전율
        '''
        assert isinstance(axial_limit_compression, float)
        assert isinstance(reliability, float)

        # Implement the computational logic from the Korean text
        safety_factor = axial_limit_compression * reliability

        return tomok.RuleUnitResult(
            result_variables={{
                "safety_factor": safety_factor
            }}
        )