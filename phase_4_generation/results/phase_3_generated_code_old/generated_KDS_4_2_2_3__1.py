import tomok

class KDS_4_2_2_3__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 24 14 50 4.2.2.3 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '케이슨기초 전면 지반의 허용수평지지력'

    @tomok.rule_method
    def calculate_allowable_horizontal_support(self, kds_24_14_50_4_5_2_4: float) -> tomok.RuleUnitResult:
        '''케이슨기초 전면 지반의 허용수평지지력은 KDS 24 14 50 (4.5.2(4)) 의 관련 기준에 따른다.

        Args:
            kds_24_14_50_4_5_2_4 (float): KDS 24 14 50 (4.5.2(4)) 의 관련 기준 값

        Returns:
            allowable_horizontal_support (float): 케이슨기초 전면 지반의 허용수평지지력
        '''
        assert isinstance(kds_24_14_50_4_5_2_4, float)

        # Implement the computational logic from the Korean text
        allowable_horizontal_support = kds_24_14_50_4_5_2_4

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_horizontal_support": allowable_horizontal_support
            }
        )