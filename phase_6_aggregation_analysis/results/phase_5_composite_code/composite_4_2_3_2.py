import tomok
from typing import Dict

class KDS_4_2_3_2_COMPOSITE(tomok.RuleUnit):
    """
    KDS 11 50 15 - Section 4.2.3.2 - COMPOSITE

    This composite function aggregates multiple atomic rules into a single workflow,
    as detected by LLM semantic analysis (Phase 5).

    Korean Evidence:
    케이슨 기초지반의 연직지반반력은 케이슨을 통하여 지반에 전달되는 모든 연직하중을 케이슨의 저면적으로 나눈 값으로 한다.
    그러나 주면마찰력이 분명하게 발생할 것으로 판단될 때는 그 영향을 고려한다.
    연직하중에 의한 케이슨 상단의 총 침하량은 케이슨 본체의 탄성변위량과 케이슨 기초지반의 침하량을 합한 값으로 한다.

    Workflow Description:
    First, calculate the vertical ground reaction by dividing the vertical load by the base area of the caisson. Then, assess whether side friction should be considered. Finally, calculate the total settlement by summing the elastic displacement of the caisson body and the settlement of the foundation ground.
    """

    @tomok.rule_method
    def rule(self, total_vertical_load: float, caisson_bottom_area: float, friction_expected: bool, elastic_displacement: float, foundation_settlement: float) -> tomok.RuleUnitResult:
        """
        Composite workflow combining validated atomic calculations.

        Workflow:
        1. 4.2.3.2 (1): 케이슨 기초지반의 연직지반반력은 케이슨을 통하여 지반에 전달되는 모든 연직하중을 케이슨의 저면적으로 나눈 값으로 한다
        2. 4.2.3.2 (2): 케이슨의 주면마찰력을 고려하는지 여부를 결정한다
        3. 4.2.3.2 (3): 연직하중에 의한 케이슨 상단의 총 침하량은 케이슨 본체의 탄성변위량과 케이슨 기초지반의 침하량을 합한 값으로 한다
        """

        # Step 1: 4.2.3.2 (1)
        # 케이슨 기초지반의 연직지반반력은 케이슨을 통하여 지반에 전달되는 모든 연직하중을 케이슨의 저면적으로 나눈 값으로 한다.
        assert isinstance(total_vertical_load, float)
        assert isinstance(caisson_bottom_area, float)
        vertical_ground_reactive_force = total_vertical_load / caisson_bottom_area

        # Step 2: 4.2.3.2 (2)
        # 케이슨의 주면마찰력을 고려하는지 여부를 결정한다.
        assert isinstance(friction_expected, bool)
        consider_friction = friction_expected

        # Step 3: 4.2.3.2 (3)
        # 연직하중에 의한 케이슨 상단의 총 침하량은 케이슨 본체의 탄성변위량과 케이슨 기초지반의 침하량을 합한 값으로 한다.
        assert isinstance(elastic_displacement, float)
        assert isinstance(foundation_settlement, float)
        total_settlement = elastic_displacement + foundation_settlement

        return tomok.RuleUnitResult(
            result_variables={"total_settlement": total_settlement}
        )
