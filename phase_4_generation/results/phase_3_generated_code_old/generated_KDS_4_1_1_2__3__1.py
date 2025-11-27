import tomok

class KDS_4_1_1_2__3__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (3) ①'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '현장타설 콘크리트말뚝 본체의 허용압축하중'

    @tomok.rule_method
    def calculate_allowable_compression_load(self, concrete_allowable_compression: float, reinforcement_allowable_compression: float, load_reduction: float) -> tomok.RuleUnitResult:
        '''현장타설 콘크리트말뚝 본체의 허용압축하중은 콘크리트와 보강재로 구분하여 허용압축하중을 각각 산정
        한 다음, 이 두 값을 합한 값에 세장비에 의한 지지하중 감소를 고려하여 결정한다.

        Args:
            concrete_allowable_compression (float): 콘크리트의 허용압축하중
            reinforcement_allowable_compression (float): 보강재의 허용압축하중
            load_reduction (float): 세장비에 의한 지지하중 감소

        Returns:
            allowable_compression_load (float): 현장타설 콘크리트말뚝 본체의 허용압축하중
        '''
        assert isinstance(concrete_allowable_compression, float)
        assert isinstance(reinforcement_allowable_compression, float)
        assert isinstance(load_reduction, float)

        # Calculate the allowable compression load
        allowable_compression_load = (concrete_allowable_compression + reinforcement_allowable_compression) - load_reduction

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression_load": allowable_compression_load
            }
        )