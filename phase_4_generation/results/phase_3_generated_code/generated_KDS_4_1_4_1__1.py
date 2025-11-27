import tomok

class KDS_4_1_4_1__1(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.4.1 (1)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '나무말뚝의 허용압축응력'

    @tomok.rule_method
    def calculate_allowable_compression_stress(self, tree_type: str, wet_compression_stress: float, min_cross_section: float) -> tomok.RuleUnitResult:
        '''나무말뚝의 허용압축응력은 소나무, 낙엽송, 미송의 경우 5 MPa, 기타 수종의 경우는 상시 습윤상태에서의
        허용압축응력과 5 MPa 중 작은 값을 택하며, 허용압축하중은 나무말뚝의 최소단면에 대해 산정한다.

        Args:
            tree_type (str): 나무 종류
            wet_compression_stress (float): 상시 습윤상태에서의 허용압축응력
            min_cross_section (float): 나무말뚝의 최소단면

        Returns:
            allowable_compression_load (float): 허용압축하중
        '''
        assert isinstance(tree_type, str)
        assert isinstance(wet_compression_stress, float)
        assert isinstance(min_cross_section, float)

        # If the tree type is pine, deciduous pine, or beautiful pine, the allowable compression stress is 5 MPa.
        if tree_type in ['소나무', '낙엽송', '미송']:
            allowable_compression_stress = 5.0
        else:
            # For other types of trees, the allowable compression stress is the smaller of the wet compression stress and 5 MPa.
            allowable_compression_stress = min(wet_compression_stress, 5.0)

        # The allowable compression load is calculated based on the minimum cross-section of the wooden pile.
        allowable_compression_load = allowable_compression_stress * min_cross_section

        return tomok.RuleUnitResult(
            result_variables={
                "allowable_compression_load": allowable_compression_load
            }
        )