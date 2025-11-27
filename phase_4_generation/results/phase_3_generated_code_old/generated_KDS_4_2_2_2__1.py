import tomok

class KDS_4_2_2_2__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.2.2.2 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '케이슨기초 저면 지반의 허용연직지지력'

    @tomok.rule_method
    def calculate_caisson_foundation_allowable_vertical_bearing_capacity(self) -> tomok.RuleUnitResult:
        '''
        케이슨기초 저면 지반의 허용연직지지력은 KDS 24 14 50 (4.5.2(4)) 의 관련 기준에 따른다.

        Returns:
            result (dict): KDS 24 14 50 (4.5.2(4)) 의 관련 기준에 따른 케이슨기초 저면 지반의 허용연직지지력
        '''
        # Since the rule refers to another standard, no computation is performed here.
        # The result will be determined by the referred standard KDS 24 14 50 (4.5.2(4))
        result = {}

        return tomok.RuleUnitResult(
            result_variables=result
        )