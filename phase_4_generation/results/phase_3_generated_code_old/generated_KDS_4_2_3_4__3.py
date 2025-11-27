import tomok

class KDS_4_2_3_4__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.2.3.4 (3)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '압밀침하량의 계산'

    @tomok.rule_method
    def calculate_settlement(self, layer_thicknesses: list, layer_settlements: list) -> tomok.RuleUnitResult:
        '''전체 점성토층의 압밀침하량은 분할한 각 층에 대하여 산정한 압밀침하량을 모두 합한 것이다.

        Args:
            layer_thicknesses (list): 각 층의 두께
            layer_settlements (list): 각 층의 압밀침하량

        Returns:
            total_settlement (float): 전체 점성토층의 압밀침하량
        '''
        assert isinstance(layer_thicknesses, list)
        assert isinstance(layer_settlements, list)
        assert len(layer_thicknesses) == len(layer_settlements)

        # Implement the computational logic from the Korean text
        total_settlement = sum(layer_settlements)

        return tomok.RuleUnitResult(
            result_variables={{
                "total_settlement": total_settlement
            }}
        )