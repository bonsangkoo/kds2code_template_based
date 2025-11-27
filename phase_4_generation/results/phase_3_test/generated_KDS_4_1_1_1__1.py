import tomok

class KDS_4_1_1_1__1(tomok.RuleUnit):
    @tomok.rule_method
    def rule(self, pile_body_allowable_compression_load: float, ground_allowable_bearing_capacity: float):
        # 말뚝본체의 허용압축하중과 지반의 허용지지력 중 작은 값으로 한다
        axial_allowable_bearing_capacity = min(pile_body_allowable_compression_load, ground_allowable_bearing_capacity)

        return axial_allowable_bearing_capacity