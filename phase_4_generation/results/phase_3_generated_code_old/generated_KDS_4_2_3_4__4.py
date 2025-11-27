import tomok

class KDS_4_2_3_4__4(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.2.3.4 (4)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '압밀침하량 산정'

    @tomok.rule_method
    def calculate_compaction_settlement(self, numerical_analysis_result: float) -> tomok.RuleUnitResult:
        '''유한요소해석 등의 적절한 수치해석적 방법을 통해 압밀침하량을 산정

        Args:
            numerical_analysis_result (float): 수치해석 결과

        Returns:
            compaction_settlement (float): 압밀침하량
        '''
        assert isinstance(numerical_analysis_result, float)

        # 유한요소해석 등의 적절한 수치해석적 방법을 통해 산정된 압밀침하량
        compaction_settlement = numerical_analysis_result

        return tomok.RuleUnitResult(
            result_variables={
                "compaction_settlement": compaction_settlement
            }
        )