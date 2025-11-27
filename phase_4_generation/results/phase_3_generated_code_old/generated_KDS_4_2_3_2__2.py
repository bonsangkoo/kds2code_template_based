import tomok

class KDS_4_2_3_2__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.2.3.2 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '케이슨의 주면마찰력 고려'

    @tomok.rule_method
    def consider_caisson_friction(self, friction_expected: bool) -> tomok.RuleUnitResult:
        '''케이슨의 주면마찰력을 고려하는지 여부를 결정한다.

        Args:
            friction_expected (bool): 주면마찰력이 분명하게 발생할 것으로 판단되는지 여부

        Returns:
            consider_friction (bool): 주면마찰력을 고려해야 하는지 여부
        '''
        assert isinstance(friction_expected, bool)

        # 주면마찰력이 분명하게 발생할 것으로 판단되면 그 영향을 고려한다.
        consider_friction = friction_expected

        return tomok.RuleUnitResult(
            result_variables={
                "consider_friction": consider_friction
            }
        )