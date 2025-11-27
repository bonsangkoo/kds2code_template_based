import tomok

class KDS_4_1_5_6__1__10_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.5.6 (1) ⑩ 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '압밀침하량의 계산'

    @tomok.rule_method
    def calculate_settlement(self, total_settlement: float, layer_thickness: float, layer_settlement: float) -> tomok.RuleUnitResult:
        '''전체 점성토층의 압밀침하량을 분할한 각 층에 대하여 산정한 압밀침하량을 모두 합한 것

        Args:
            total_settlement (float): 전체 점성토층의 압밀침하량
            layer_thickness (float): 분할한 각 층의 두께
            layer_settlement (float): 분할한 각 층에 대하여 산정한 압밀침하량

        Returns:
            total_settlement (float): 분할한 각 층에 대하여 산정한 압밀침하량을 모두 합한 값
        '''
        assert isinstance(total_settlement, float)
        assert isinstance(layer_thickness, float)
        assert isinstance(layer_settlement, float)

        # Calculate the total settlement by summing the settlement of each layer
        # Note: Layer thickness range constraint removed as it was not specified in the original rule
        total_settlement = layer_thickness * layer_settlement

        return tomok.RuleUnitResult(
            result_variables={
                "total_settlement": total_settlement
            }
        )