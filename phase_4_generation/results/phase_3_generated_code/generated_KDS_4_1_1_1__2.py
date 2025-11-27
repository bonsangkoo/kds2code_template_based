import tomok

class KDS_4_1_1_1__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.1.1 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '말뚝기초의 축방향 허용변위'

    @tomok.rule_method
    def check_allowable_displacement(self, actual_displacement: float, allowable_displacement: float) -> tomok.RuleUnitResult:
        '''말뚝기초의 축방향 허용변위는 상부 구조물의 허용변위량 이내로 한다.

        Args:
            actual_displacement (float): 말뚝기초의 축방향 실제 변위
            allowable_displacement (float): 상부 구조물의 허용 변위량

        Returns:
            is_valid (bool): 말뚝기초의 축방향 실제 변위가 상부 구조물의 허용 변위량 이내인지 여부
        '''
        assert isinstance(actual_displacement, float)
        assert isinstance(allowable_displacement, float)

        # Check if actual displacement is within allowable displacement
        is_valid = actual_displacement <= allowable_displacement

        return tomok.RuleUnitResult(
            result_variables={
                "is_valid": is_valid
            }
        )