import tomok

class KDS_4_1_1_4__4(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.4 (4)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '압축재하시험의 최소 실시수량'

    @tomok.rule_method
    def calculate_minimum_test_quantity(self, total_piles: int, specific_quantity: int) -> tomok.RuleUnitResult:
        '''지반조건에 큰 변화가 없는 경우 전체 말뚝 수량의 1% 이상(말뚝이 100개 미만인 경우에도 최소 1개)을 실시하되, 시설물별 기준에서 별도의 실시수량을 정하고 있는 경우 해당 기준을 따른다.

        Args:
            total_piles (int): 전체 말뚝 수량
            specific_quantity (int): 시설물별 기준에서 정한 별도의 실시수량

        Returns:
            minimum_test_quantity (int): 최소 실시수량
        '''
        assert isinstance(total_piles, int)
        assert isinstance(specific_quantity, int)

        # Compute the minimum test quantity based on the total number of piles
        minimum_test_quantity = max(1, total_piles * 0.01)

        # If a specific quantity is defined, use that instead
        if specific_quantity > 0:
            minimum_test_quantity = specific_quantity

        return tomok.RuleUnitResult(
            result_variables={
                "minimum_test_quantity": minimum_test_quantity
            }
        )