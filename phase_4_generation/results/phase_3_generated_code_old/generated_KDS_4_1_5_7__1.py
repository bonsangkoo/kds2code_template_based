import tomok

class KDS_4_1_5_7__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.5.7 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝과 확대기초의 결합방식'

    @tomok.rule_method
    def check_foundation_joint_safety(self, stress: float, safety_limit: float) -> tomok.RuleUnitResult:
        '''말뚝과 확대기초의 결합부에 생기는 모든 응력들에 대해 안전하도록 설계하여야 한다.

        Args:
            stress (float): 결합부에 생기는 응력
            safety_limit (float): 안전한 응력 한계

        Returns:
            is_safe (bool): 결합부의 응력이 안전한지 여부
        '''
        assert isinstance(stress, float)
        assert isinstance(safety_limit, float)

        # 결합부의 응력이 안전한지 확인
        is_safe = stress <= safety_limit

        return tomok.RuleUnitResult(
            result_variables={
                "is_safe": is_safe
            }
        )