import tomok

class KDS_4_1_1_7__4(tomok.RuleUnit):
    priority = 1
    acc_able = False
    author = '국가건설기준센터'
    ref_code = 'KDS 11 50 15 4.1.1.7 (4)'
    ref_date = '2021-05-12'
    doc_date = '2025-10-12'
    title = '부주면마찰력이 발생하는 지반조건에서의 축방향 허용압축지지력 결정'

    @tomok.rule_method
    def determine_axial_compression_allowance(self, end_bearing_capacity: float, skin_friction: float, load_transfer_test: bool) -> tomok.RuleUnitResult:
        '''부주면마찰력이 발생하는 지반조건에서는 선단지지력의 크기, 주면마찰력의 크기 및 분포를 판단할 수 있는
        하중전이시험이 포함된 압축재하시험을 실시하여 축방향 허용압축지지력을 결정할 수 있다.

        Args:
            end_bearing_capacity (float): 선단지지력의 크기
            skin_friction (float): 주면마찰력의 크기
            load_transfer_test (bool): 하중전이시험이 포함된 압축재하시험 실시 여부

        Returns:
            can_determine_allowance (bool): 축방향 허용압축지지력을 결정할 수 있는지 여부
        '''
        assert isinstance(end_bearing_capacity, float)
        assert isinstance(skin_friction, float)
        assert isinstance(load_transfer_test, bool)

        # 축방향 허용압축지지력을 결정할 수 있는지 여부를 판단
        can_determine_allowance = load_transfer_test and end_bearing_capacity > 0 and skin_friction > 0

        return tomok.RuleUnitResult(
            result_variables={{
                "can_determine_allowance": can_determine_allowance
            }}
        )