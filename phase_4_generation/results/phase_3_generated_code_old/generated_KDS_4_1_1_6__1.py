import tomok

class KDS_4_1_1_6__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.6 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '무리말뚝의 축방향 압축지지력'

    @tomok.rule_method
    def calculate_axial_compression(self, outer_pile_axial_compression: float, pile_condition: float, ground_condition: float) -> tomok.RuleUnitResult:
        '''무리말뚝의 축방향 압축지지력은 외말뚝의 축방향 압축지지력에 말뚝 및 지반조건에 따라 적합한 무리말뚝
        효과를 고려하여 산정하며, 이를 위하여 탄성해석, 탄소성해석 등에 의한 무리말뚝해석을 실시할 수 있다.

        Args:
            outer_pile_axial_compression (float): 외말뚝의 축방향 압축지지력
            pile_condition (float): 말뚝 조건
            ground_condition (float): 지반 조건

        Returns:
            axial_compression (float): 무리말뚝의 축방향 압축지지력
        '''
        assert isinstance(outer_pile_axial_compression, float)
        assert isinstance(pile_condition, float)
        assert isinstance(ground_condition, float)

        # Implement the computational logic from the Korean text
        axial_compression = outer_pile_axial_compression * min(pile_condition, ground_condition)

        return tomok.RuleUnitResult(
            result_variables={{
                "axial_compression": axial_compression
            }}
        )