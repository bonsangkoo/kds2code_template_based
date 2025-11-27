import tomok

class KDS_4_1_1_2__1__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.1.2 (1) ①'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '강말뚝 본체의 허용압축하중'

    @tomok.rule_method
    def calculate_allowable_compression_load(self, allowable_compression_stress: float, effective_cross_section: float, pile_length_ratio: float, pile_joint_load_reduction: float) -> tomok.RuleUnitResult:
        '''강말뚝 본체의 허용압축하중은 강재의 허용압축응력에 본체의 유효단면적을 곱한 값에 세장비(말뚝 지름에
        대한 길이의 비) 및 말뚝이음에 의한 지지하중 감소를 고려하여 결정한다.

        Args:
            allowable_compression_stress (float): 강재의 허용압축응력
            effective_cross_section (float): 본체의 유효단면적
            pile_length_ratio (float): 세장비(말뚝 지름에 대한 길이의 비)
            pile_joint_load_reduction (float): 말뚝이음에 의한 지지하중 감소

        Returns:
            allowable_compression_load (float): 강말뚝 본체의 허용압축하중
        '''
        assert isinstance(allowable_compression_stress, float)
        assert isinstance(effective_cross_section, float)
        assert isinstance(pile_length_ratio, float)
        assert isinstance(pile_joint_load_reduction, float)

        # Implement the computational logic from the Korean text
        allowable_compression_load = (allowable_compression_stress * effective_cross_section * pile_length_ratio) - pile_joint_load_reduction

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression_load": allowable_compression_load
            })