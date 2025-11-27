import tomok

class KDS_4_1_1_2__3__1_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (3) ① 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '콘크리트의 허용압축하중'

    @tomok.rule_method
    def calculate_allowable_compression_load(self, allowable_compression_stress: float, cross_sectional_area: float) -> tomok.RuleUnitResult:
        '''콘크리트의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값으로 한다

        Args:
            allowable_compression_stress (float): 콘크리트의 허용압축응력
            cross_sectional_area (float): 콘크리트의 단면적

        Returns:
            allowable_compression_load (float): 콘크리트의 허용압축하중
        '''
        assert isinstance(allowable_compression_stress, float)
        assert isinstance(cross_sectional_area, float)

        # Implement the computational logic from the Korean text
        allowable_compression_load = allowable_compression_stress * cross_sectional_area

        return tomok.RuleUnitResult(
            result_variables={{
                "allowable_compression_load": allowable_compression_load
            }}
        )