import tomok

class KDS_4_1_1_3__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.3 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '외말뚝 조건에서 지반의 축방향 허용압축지지력'

    @tomok.rule_method
    def calculate_allowable_compressive_support(self, ultimate_axial_compressive_support: float, safety_factor: float) -> tomok.RuleUnitResult:
        '''외말뚝 조건에서 지반의 축방향 허용압축지지력은 축방향 극한압축지지력을 소정의 안전율로 나눈 값으로 한다.

        Args:
            ultimate_axial_compressive_support (float): 축방향 극한압축지지력
            safety_factor (float): 소정의 안전율

        Returns:
            allowable_axial_compressive_support (float): 축방향 허용압축지지력
        '''
        assert isinstance(ultimate_axial_compressive_support, float)
        assert isinstance(safety_factor, float)

        allowable_axial_compressive_support = ultimate_axial_compressive_support / safety_factor

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_axial_compressive_support": allowable_axial_compressive_support
            }
        )