import tomok

class KDS_4_1_1_4__2(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.4 (2)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '재하시험에 의한 허용압축지지력'

    @tomok.rule_method
    def calculate_allowable_compression(self, yield_load: float, ultimate_load: float, retest: bool) -> tomok.RuleUnitResult:
        '''재하시험에 의한 허용압축지지력을 계산한다.

        Args:
            yield_load (float): 항복하중
            ultimate_load (float): 극한하중
            retest (bool): 재하시험 여부

        Returns:
            allowable_compression (float): 허용압축지지력
        '''
        assert isinstance(yield_load, float)
        assert isinstance(ultimate_load, float)
        assert isinstance(retest, bool)

        if retest:
            allowable_compression = min(yield_load / 2, ultimate_load / 3)
        else:
            allowable_compression = ultimate_load / 3

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression": allowable_compression
            })