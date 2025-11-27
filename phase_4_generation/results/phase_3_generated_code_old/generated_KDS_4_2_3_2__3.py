import tomok

class KDS_4_2_3_2__3(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.2.3.2 (3)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '연직하중에 의한 케이슨 상단의 총 침하량'

    @tomok.rule_method
    def calculate_total_settlement(self, elastic_displacement: float, foundation_settlement: float) -> tomok.RuleUnitResult:
        '''연직하중에 의한 케이슨 상단의 총 침하량은 케이슨 본체의 탄성변위량과 케이슨 기초지반의 침하량을 합한
        값으로 한다.

        Args:
            elastic_displacement (float): 케이슨 본체의 탄성변위량
            foundation_settlement (float): 케이슨 기초지반의 침하량

        Returns:
            total_settlement (float): 연직하중에 의한 케이슨 상단의 총 침하량
        '''
        assert isinstance(elastic_displacement, float)
        assert isinstance(foundation_settlement, float)

        # Implement the computational logic from the Korean text
        total_settlement = elastic_displacement + foundation_settlement

        return tomok.RuleUnitResult(
            result_variables={{
                "total_settlement": total_settlement
            }}
        )