import tomok

class KDS_4_1_1_2__2__1_다(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (2) ① 다'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = 'PC(Prestressed Concrete)말뚝 및 PHC(Pretensioned spun High strength Concrete)말뚝 본체의 허용압축하중'

    @tomok.rule_method
    def calculate_allowable_compression_load(self, concrete_allowable_stress: float, concrete_cross_section: float, prestressing_effect: float, support_load_reduction: float) -> tomok.RuleUnitResult:
        '''PC(Prestressed Concrete)말뚝 및 PHC(Pretensioned spun High strength Concrete)말뚝 본체의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값에 프리스트레싱의 영향을 고려하고, 세장비 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다

        Args:
            concrete_allowable_stress (float): 콘크리트의 허용압축응력
            concrete_cross_section (float): 콘크리트의 단면적
            prestressing_effect (float): 프리스트레싱의 영향
            support_load_reduction (float): 세장비 및 말뚝이음에 의한 지지하중 감소

        Returns:
            allowable_compression_load (float): 허용압축하중
        '''
        assert isinstance(concrete_allowable_stress, float)
        assert isinstance(concrete_cross_section, float)
        assert isinstance(prestressing_effect, float)
        assert isinstance(support_load_reduction, float)

        # Implement the computational logic from the Korean text
        allowable_compression_load = (concrete_allowable_stress * concrete_cross_section * prestressing_effect) - support_load_reduction

        return tomok.RuleUnitResult(
            result_variables={{
                "allowable_compression_load": allowable_compression_load
            }}
        )