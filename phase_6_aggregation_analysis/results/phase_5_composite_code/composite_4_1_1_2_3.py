import tomok
from typing import Dict

class KDS_4_1_1_2__3_COMPOSITE(tomok.RuleUnit):
    """
    KDS 11 50 15 - Section 4.1.1.2 (3) - COMPOSITE

    This composite function aggregates multiple atomic rules into a single workflow,
    as detected by LLM semantic analysis (Phase 5).

    Korean Evidence:
    구분하여 허용압축하중을 각각 산정한 다음, 이 두 값을 합한 값에
    콘크리트의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값으로 한다.
    보강재의 허용압축하중은 보강재의 허용압축응력에 보강재의 단면적을 곱한 값으로 한다.
    부식 방지공을 고려하여 말뚝 본체의 허용압축하중을 결정한다.

    Workflow Description:
    First, calculate the allowable compressive load for concrete by multiplying its allowable compressive stress by its cross-sectional area (Rule ②). Then, calculate the allowable compressive load for reinforcement similarly (Rule ③). Sum these values and adjust for slenderness to determine the final allowable compressive load (Rule ①). Consider corrosion prevention if groundwater is a concern (Rule ④).
    """

    @tomok.rule_method
    def rule(self, concrete_compression: float, reinforcement_compression: float, load_reduction: float, allowable_compression_stress: float, cross_sectional_area: float, allowable_compressive_stress: float, pile_body_allowable_compression_load: float, corrosion_prevention_factor: float) -> tomok.RuleUnitResult:
        """
        Composite workflow combining validated atomic calculations.

        Workflow:
        1. 4.1.1.2 (3) ①: 현장타설 콘크리트말뚝 본체의 허용압축하중은 콘크리트와 보강재로 구분하여 허용압축하중을 각각 산정
한 다음, 이 두 값을 합한 값에 세장비에 의한 지지하중 감소를 고려하여 결정한다
        2. 4.1.1.2 (3) ②: 콘크리트의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값으로 한다
        3. 4.1.1.2 (3) ③: 보강재의 허용압축하중은 보강재의 허용압축응력에 보강재의 단면적을 곱한 값으로 한다
        4. 4.1.1.2 (3) ④: 지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 고려하여 말뚝 본체의 허용압축하중을 결정한다
        """

        # Step 1: 4.1.1.2 (3) ①
        # 현장타설 콘크리트말뚝 본체의 허용압축하중은 콘크리트와 보강재로 구분하여 허용압축하중을 각각 산정
        assert isinstance(concrete_compression, float)
        assert isinstance(reinforcement_compression, float)
        assert isinstance(load_reduction, float)
        allowed_compression = concrete_compression + reinforcement_compression - load_reduction

        # Step 2: 4.1.1.2 (3) ②
        # 콘크리트의 허용압축하중은 콘크리트의 허용압축응력에 콘크리트의 단면적을 곱한 값으로 한다.
        assert isinstance(allowable_compression_stress, float)
        assert isinstance(cross_sectional_area, float)
        allowable_compression_load = allowable_compression_stress * cross_sectional_area

        # Step 3: 4.1.1.2 (3) ③
        # 보강재의 허용압축하중은 보강재의 허용압축응력에 보강재의 단면적을 곱한 값으로 한다.
        assert isinstance(allowable_compressive_stress, float)
        assert isinstance(cross_sectional_area, float)
        allowable_compressive_load = allowable_compressive_stress * cross_sectional_area

        # Step 4: 4.1.1.2 (3) ④
        # 지하수에 의해 부식이 우려되는 경우에는 부식 방지공을 고려하여 말뚝 본체의 허용압축하중을 결정한다.
        assert isinstance(pile_body_allowable_compression_load, float)
        assert isinstance(corrosion_prevention_factor, float)
        adjusted_pile_body_allowable_compression_load = pile_body_allowable_compression_load * corrosion_prevention_factor

        return tomok.RuleUnitResult(
            result_variables={"adjusted_pile_body_allowable_compression_load": adjusted_pile_body_allowable_compression_load}
        )
