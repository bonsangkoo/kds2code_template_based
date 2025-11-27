import tomok
from typing import Dict

class KDS_4_1_1_8_COMPOSITE(tomok.RuleUnit):
    """
    KDS 11 50 15 - Section 4.1.1.8 - COMPOSITE

    This composite function aggregates multiple atomic rules into a single workflow,
    as detected by LLM semantic analysis (Phase 5).

    Korean Evidence:
    외말뚝의 허용인발저항력은 지반의 축방향 허용인발저항력에 말뚝의 무게를 더한 값
    지반의 축방향 허용인발저항력은 인발재하시험을 실시하여 결정한다.

    Workflow Description:
    First, determine the axial allowable uplift resistance of the ground through an uplift load test as described in 4.1.1.8 (2). Then, add the weight of the pile to this value and compare it with the allowable uplift load of the pile body as described in 4.1.1.8 (1). The smaller of these two values is the allowable uplift resistance.
    """

    @tomok.rule_method
    def rule(self, axial_allowable_pullout_resistance: float, pile_weight: float, pile_body_allowable_pullout_load: float, pullout_test: float) -> tomok.RuleUnitResult:
        """
        Composite workflow combining validated atomic calculations.

        Workflow:
        1. 4.1.1.8 (1): 외말뚝의 허용인발저항력은 지반의 축방향 허용인발저항력에 말뚝의 무게를 더한 값과 말뚝본체의 허용인발
하중 중 작은 값으로 한다
        2. 4.1.1.8 (2): 지반의 축방향 허용인발저항력은 인발재하시험을 실시하여 결정한다
        """

        # Step 1: 4.1.1.8 (1)
        # 외말뚝의 허용인발저항력은 지반의 축방향 허용인발저항력에 말뚝의 무게를 더한 값과 말뚝본체의 허용인발
        assert isinstance(axial_allowable_pullout_resistance, float)
        assert isinstance(pile_weight, float)
        assert isinstance(pile_body_allowable_pullout_load, float)
        pile_allowable_pullout_resistance = min(axial_allowable_pullout_resistance + pile_weight, pile_body_allowable_pullout_load)

        # Step 2: 4.1.1.8 (2)
        # 지반의 축방향 허용인발저항력은 인발재하시험을 실시하여 결정한다.
        assert isinstance(pullout_test, float)
        allowable_axial_resistance = pullout_test

        return tomok.RuleUnitResult(
            result_variables={"allowable_axial_resistance": allowable_axial_resistance}
        )
