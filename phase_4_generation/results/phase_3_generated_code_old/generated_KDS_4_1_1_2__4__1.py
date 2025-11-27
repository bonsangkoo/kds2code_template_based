import tomok

class KDS_4_1_1_2__4__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 4.1.1.2 (4) ①'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '합성말뚝, 복합말뚝, 마이크로파일 등의 본체 허용압축하중'

    @tomok.rule_method
    def calculate_allowable_compression(self, material_strength: float, structure_calculation: float) -> tomok.RuleUnitResult:
        '''합성말뚝, 복합말뚝, 마이크로파일 등의 본체 허용압축하중은 해당 재료에 대해 필요한 구조계산을 실시하여 결정한다.

        Args:
            material_strength (float): 해당 재료의 강도
            structure_calculation (float): 필요한 구조계산 값

        Returns:
            allowable_compression (float): 허용압축하중
        '''
        assert isinstance(material_strength, float)
        assert isinstance(structure_calculation, float)

        # Implement the computational logic from the Korean text
        allowable_compression = material_strength * structure_calculation

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression": allowable_compression
            }
        )