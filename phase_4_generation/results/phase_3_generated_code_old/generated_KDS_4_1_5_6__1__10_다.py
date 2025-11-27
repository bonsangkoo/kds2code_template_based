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
    def calculate_settlement(self, layer_thickness: float, layer_settlements: list) -> tomok.RuleUnitResult:
        '''전체 점성토층의 압밀침하량은 분할한 각 층에 대하여 산정한 압밀침하량을 모두 합한 것이다.

        Args:
            layer_thickness (float): 분할한 층의 두께 (mm)
            layer_settlements (list): 각 층의 압밀침하량 (mm)

        Returns:
            total_settlement (float): 전체 점성토층의 압밀침하량 (mm)
        '''
        assert isinstance(layer_thickness, float)
        assert isinstance(layer_settlements, list)
        assert all(isinstance(x, float) for x in layer_settlements)

        # Check if layer thickness is within the specified range
        assert 1500 <= layer_thickness <= 3000

        # Calculate total settlement by summing up all layer settlements
        total_settlement = sum(layer_settlements)

        return tomok.RuleUnitResult(
            result_variables={
                "total_settlement": total_settlement
            }
        )