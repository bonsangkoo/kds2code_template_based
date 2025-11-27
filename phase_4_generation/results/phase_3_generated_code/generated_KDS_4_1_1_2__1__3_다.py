import tomok

class KDS_4_1_1_2__1__3_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (1) ③ 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '기성 콘크리트말뚝'

    @tomok.rule_method
    def calculate_allowable_compressive_load(self, allowable_concrete_stress: float, concrete_cross_section: float, load_reduction: float) -> tomok.RuleUnitResult:
        '''RC(Reinforced Concrete)말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을
        곱한 값에 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한

        Args:
            allowable_concrete_stress (float): 콘크리트의 허용압축응력
            concrete_cross_section (float): 콘크리트의 단면적
            load_reduction (float): 세장비 및 말뚝이음에 의한 지지하중 감소

        Returns:
            allowable_compressive_load (float): RC말뚝 본체의 허용압축하중
        '''
        assert isinstance(allowable_concrete_stress, float)
        assert isinstance(concrete_cross_section, float)
        assert isinstance(load_reduction, float)

        # Calculate the allowable compressive load considering the load reduction
        allowable_compressive_load = (allowable_concrete_stress * concrete_cross_section) - load_reduction

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compressive_load": allowable_compressive_load
            }
        )