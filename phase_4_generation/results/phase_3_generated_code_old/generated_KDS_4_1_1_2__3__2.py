import tomok

class KDS_4_1_1_2__3__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (3) ②'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '콘크리트의 허용압축하중'

    @tomok.rule_method
    def calculate_allowable_compressive_load(self, allowable_compressive_stress: float, cross_sectional_area: float) -> tomok.RuleUnitResult:
        '''콘크리트의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값으로 한다.

        Args:
            allowable_compressive_stress (float): 콘크리트의 허용압축응력
            cross_sectional_area (float): 콘크리트의 단면적

        Returns:
            allowable_compressive_load (float): 콘크리트의 허용압축하중
        '''
        assert isinstance(allowable_compressive_stress, float)
        assert isinstance(cross_sectional_area, float)

        # 콘크리트의 허용압축하중 계산
        allowable_compressive_load = allowable_compressive_stress * cross_sectional_area

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compressive_load": allowable_compressive_load
            }
        )