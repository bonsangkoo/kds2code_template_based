import tomok

class KDS_4_1_1_4__1__2_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.4 (1) ② 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝과 확대기초의 결합부'

    @tomok.rule_method
    def check_pile_foundation_design(self, stress_at_joint: float) -> tomok.RuleUnitResult:
        '''말뚝과 확대기초의 결합부에 생기는 모든 응력들에 대해 안전하도록 설계하여야 한다

        Args:
            stress_at_joint (float): 결합부에 생기는 응력

        Returns:
            is_safe (bool): 모든 응력들에 대해 안전한지 여부
        '''
        assert isinstance(stress_at_joint, float)

        # Implement the computational logic from the Korean text
        # The specific safety criteria are not given in the rule text, so we assume a placeholder value
        # In actual implementation, this value should be replaced with the correct safety criteria
        safety_criteria = 100.0
        is_safe = stress_at_joint <= safety_criteria

        return tomok.RuleUnitResult(
            result_variables={{
                "is_safe": is_safe
            }}
        )