import tomok

class KDS_4_1_1_2__1__3_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (1) ③ 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '기성 콘크리트말뚝의 허용압축하중 결정'

    @tomok.rule_method
    def calculate_allowable_compression_load(self, concrete_allowable_compression_stress: float, concrete_cross_section: float, load_reduction_factor: float) -> tomok.RuleUnitResult:
        '''RC말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다.

        Args:
            concrete_allowable_compression_stress (float): 콘크리트의 허용압축응력
            concrete_cross_section (float): 콘크리트의 단면적
            load_reduction_factor (float): 세장비 및 말뚝이음에 의한 지지하중 감소비율

        Returns:
            allowable_compression_load (float): RC말뚝 본체의 허용압축하중
        '''
        assert isinstance(concrete_allowable_compression_stress, float)
        assert isinstance(concrete_cross_section, float)
        assert isinstance(load_reduction_factor, float)

        # 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 허용압축하중을 계산한다.
        allowable_compression_load = concrete_allowable_compression_stress * concrete_cross_section * (1 - load_reduction_factor)

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression_load": allowable_compression_load
            }
        )